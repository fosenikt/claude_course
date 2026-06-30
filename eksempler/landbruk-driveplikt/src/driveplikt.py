"""
Driveplikt-analyse
==================
Finner landbrukseiendommer der det er dyrka jord i jordregisteret som det verken
er søkt produksjonstilskudd på eller er registrert leieavtale for – altså areal
som kanskje ikke er i drift.

Logikken er hentet fra den opprinnelige driveplikt-applikasjonen:

    udokumentert = jordregister − omsøkt (godkjent) − leid     (per eiendom)

Vi kobler de tre datasettene på matrikkelnøkkelen gnr/bnr/fnr.
Negative tall betyr at det er omsøkt tilskudd på mer enn jordregisteret viser –
det er et datakvalitetsavvik, ikke et brudd på driveplikten.

Kjør:  python src/driveplikt.py
"""

import csv
import sys
from pathlib import Path

import openpyxl

# Windows-terminaler bruker ofte cp1252; sørg for at norske tegn og symboler vises.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# Mapper – relativt til prosjektroten (én mappe opp fra src/)
ROT = Path(__file__).resolve().parent.parent
DATA = ROT / "data"
RESULTAT = ROT / "resultat"

# Hvor mange dekar udokumentert areal før vi flagger eiendommen for oppfølging
TERSKEL_DEKAR = 5.0


def les_desimal(verdi) -> float:
    """Gjør om tekst som '39,5' (norsk desimalkomma) til tall. Tomt felt = 0."""
    if verdi is None:
        return 0.0
    tekst = str(verdi).strip().replace(",", ".")
    if tekst == "":
        return 0.0
    try:
        return float(tekst)
    except ValueError:
        return 0.0


def nokkel(gnr, bnr, fnr) -> tuple:
    """Felles matrikkelnøkkel som binder datasettene sammen."""
    def heltall(x):
        try:
            return int(float(str(x).strip()))
        except (ValueError, TypeError):
            return 0
    return (heltall(gnr), heltall(bnr), heltall(fnr))


def les_jordregister() -> dict:
    """
    Jordregister (NIBIO), report1-format. Semikolon-separert, 3 hodelinjer:
      linje 0: dato/jobbid, linje 1: gruppeoverskrift, linje 2: kolonnenavn.
    Vi bruker kolonnen 'Jordbr.' under 'Kartet (jordregisteret)' (indeks 7) =
    samlet jordbruksareal per eiendom.
    """
    resultat = {}
    with open(DATA / "jordregister.csv", encoding="utf-8-sig") as f:
        leser = csv.reader(f, delimiter=";")
        rader = list(leser)
    for rad in rader[3:]:
        if len(rad) < 8 or rad[1].strip() == "":
            continue
        n = nokkel(rad[1], rad[2], rad[3])
        resultat[n] = les_desimal(rad[7])  # Kartet: Jordbr.
    return resultat


