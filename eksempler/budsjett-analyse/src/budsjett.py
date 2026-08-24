"""Leser en periodisert budsjettrapport fra Excel og lager en HTML-rapport.

    python src/budsjett.py

Resultatet havner i resultat/budsjett-rapport.html og kan åpnes rett fra fil.
Grafene tegnes som SVG i selve HTML-fila, så rapporten er én enkelt fil uten
eksterne avhengigheter - den kan sendes videre på e-post og åpnes offline.

Forventede kolonner i regnearket:
    Ansvar · Ansvarsnavn · Tjeneste · Tjenestenavn
    Årsbudsjett · Periodisert budsjett · Regnskap hittil
"""

from __future__ import annotations

import html
from dataclasses import dataclass
from pathlib import Path

from openpyxl import load_workbook

HER = Path(__file__).resolve().parent.parent
INN = HER / "data" / "budsjett-2026.xlsx"
UT = HER / "resultat" / "budsjett-rapport.html"

# Avvik under dette regnes som normal periodiseringsstøy, ikke som et funn.
TERSKEL_PROSENT = 5.0


@dataclass
class Rad:
    ansvar: int
    ansvarsnavn: str
    tjeneste: int
    tjenestenavn: str
    arsbudsjett: float
    periodisert: float
    regnskap: float

    @property
    def avvik(self) -> float:
        """Kroner over (+) eller under (-) periodisert budsjett."""
        return self.regnskap - self.periodisert

    @property
    def avvik_prosent(self) -> float:
        if not self.periodisert:
            return 0.0
        return self.avvik / self.periodisert * 100

    @property
    def forbruksgrad(self) -> float:
        """Hvor mye av årsbudsjettet som er brukt, i prosent."""
        if not self.arsbudsjett:
            return 0.0
        return self.regnskap / self.arsbudsjett * 100


# ---------------------------------------------------------------- lesing


def les(sti: Path) -> list[Rad]:
    if not sti.exists():
        raise SystemExit(
            f"Fant ikke {sti}.\nKjør 'python src/lag_testdata.py' først for å lage eksempeldataene."
        )

    wb = load_workbook(sti, data_only=True)
    ark = wb.active

    rader: list[Rad] = []
    for verdier in ark.iter_rows(min_row=2, values_only=True):
        if verdier[0] is None:
            continue  # tomme rader nederst i arket
        rader.append(
            Rad(
                ansvar=int(verdier[0]),
                ansvarsnavn=str(verdier[1]),
                tjeneste=int(verdier[2]),
                tjenestenavn=str(verdier[3]),
                arsbudsjett=float(verdier[4] or 0),
                periodisert=float(verdier[5] or 0),
                regnskap=float(verdier[6] or 0),
            )
        )
    if not rader:
        raise SystemExit(f"{sti} har ingen datarader.")
    return rader


# ---------------------------------------------------------------- formatering


def kr(verdi: float) -> str:
    """1234567 -> '1 234 567'. Vanlig mellomrom byttes til hardt mellomrom."""
    return f"{round(verdi):,}".replace(",", " ")


def pst(verdi: float, fortegn: bool = True) -> str:
    tekst = f"{verdi:+.1f}" if fortegn else f"{verdi:.1f}"
    return tekst.replace(".", ",") + " %"


def e(tekst: object) -> str:
    return html.escape(str(tekst))


# ---------------------------------------------------------------- grafer


