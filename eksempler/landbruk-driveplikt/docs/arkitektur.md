# Arkitektur

## Hva er bygd
Ett Python-script (`src/driveplikt.py`) som leser tre filer fra `data/`, kobler dem på
matrikkelnøkkel og skriver en rapport til `resultat/`. Ingen database, ingen server.

## Teknologi
- Python (standardbibliotek + `openpyxl` for Excel).
- Kjøres lokalt: `python src/driveplikt.py`.

## Data
| Inn | Kilde | Nøkkelfelt |
|-----|-------|-----------|
| `jordregister.csv` | NIBIO report1 | gnr/bnr/fnr + Kartet «Jordbr.» |
| `produksjonstilskudd.xlsx` | Landbruksdirektoratet | gnr/bnr/fnr + «Totalt godkjent areal» |
| `leieavtaler.csv` | Manuelt ført | gnr/bnr/fnr + leid_dekar |

Kobling: `(gnr, bnr, fnr)`. Beregning: `udokumentert = jordbruk − omsøkt − leid`.

## Integrasjoner / tilganger som trengs
Ingen. Alle data legges inn som filer manuelt. (NIBIO har også åpent REST-API som en
framtidig versjon kan hente fra automatisk.)

## Slik kjører man den
1. Legg oppdaterte filer i `data/`.
2. Kjør `python src/driveplikt.py`.
3. Åpne `resultat/driveplikt-rapport.xlsx` eller `.md`.

## Kjente svakheter
- Sammenligner samlet jordbruksareal, ikke per arealtype (forenkling vs. originalappen).
- Negative tall skyldes datakvalitet (mer omsøkt enn registrert), ikke driveplikt-brudd.
