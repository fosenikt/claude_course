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

## Startmalen

`startmal/` inneholder **kun det som skal kopieres inn i brukerens prosjektmappe** – ingen
vedlikeholdsfiler. Det gjør nedlastingsinstruksen entydig: «pakk ut innholdet i startmal-mappa
her», uten unntak brukeren må huske.

| Fil/mappe | Hva det er |
|-----------|------------|
| `CLAUDE.md` | Retningslinjene Claude alltid følger i prosjektet |
| `.claude/commands/start.md` | `/start` – intervjuer brukeren og finner riktig fremgangsmåte |
| `.claude/commands/sjekk-oppdatering.md` | `/sjekk-oppdatering` – sjekker om malen er oppdatert |
| `.claude/skills/fosen-retningslinjer/` | Byggeregler som lastes inn automatisk |
| `maler/docs/` | Maler for prosjektets `docs/`-mappe |
| `VERSION` | Versjon av malen (brukes til oppdateringssjekk) |

### Vedlikehold
- Hev `VERSION` når retningslinjene endres. Brukerne får beskjed via `/sjekk-oppdatering`.
- **Legg aldri filer i `startmal/` som ikke skal havne i brukerprosjekter.** Dokumentasjon om
  malen hører hit, i denne fila.
- Endres repo-adressen, må den oppdateres to steder:
  `nettside/kom-i-gang/startmal.md` og `startmal/.claude/commands/sjekk-oppdatering.md`.
- `docs/`-mappa i brukernes prosjekter skal aldri overskrives ved oppdatering – kun malfilene.
- Brukerveiledningen bor på nettsiden (`nettside/kom-i-gang/startmal.md`), ikke her.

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