def graf_per_ansvar(rader: list[Rad]) -> str:
    """Stolpediagram: periodisert budsjett mot regnskap, gruppert per ansvar."""
    grupper: dict[str, list[float]] = {}
    for r in rader:
        p, rg = grupper.setdefault(r.ansvarsnavn, [0.0, 0.0])
        grupper[r.ansvarsnavn] = [p + r.periodisert, rg + r.regnskap]

    navn = list(grupper)
    maks = max(max(v) for v in grupper.values()) or 1

    b_h, b_b = 260, 90 * len(navn) + 60   # høyde og bredde på plottet
    venstre, topp, bunn = 74, 16, 54
    plot_b = b_b - venstre - 20
    plot_h = b_h - topp - bunn
    gruppe_b = plot_b / len(navn)

    deler = [
        f'<svg viewBox="0 0 {b_b} {b_h}" role="img" '
        f'aria-label="Periodisert budsjett mot regnskap per ansvar">'
    ]

    # vannrette hjelpelinjer med kronebeløp
    for i in range(5):
        andel = i / 4
        y = topp + plot_h - plot_h * andel
        deler.append(
            f'<line class="rutenett" x1="{venstre}" y1="{y:.1f}" x2="{b_b - 20}" y2="{y:.1f}"/>'
            f'<text class="akse h" x="{venstre - 8}" y="{y + 3.5:.1f}">'
            f"{kr(maks * andel / 1_000_000)} mill</text>"
        )

    for i, n in enumerate(navn):
        periodisert, regnskap = grupper[n]
        x0 = venstre + gruppe_b * i
        bredde = gruppe_b * 0.3

        for j, (verdi, klasse) in enumerate(((periodisert, "budsjett"), (regnskap, "regnskap"))):
            h = plot_h * (verdi / maks)
            x = x0 + gruppe_b * 0.18 + j * (bredde + 4)
            deler.append(
                f'<rect class="{klasse}" x="{x:.1f}" y="{topp + plot_h - h:.1f}" '
                f'width="{bredde:.1f}" height="{h:.1f}" rx="2"/>'
            )

        over = regnskap > periodisert
        deler.append(
            f'<text class="akse v" x="{x0 + gruppe_b / 2:.1f}" y="{topp + plot_h + 16}">{e(n)}</text>'
            f'<text class="akse v {"over" if over else "under"}" '
            f'x="{x0 + gruppe_b / 2:.1f}" y="{topp + plot_h + 32}">'
            f"{pst((regnskap - periodisert) / periodisert * 100 if periodisert else 0)}</text>"
        )

    deler.append("</svg>")
    return "".join(deler)


def graf_avvik(rader: list[Rad], antall: int = 12) -> str:
    """Liggende stolper: prosentavvik per tjeneste, størst først."""
    valgt = sorted(rader, key=lambda r: r.avvik_prosent, reverse=True)[:antall]
    grense = max(abs(r.avvik_prosent) for r in valgt) or 1

    rad_h = 24
    b_b, b_h = 620, rad_h * len(valgt) + 28
    midt, halv = 300, 236  # x for nullinja, og maks stolpelengde

    deler = [
        f'<svg viewBox="0 0 {b_b} {b_h}" role="img" '
        f'aria-label="Prosentavvik mot periodisert budsjett per tjeneste">'
    ]
    deler.append(f'<line class="null" x1="{midt}" y1="6" x2="{midt}" y2="{b_h - 20}"/>')

    for i, r in enumerate(valgt):
        y = 6 + rad_h * i
        lengde = halv * (abs(r.avvik_prosent) / grense)
        positiv = r.avvik_prosent >= 0
        x = midt if positiv else midt - lengde

        if r.avvik_prosent > TERSKEL_PROSENT:
            klasse = "over"
        elif r.avvik_prosent < 0:
            klasse = "under"
        else:
            klasse = "naer"

        deler.append(
            f'<rect class="{klasse}" x="{x:.1f}" y="{y}" width="{lengde:.1f}" '
            f'height="{rad_h - 8}" rx="2"/>'
            f'<text class="navn" x="{midt - 8}" y="{y + 12}" '
            f'text-anchor="{"end" if positiv else "start"}" '
            f'transform="translate({0 if positiv else lengde + 16},0)">{e(r.tjenestenavn)}</text>'
            f'<text class="tall {klasse}" x="{x + lengde + 8 if positiv else x - 8:.1f}" '
            f'y="{y + 12}" text-anchor="{"start" if positiv else "end"}">'
            f"{pst(r.avvik_prosent)}</text>"
        )

    deler.append("</svg>")
    return "".join(deler)


# ---------------------------------------------------------------- vurdering


