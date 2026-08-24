# Claude Code-kurs for Fosen-kommunene

Et kurs- og verktøysett som lar ikke-tekniske kommuneansatte løse egne digitaliseringsbehov
med Claude Code – fra enkel dataanalyse til klikkbare prototyper og små løsninger.

Laget og vedlikeholdt av Fosen IKT.

## Innhold

| Mappe | Hva det er |
|-------|------------|
| `nettside/` | Dokumentasjonsnettsiden (MkDocs Material) – kom-i-gang, GDPR, drift, eksempler |
| `startmal/` | Startmalen brukerne henter inn: `CLAUDE.md`, `/start`-intervju, retningslinjer, maler |
| `presentasjon/` | Presentasjonsmodus: lysbilder som selvstendige HTML-filer |
| `eksempler/` | Ferdig løste, kjørbare eksempler |

`CLAUDE.md` i rota forteller Claude at dette er vedlikeholdsrepoet – ikke utgangspunktet for
en deltakeroppgave. **Ikke fjern den.** Uten den leser Claude `README.md` som oppgaven sin og
oppfører seg som en utvikler av kurset overfor en kursdeltaker.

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

## Presentasjonsmodus

`presentasjon/` inneholder det vi viser fra scenen. Åpne `presentasjon/index.html` – ingen
server, ingen internett, dobbeltklikk og presenter.

| Fil | Dekk |
|-----|------|
| `kommune-kurset.html` | For kommuneansatte: installasjon → startmal → `/start` → oppgavetyper → GDPR |
| `it-demoer.html` | Internt for IKT: tjue prompter, og bolken om prototype til drift |

Tast `O` for oversikt, `N` for presentatørnotat, `D` for mørkt tema, `Ctrl+P` for utdelingsark.
Konvensjoner for å legge til lysbilder står i `presentasjon/LES-MEG.md`.

### Vedlikehold
- **Ingen byggesteg.** Innholdet står rett i HTML-fila. Rediger og last siden på nytt.
- `dekk.css` og `dekk.js` deles av begge dekk og må ligge i samme mappe som HTML-filene.
- Dekkene **gjentar** innhold fra `nettside/` med vilje. `presentasjon/LES-MEG.md` har tabellen
  over hvilke sider som hører til hvilke lysbilder – oppdater begge.

## Eksempler

| Eksempel | Type | Kjør |
|----------|------|------|
| `eksempler/budsjett-analyse/` | Engangs-analyse → HTML-rapport med SVG-grafer | `python src/lag_testdata.py` så `python src/budsjett.py` |
| `eksempler/pc-inventar/` | Desktop-app (PowerShell + WinForms) | `powershell -ExecutionPolicy Bypass -File src\inventar.ps1` |
| `eksempler/landbruk-driveplikt/` | Engangs-analyse av tre offentlige datasett | `python src/driveplikt.py` |
| `eksempler/havneanlop-aafjord/` | Gjentakende skript mot Kystverkets åpne API | `python src/havneanlop.py` |

De to første ble prøvd live i kurs og virket. Alle fire skal kunne kjøres foran en sal uten
oppsett – test dem på maskinen du presenterer fra før kurset.

Python-eksemplene krever `openpyxl` (`pip install openpyxl`). Eksempeldataene i
`budsjett-analyse` er oppdiktede og genereres av et skript med fast seed, så en demo ser lik
ut hver gang.

> **`src/inventar.ps1` må lagres som UTF-8 med BOM.** Uten BOM tolker Windows PowerShell 5.1
> norske tegn feil. Sjekk det hvis du redigerer fila i en editor som ikke bevarer BOM.

## Råd om drift

`nettside/videre/produksjon.md` er kilden: bygg lokalt → push til GitHub (`fosenikt`) → Fosen
IKT kjører det opp i vårt docker-miljø. **Anbefal aldri** at en kommuneansatt skaffer egen
server, hosting, skykonto eller domene – og aldri hvor slikt kjøpes.

Samme regler er lagt inn tre steder, slik at Claude følger dem uansett hvor den står:
`CLAUDE.md` i rota, `startmal/CLAUDE.md` og
`startmal/.claude/skills/fosen-retningslinjer/SKILL.md` (punkt 6 og 7). Endrer du reglene, endre
alle tre og hev `startmal/VERSION`.

## Kjøre nettsiden lokalt
```
pip install mkdocs-material
mkdocs serve
```
Åpne http://127.0.0.1:8000.

## Lisens
Se `LICENSE`.
