"""
Havneanløp i Åfjord – grunnlag for fakturering
===============================================
Henter automatisk alle båter som har lagt til havn i Åfjord kommune i en gitt
periode, og lager en liste klar for fakturering.

Dataene kommer fra Kystverkets åpne API (Kystdatahuset) – ingen innlogging nødvendig.
Vi gjør to kall:
  1. Finn alle havner/kaier i Åfjord kommune (kommunenummer 5058).
  2. Hent alle anløp (tid i havn) for disse havnene i perioden.

Resultatet skrives til en Excel-fil i resultat/.

Kjør:  python src/havneanlop.py
"""

import json
import sys
import urllib.request
from pathlib import Path

import openpyxl

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# ---- Innstillinger du kan endre ----
KOMMUNENUMMER = "5058"          # Åfjord
START = "2023-01-01T00:00:00"   # fra og med
SLUTT = "2024-01-01T00:00:00"   # til (ikke med)
# ------------------------------------

API = "https://kystdatahuset.no/ws/api"
ROT = Path(__file__).resolve().parent.parent
RESULTAT = ROT / "resultat"


def hent_json(url, data=None):
    """Enkelt API-kall. data=None gir GET, ellers POST med JSON."""
    if data is not None:
        data = json.dumps(data).encode("utf-8")
    req = urllib.request.Request(
        url, data=data, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=90) as svar:
        return json.loads(svar.read().decode("utf-8"))


def finn_havner_i_kommune(kommunenummer):
    """Henter alle norske havner og beholder dem i ønsket kommune."""
    alle = hent_json(f"{API}/location/norway/all")
    havner = [h for h in alle if str(h.get("council")) == kommunenummer
              or str(h.get("councilno")) == kommunenummer]
    return havner


def hent_anlop(location_ids, start, slutt):
    """Henter alle anløp (tid i havn) for gitte havner i perioden."""
    body = {"locationIds": location_ids, "startDate": start, "endDate": slutt}
    svar = hent_json(f"{API}/location/time-in-port", body)
    if not svar.get("success"):
        raise RuntimeError(f"API-feil: {svar.get('msg')}")
    return svar.get("data", [])


def kort_dato(verdi):
    """'2023-09-25T09:00:00+02:00' -> '2023-09-25 09:00'."""
    if not verdi:
        return ""
    return verdi.replace("T", " ")[:16]


def skriv_excel(anlop):
    RESULTAT.mkdir(exist_ok=True)
    wb = openpyxl.Workbook()

    # Ark 1: alle anløp, sortert på ankomst
    ws = wb.active
    ws.title = "Anløp"
    ws.append(["Skip", "Type", "Havn", "Ankomst", "Avgang", "Timer i havn"])
    for a in sorted(anlop, key=lambda x: x.get("eta") or ""):
        ws.append([
            a.get("shipname", ""),
            a.get("shipcategory") or a.get("shiptype", ""),
            a.get("name", ""),
            kort_dato(a.get("eta")),
            kort_dato(a.get("etd")),
            round(a.get("hours") or 0, 1),
        ])

    # Ark 2: oppsummert per skip (grunnlag for fakturering)
    per_skip = {}
    for a in anlop:
        navn = a.get("shipname", "(ukjent)")
        rad = per_skip.setdefault(navn, {"anlop": 0, "timer": 0.0})
        rad["anlop"] += 1
        rad["timer"] += a.get("hours") or 0
    ws2 = wb.create_sheet("Per skip")
    ws2.append(["Skip", "Antall anløp", "Totalt timer i havn"])
    for navn, rad in sorted(per_skip.items(), key=lambda kv: kv[1]["timer"], reverse=True):
        ws2.append([navn, rad["anlop"], round(rad["timer"], 1)])

    fil = RESULTAT / "havneanlop-aafjord.xlsx"
    wb.save(fil)
    return fil, per_skip


def main():
    print(f"Henter havner i kommune {KOMMUNENUMMER} …")
    havner = finn_havner_i_kommune(KOMMUNENUMMER)
    ids = [h["locationid"] for h in havner]
    print(f"  Fant {len(havner)} havner/kaier.")

    print(f"Henter anløp i perioden {START[:10]} – {SLUTT[:10]} …")
    anlop = hent_anlop(ids, START, SLUTT)
    print(f"  Fant {len(anlop)} anløp.")

    fil, per_skip = skriv_excel(anlop)

    print()
    print(f"Antall unike skip: {len(per_skip)}")
    print("Topp 10 skip (flest timer i havn):")
    print(f"  {'Skip':<28}{'Anløp':>7}{'Timer':>9}")
    topp = sorted(per_skip.items(), key=lambda kv: kv[1]["timer"], reverse=True)[:10]
    for navn, rad in topp:
        print(f"  {navn[:28]:<28}{rad['anlop']:>7}{round(rad['timer'],1):>9}")
    print()
    print(f"Faktureringsgrunnlag skrevet til: {fil}")


if __name__ == "__main__":
    main()