def vurdering(rader: list[Rad], mnd_andel: float) -> list[str]:
    """Enkle, etterprøvbare observasjoner. Ingen konklusjoner."""
    punkter: list[str] = []

    over = [r for r in rader if r.avvik_prosent > TERSKEL_PROSENT]
    under = [r for r in rader if r.avvik_prosent < -TERSKEL_PROSENT]

    sum_b = sum(r.periodisert for r in rader)
    sum_r = sum(r.regnskap for r in rader)
    samlet = (sum_r - sum_b) / sum_b * 100 if sum_b else 0

    punkter.append(
        f"Samlet ligger regnskapet <strong>{pst(samlet)}</strong> mot periodisert budsjett. "
        f"<strong>{len(over)}</strong> tjenester ligger mer enn {pst(TERSKEL_PROSENT, False)} over, "
        f"<strong>{len(under)}</strong> mer enn {pst(TERSKEL_PROSENT, False)} under."
    )

    if over:
        verst = max(over, key=lambda r: r.avvik_prosent)
        punkter.append(
            f"Størst prosentavvik: <strong>{e(verst.tjenestenavn)}</strong> "
            f"({e(verst.ansvarsnavn)}) med {pst(verst.avvik_prosent)} - "
            f"{kr(verst.avvik)} kr over periodisert budsjett."
        )
        i_kroner = max(over, key=lambda r: r.avvik)
        if i_kroner is not verst:
            punkter.append(
                f"Størst avvik i kroner: <strong>{e(i_kroner.tjenestenavn)}</strong> med "
                f"{kr(i_kroner.avvik)} kr ({pst(i_kroner.avvik_prosent)}). "
                f"Et lite prosentavvik på en stor post koster ofte mer enn et stort på en liten."
            )

    # Poster som allerede har brukt opp mer enn forventet av årsbudsjettet
    forbrukt = [r for r in rader if r.forbruksgrad > mnd_andel * 100 + 10]
    if forbrukt:
        navn = ", ".join(e(r.tjenestenavn) for r in sorted(
            forbrukt, key=lambda r: r.forbruksgrad, reverse=True)[:4])
        punkter.append(
            f"Disse har brukt vesentlig mer av årsbudsjettet enn tiden tilsier: <strong>{navn}</strong>. "
            f"Med uendret forbruk går de tom før året er omme."
        )

    if under:
        storst_under = min(under, key=lambda r: r.avvik_prosent)
        punkter.append(
            f"<strong>{e(storst_under.tjenestenavn)}</strong> ligger {pst(storst_under.avvik_prosent)} "
            f"under. Underforbruk er ikke automatisk godt nytt - det kan være forsinket "
            f"aktivitet, ubesatte stillinger eller feil periodisering."
        )

    punkter.append(
        "Tallene er hentet rett fra regnearket uten manuelle justeringer. "
        "Periodiseringen i økonomisystemet er sjelden jevn over året, så avvik må ses mot "
        "hva enheten faktisk gjør i denne perioden."
    )
    return punkter


# ---------------------------------------------------------------- rapport

