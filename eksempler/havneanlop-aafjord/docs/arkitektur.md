# Arkitektur

## Hva er bygd
Ett Python-script (`src/havneanlop.py`) som henter data fra Kystverkets åpne API og skriver
en Excel-fil til `resultat/`. Ingen database, ingen server, ingen innlogging.

## Teknologi
- Python (`urllib` fra standardbiblioteket + `openpyxl` for Excel).
- Kjøres lokalt: `python src/havneanlop.py`.

## Datakilde (Kystdatahuset)
| Kall | Endepunkt | Inn | Ut |
|------|-----------|-----|-----|
| 1 | `GET /api/location/norway/all` | – | Alle havner m/ kommunenr. |
| 2 | `POST /api/location/time-in-port` | `locationIds`, `startDate`, `endDate` (ISO 8601) | Anløp m/ skip, eta, etd, timer |

## Integrasjoner / tilganger som trengs
Ingen. API-et er åpent (NLOD). Enkelte andre endepunkter hos Kystverket (f.eks. oppslag på
MMSI) krever innlogging med Kystinfo.no, men trengs ikke her.

## Slik kjører man den
1. Endre eventuelt `KOMMUNENUMMER`, `START` og `SLUTT` øverst i `src/havneanlop.py`.
2. Kjør `python src/havneanlop.py`.
3. Åpne `resultat/havneanlop-aafjord.xlsx`.

## Kjente svakheter
- Permanent fortøyde fartøy gir urealistisk høye timetall og må lukes ut manuelt.
- Henter hele havnelista (~3 MB) for å finne kommunens havner; greit, men kan caches senere.
