"""Lager en oppdiktet budsjettrapport i Excel, til bruk i kurset.

Kjøres én gang for å produsere data/budsjett-2026.xlsx. Tallene er tilfeldige,
men strukturen er den samme som en typisk periodisert budsjettrapport ut av et
kommunalt økonomisystem: ansvar, tjeneste, årsbudsjett, periodisert budsjett
og regnskap hittil.

Ingen ekte data. Ingen navn. Det er hele poenget med å ha en slik fil i et
offentlig repo.
"""

import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

HER = Path(__file__).resolve().parent.parent
UT = HER / "data" / "budsjett-2026.xlsx"

# Måned rapporten er tatt ut etter. 8 = etter august, altså 2/3 av året.
MANED = 8

# (ansvar, ansvarsnavn, [(tjeneste, tjenestenavn, årsbudsjett, forbruksavvik)])
# forbruksavvik: 1.0 = følger periodisert budsjett, 1.2 = 20 % over.
OMRADER = [
    (1100, "Sentraladministrasjon", [
        (1200, "Administrasjon", 8_400_000, 0.98),
        (1201, "Politisk styring", 1_950_000, 1.04),
        (1202, "IKT og digitalisering", 6_100_000, 1.19),
    ]),
    (2100, "Oppvekst", [
        (2020, "Grunnskole", 42_300_000, 1.02),
        (2021, "Skolefritidsordning", 4_800_000, 0.94),
        (2011, "Barnehage", 28_900_000, 1.07),
        (2023, "Spesialundervisning", 9_600_000, 1.31),
        (2025, "Skoleskyss", 3_400_000, 1.12),
    ]),
    (3100, "Helse og omsorg", [
        (2530, "Institusjonstjenester", 51_200_000, 1.09),
        (2540, "Hjemmetjenester", 38_700_000, 1.16),
        (2410, "Legetjeneste", 7_300_000, 1.03),
        (2320, "Helsestasjon", 3_100_000, 0.91),
        (2531, "Vikarbyrå og innleie", 2_200_000, 1.74),
    ]),
    (4100, "Teknisk", [
        (3320, "Kommunale veier", 12_400_000, 1.21),
        (3450, "Vann og avløp", 18_600_000, 0.96),
        (3810, "Idrett og kulturbygg", 6_900_000, 1.08),
        (3860, "Bygg og eiendom", 22_100_000, 1.02),
        (3390, "Beredskap og brann", 8_800_000, 0.99),
    ]),
    (5100, "Kultur og næring", [
        (3700, "Bibliotek", 2_400_000, 0.97),
        (3750, "Kulturskole", 3_600_000, 1.05),
        (3250, "Næringsutvikling", 4_200_000, 0.72),
    ]),
]

OVERSKRIFTER = [
    "Ansvar", "Ansvarsnavn", "Tjeneste", "Tjenestenavn",
    "Årsbudsjett", "Periodisert budsjett", "Regnskap hittil",
]


def main() -> None:
    random.seed(20260824)  # samme fil hver gang, så kurset er forutsigbart

    wb = Workbook()
    ark = wb.active
    ark.title = f"Per {MANED:02d}.2026"

    ark.append(OVERSKRIFTER)
    for celle in ark[1]:
        celle.font = Font(bold=True)
        celle.alignment = Alignment(vertical="center")

    andel_av_ar = MANED / 12
    for ansvar, ansvarsnavn, tjenester in OMRADER:
        for tjeneste, tjenestenavn, arsbudsjett, avvik in tjenester:
            periodisert = round(arsbudsjett * andel_av_ar)
            # litt tilfeldig støy, så tallene ikke ser konstruerte ut
            stoy = random.uniform(-0.03, 0.03)
            regnskap = round(periodisert * (avvik + stoy))
            ark.append([
                ansvar, ansvarsnavn, tjeneste, tjenestenavn,
                arsbudsjett, periodisert, regnskap,
            ])

    for kolonne, bredde in enumerate([9, 24, 10, 26, 16, 20, 17], start=1):
        ark.column_dimensions[get_column_letter(kolonne)].width = bredde
    for rad in ark.iter_rows(min_row=2, min_col=5, max_col=7):
        for celle in rad:
            celle.number_format = "# ##0"

    ark.freeze_panes = "A2"

    UT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(UT)
    print(f"Skrev {UT.relative_to(HER)} - {ark.max_row - 1} rader")


if __name__ == "__main__":
    main()