STIL = """
:root{--pap:#F5F7F5;--flt:#fff;--flt2:#EDF1EF;--lin:#D5DEDA;--lin2:#E4EAE7;
--tx:#15211E;--tx2:#4A5A55;--tx3:#71837D;--ak:#146356;--ak2:#E2EEEA;
--ov:#96302E;--ov2:#F7E4E3;--un:#2A7048;--un2:#E4F0E8;--na:#8A5A08;--na2:#F7EDD8;
--dis:"Segoe UI Variable Display","Segoe UI",system-ui,sans-serif;
--bod:"Segoe UI Variable Text","Segoe UI",system-ui,sans-serif;
--mon:"Cascadia Mono",Consolas,ui-monospace,monospace}
@media(prefers-color-scheme:dark){:root{--pap:#0B1211;--flt:#121C1A;--flt2:#18241F;
--lin:#2A3A35;--lin2:#1F2D29;--tx:#E6EDEA;--tx2:#A8B8B3;--tx3:#7C8F89;
--ak:#5CC9B1;--ak2:#16302A;--ov:#F09490;--ov2:#2E1817;--un:#6ACF92;--un2:#14291D;
--na:#E3B44E;--na2:#2C2313}}
*{box-sizing:border-box}
body{margin:0;background:var(--pap);color:var(--tx);font-family:var(--bod);
font-size:16px;line-height:1.55;-webkit-font-smoothing:antialiased}
.wrap{max-width:62rem;margin:0 auto;padding:0 1.5rem 5rem}
header{background:var(--flt);border-bottom:1px solid var(--lin);margin-bottom:2.5rem}
header .wrap{padding-top:2.8rem;padding-bottom:2.2rem}
.eyebrow{font-family:var(--mon);font-size:.72rem;letter-spacing:.13em;text-transform:uppercase;
color:var(--ak);margin:0 0 .7rem}
h1{font-family:var(--dis);font-weight:700;font-size:clamp(1.9rem,4.5vw,2.8rem);
line-height:1.05;letter-spacing:-.02em;margin:0}
h2{font-family:var(--dis);font-weight:650;font-size:1.45rem;letter-spacing:-.015em;
margin:3rem 0 1rem;padding-bottom:.5rem;border-bottom:1px solid var(--lin)}
h2:first-of-type{margin-top:0}
p{margin:0 0 1rem;max-width:52rem}
.lede{font-size:1.1rem;color:var(--tx2);margin-top:1rem;max-width:46rem}
.noter{font-size:.88rem;color:var(--tx3)}
.noter code{font-family:var(--mon);font-size:.9em;background:var(--flt2);
border:1px solid var(--lin2);border-radius:3px;padding:.08em .34em}
.tall{display:grid;grid-template-columns:repeat(auto-fit,minmax(11rem,1fr));gap:1px;
background:var(--lin);border:1px solid var(--lin);border-radius:4px;overflow:hidden;
margin:0 0 1.5rem}
.tall>div{background:var(--flt);padding:1rem 1.15rem}
.tall .k{font-family:var(--mon);font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;
color:var(--tx3);margin:0 0 .35rem}
.tall .v{font-family:var(--dis);font-size:1.6rem;font-weight:650;letter-spacing:-.02em;margin:0}
.tall .v.over{color:var(--ov)}.tall .v.under{color:var(--un)}
table{width:100%;border-collapse:collapse;font-size:.94rem}
th,td{text-align:left;padding:.55rem .7rem;border-bottom:1px solid var(--lin2);vertical-align:top}
th{font-family:var(--mon);font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;
color:var(--tx3);font-weight:500;border-bottom:1px solid var(--lin);white-space:nowrap}
td.h,th.h{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tbody tr:last-child td{border-bottom:none}
tbody tr:hover{background:var(--flt)}
.ov{color:var(--ov);font-weight:600}.un{color:var(--un);font-weight:600}
.boks{background:var(--flt);border:1px solid var(--lin);border-radius:4px;padding:1.2rem 1.4rem}
.figur{background:var(--flt);border:1px solid var(--lin);border-radius:4px;
padding:1.2rem 1.3rem;overflow-x:auto}
.figur svg{width:100%;height:auto;min-width:30rem;display:block}
.tegn{display:flex;gap:1.2rem;flex-wrap:wrap;font-size:.82rem;color:var(--tx2);
margin:.9rem 0 0;font-family:var(--mon)}
.tegn i{width:.7rem;height:.7rem;border-radius:2px;display:inline-block;margin-right:.4rem}
svg .rutenett{stroke:var(--lin2);stroke-width:1}
svg .null{stroke:var(--lin);stroke-width:1}
svg .budsjett{fill:var(--tx3)}
svg .regnskap{fill:var(--ak)}
svg rect.over{fill:var(--ov)}svg rect.under{fill:var(--un)}svg rect.naer{fill:var(--na)}
svg text{font-family:var(--mon);font-size:9px;fill:var(--tx2)}
svg text.akse.h{text-anchor:end}
svg text.akse.v{text-anchor:middle;font-size:9.5px;fill:var(--tx2)}
svg text.akse.v.over{fill:var(--ov)}svg text.akse.v.under{fill:var(--un)}
svg text.navn{fill:var(--tx);font-size:10px}
svg text.tall{font-size:9.5px}
svg text.tall.over{fill:var(--ov)}svg text.tall.under{fill:var(--un)}
svg text.tall.naer{fill:var(--na)}
ul.vurd{list-style:none;padding:0;margin:0}
ul.vurd li{position:relative;padding-left:1.4rem;margin-bottom:.85rem;max-width:52rem}
ul.vurd li:last-child{margin-bottom:0}
ul.vurd li::before{content:"";position:absolute;left:.15rem;top:.62em;width:.42rem;
height:.42rem;border-radius:50%;background:var(--ak)}
footer{margin-top:3.5rem;padding-top:1.2rem;border-top:1px solid var(--lin);
font-size:.85rem;color:var(--tx3)}
@media print{body{background:#fff}header{border-bottom:1px solid #ccc}
.figur,.boks,.tall>div{background:#fff}h2{page-break-after:avoid}}
"""


