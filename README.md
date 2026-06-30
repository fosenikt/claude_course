# Claude Code-kurs for Fosen-kommunene

Et kurs- og verktøysett som lar ikke-tekniske kommuneansatte løse egne digitaliseringsbehov
med Claude Code – fra enkel dataanalyse til klikkbare prototyper og små løsninger.

Laget og vedlikeholdt av Fosen IKT.

## Innhold

| Mappe | Hva det er |
|-------|------------|
| `nettside/` | Dokumentasjonsnettsiden (MkDocs Material) – kom-i-gang, GDPR, eksempler |
| `startmal/` | Startmalen brukerne henter inn: `CLAUDE.md`, `/start`-intervju, retningslinjer, maler |
| `eksempler/` | Ferdig løste, kjørbare eksempler |

## Eksempler

- **`eksempler/landbruk-driveplikt/`** – engangs-analyse av tre offentlige datasett (filer).
- **`eksempler/havneanlop-aafjord/`** – gjentakende skript mot Kystverkets åpne API.

Begge bruker offentlig tilgjengelige norske data og kjøres med:
```
python src/<script>.py
```
(krever Python + `openpyxl`: `pip install openpyxl`).

## Kjøre nettsiden lokalt
```
pip install mkdocs-material
mkdocs serve
```
Åpne http://127.0.0.1:8000.

## Lisens
Se `LICENSE`.