def les_produksjonstilskudd() -> dict:
    """
    Produksjonstilskudd (Landbruksdirektoratet), Excel.
    Hodelinjer øverst; faktiske kolonnenavn på rad 10 (1-indeksert), data fra rad 11.
    Vi summerer 'Totalt godkjent areal' (Fulldyrket+Overflatedyrket+Innmarksbeite),
    kolonnene 24-26 (1-indeksert), per eiendom. Én eiendom kan ha flere søkere.
    Navn/orgnr trengs ikke for analysen, så vi rører dem ikke.
    """
    fil = DATA / "produksjonstilskudd.xlsx"
    wb = openpyxl.load_workbook(fil, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    resultat = {}
    for rad in ws.iter_rows(min_row=11, values_only=True):
        if rad[1] is None or str(rad[1]).strip() == "":
            continue
        n = nokkel(rad[1], rad[2], rad[3])  # Gnr, Bnr, Fnr
        godkjent = les_desimal(rad[23]) + les_desimal(rad[24]) + les_desimal(rad[25])
        resultat[n] = resultat.get(n, 0.0) + godkjent
    return resultat


def les_leieavtaler() -> dict:
    """Manuelt registrerte leieavtaler. Summerer leid areal per eiendom."""
    resultat = {}
    fil = DATA / "leieavtaler.csv"
    if not fil.exists():
        return resultat
    with open(fil, encoding="utf-8-sig") as f:
        for rad in csv.DictReader(f, delimiter=";"):
            n = nokkel(rad["gnr"], rad["bnr"], rad["fnr"])
            resultat[n] = resultat.get(n, 0.0) + les_desimal(rad["leid_dekar"])
    return resultat


def analyser():
    jordregister = les_jordregister()
    tilskudd = les_produksjonstilskudd()
    leie = les_leieavtaler()

    rader = []
    for n, jordbruk in jordregister.items():
        godkjent = tilskudd.get(n, 0.0)
        leid = leie.get(n, 0.0)
        udokumentert = round(jordbruk - godkjent - leid, 1)
        rader.append({
            "gnr": n[0], "bnr": n[1], "fnr": n[2],
            "jordbruk_daa": round(jordbruk, 1),
            "omsokt_daa": round(godkjent, 1),
            "leid_daa": round(leid, 1),
            "udokumentert_daa": udokumentert,
        })

    # Sorter med mest udokumentert areal øverst
    rader.sort(key=lambda r: r["udokumentert_daa"], reverse=True)
    return rader


def skriv_excel(rader):
    RESULTAT.mkdir(exist_ok=True)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Driveplikt"
    kolonner = ["gnr", "bnr", "fnr", "jordbruk_daa", "omsokt_daa", "leid_daa", "udokumentert_daa"]
    overskrift = ["Gnr", "Bnr", "Fnr", "Jordbruk (daa)", "Omsøkt (daa)", "Leid (daa)", "Udokumentert (daa)"]
    ws.append(overskrift)
    for r in rader:
        ws.append([r[k] for k in kolonner])
    wb.save(RESULTAT / "driveplikt-rapport.xlsx")


def skriv_markdown(rader):
    RESULTAT.mkdir(exist_ok=True)
    kandidater = [r for r in rader if r["udokumentert_daa"] >= TERSKEL_DEKAR]
    avvik = [r for r in rader if r["udokumentert_daa"] < 0]
    linjer = [
        "# Driveplikt-rapport",
        "",
        f"- Eiendommer analysert: **{len(rader)}**",
        f"- Mulige oppfølgingssaker (≥ {TERSKEL_DEKAR:g} daa udokumentert): **{len(kandidater)}**",
        f"- Datakvalitetsavvik (negativt areal): **{len(avvik)}**",
        "",
        f"## Topp 20 – mest udokumentert areal",
        "",
        "| Gnr/Bnr/Fnr | Jordbruk | Omsøkt | Leid | Udokumentert |",
        "|---|---:|---:|---:|---:|",
    ]
    for r in rader[:20]:
        linjer.append(
            f"| {r['gnr']}/{r['bnr']}/{r['fnr']} | {r['jordbruk_daa']:g} | "
            f"{r['omsokt_daa']:g} | {r['leid_daa']:g} | **{r['udokumentert_daa']:g}** |"
        )
    (RESULTAT / "driveplikt-rapport.md").write_text("\n".join(linjer) + "\n", encoding="utf-8")


def main():
    rader = analyser()
    skriv_excel(rader)
    skriv_markdown(rader)

    kandidater = [r for r in rader if r["udokumentert_daa"] >= TERSKEL_DEKAR]
    avvik = [r for r in rader if r["udokumentert_daa"] < 0]

    print(f"Analysert {len(rader)} eiendommer.")
    print(f"  Mulige oppfølgingssaker (≥ {TERSKEL_DEKAR:g} daa): {len(kandidater)}")
    print(f"  Datakvalitetsavvik (negativt areal):           {len(avvik)}")
    print()
    print("Topp 15 – mest udokumentert jordbruksareal:")
    print(f"  {'Eiendom':<12}{'Jordbruk':>10}{'Omsøkt':>9}{'Leid':>7}{'Udok.':>9}")
    for r in rader[:15]:
        eiendom = f"{r['gnr']}/{r['bnr']}/{r['fnr']}"
        print(f"  {eiendom:<12}{r['jordbruk_daa']:>10g}{r['omsokt_daa']:>9g}"
              f"{r['leid_daa']:>7g}{r['udokumentert_daa']:>9g}")
    print()
    print(f"Full rapport skrevet til: {RESULTAT / 'driveplikt-rapport.xlsx'}")
    print(f"Lesbar oppsummering:      {RESULTAT / 'driveplikt-rapport.md'}")


if __name__ == "__main__":
    main()