def bygg(rader: list[Rad], mnd_andel: float) -> str:
    sum_ar = sum(r.arsbudsjett for r in rader)
    sum_per = sum(r.periodisert for r in rader)
    sum_reg = sum(r.regnskap for r in rader)
    avvik = sum_reg - sum_per
    avvik_p = avvik / sum_per * 100 if sum_per else 0

    verste = sorted(rader, key=lambda r: r.avvik, reverse=True)[:10]

    tabellrader = "".join(
        f"<tr><td>{e(r.tjenestenavn)}</td><td class='noter'>{e(r.ansvarsnavn)}</td>"
        f"<td class='h'>{kr(r.periodisert)}</td><td class='h'>{kr(r.regnskap)}</td>"
        f"<td class='h ov'>{kr(r.avvik)}</td>"
        f"<td class='h {'ov' if r.avvik_prosent > 0 else 'un'}'>{pst(r.avvik_prosent)}</td>"
        f"<td class='h'>{pst(r.forbruksgrad, False)}</td></tr>"
        for r in verste
    )

    punkter = "".join(f"<li>{p}</li>" for p in vurdering(rader, mnd_andel))

    return f"""<!doctype html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Budsjettrapport 2026 - avviksanalyse</title>
<style>{STIL}</style>
</head>
<body>
<header><div class="wrap">
  <p class="eyebrow">Avviksanalyse &middot; oppdiktede eksempeldata</p>
  <h1>Budsjettrapport 2026</h1>
  <p class="lede">Regnskap hittil mot periodisert budsjett, per ansvar og tjeneste.
  {len(rader)} tjenester i {len(set(r.ansvarsnavn for r in rader))} ansvarsområder.</p>
</div></header>

<div class="wrap">

<div class="tall">
  <div><p class="k">Årsbudsjett</p><p class="v">{kr(sum_ar)}</p></div>
  <div><p class="k">Periodisert</p><p class="v">{kr(sum_per)}</p></div>
  <div><p class="k">Regnskap hittil</p><p class="v">{kr(sum_reg)}</p></div>
  <div><p class="k">Avvik</p>
    <p class="v {'over' if avvik > 0 else 'under'}">{pst(avvik_p)}</p></div>
</div>
<p class="noter">Avvik i kroner: {kr(avvik)}. Positivt tall betyr forbruk over periodisert budsjett.</p>

<h2>De ti største overskridelsene</h2>
<table>
<thead><tr><th>Tjeneste</th><th>Ansvar</th><th class="h">Periodisert</th>
<th class="h">Regnskap</th><th class="h">Avvik kr</th><th class="h">Avvik %</th>
<th class="h">Brukt av året</th></tr></thead>
<tbody>{tabellrader}</tbody>
</table>
<p class="noter">Sortert på avvik i kroner. «Brukt av året» er regnskap delt på årsbudsjett -
ved denne rapportens periode skulle den ligget rundt {pst(mnd_andel * 100, False)}.</p>

<h2>Periodisert budsjett mot regnskap, per ansvar</h2>
<div class="figur">
  {graf_per_ansvar(rader)}
  <div class="tegn">
    <span><i style="background:var(--tx3)"></i>Periodisert budsjett</span>
    <span><i style="background:var(--ak)"></i>Regnskap hittil</span>
  </div>
</div>

<h2>Prosentavvik per tjeneste</h2>
<div class="figur">
  {graf_avvik(rader)}
  <div class="tegn">
    <span><i style="background:var(--ov)"></i>Over {pst(TERSKEL_PROSENT, False)}</span>
    <span><i style="background:var(--na)"></i>Innenfor</span>
    <span><i style="background:var(--un)"></i>Under budsjett</span>
  </div>
</div>

<h2>Hva peker seg ut</h2>
<div class="boks"><ul class="vurd">{punkter}</ul></div>

<footer>
  <p>Laget av <code>src/budsjett.py</code> i kurs-repoet til Fosen IKT.
  Eksempeldataene er oppdiktede - ingen ekte kommunale tall, ingen navn.</p>
  <p>Tall ut av en slik rapport er et <strong>utgangspunkt for samtale</strong> med enheten,
  ikke en konklusjon. Se alltid gjennom resultatet med et menneskeøye.</p>
</footer>

</div>
</body>
</html>
"""


def main() -> None:
    rader = les(INN)

    # Utled hvor stor del av året rapporten dekker fra arkfanens navn ("Per 08.2026").
    mnd_andel = 8 / 12
    try:
        ark_navn = load_workbook(INN, read_only=True).active.title
        mnd = int(ark_navn.split()[-1].split(".")[0])
        mnd_andel = mnd / 12
    except (ValueError, IndexError):
        pass  # beholder standarden

    UT.parent.mkdir(parents=True, exist_ok=True)
    UT.write_text(bygg(rader, mnd_andel), encoding="utf-8")

    sum_per = sum(r.periodisert for r in rader)
    sum_reg = sum(r.regnskap for r in rader)
    over = [r for r in rader if r.avvik_prosent > TERSKEL_PROSENT]

    print(f"Leste {len(rader)} tjenester fra {INN.name}")
    print(f"Samlet avvik: {pst((sum_reg - sum_per) / sum_per * 100)} "
          f"({kr(sum_reg - sum_per)} kr)")
    print(f"{len(over)} tjenester over {TERSKEL_PROSENT:.0f} % avvik")
    print(f"\nRapport: {UT}")
    print("Åpne fila i nettleseren - den er selvstendig og trenger ingen server.")


if __name__ == "__main__":
    main()
