# Dette er kursets vedlikeholdsrepo

**Er du kursdeltaker? Da er du i feil mappe.** Denne mappa er kildekoden til kurset, ikke
utgangspunktet for en oppgave. Lukk denne, lag en tom mappe til oppgaven din, åpne den, og
hent startmalen dit – se `nettside/kom-i-gang/startmal.md`.

Startmalen fungerer bare i mappa den er pakket ut i. Kloner du hele repoet, ligger
`.claude/commands/` under `startmal/` og `/start` blir ikke tilgjengelig.

---

## Til deg som jobber på kurset

Repoet inneholder kurs- og verktøysettet som lar ikke-tekniske kommuneansatte i
Fosen-kommunene løse egne digitaliseringsbehov med Claude Code.

| Mappe | Hva det er | Kontekst |
|-------|------------|----------|
| `nettside/` | Dokumentasjonsnettsida (MkDocs Material) | Brukerrettet. Terse og skannbar – oppslagsverk, ikke lærebok. |
| `startmal/` | Det brukerne henter inn i sitt eget prosjekt | **Kun payload.** Ingen vedlikeholdsfiler her – de hører i `README.md`. |
| `presentasjon/` | Lysbilder som selvstendige HTML-filer | Det vi viser fra scenen. Ingen byggesteg, ingen eksterne ressurser. |
| `eksempler/` | Ferdig løste, kjørbare eksempler | Skal kunne kjøres live i et kurs uten oppsett. |

Detaljert vedlikeholdsinfo står i `README.md`. Konvensjoner for lysbilder står i
`presentasjon/LES-MEG.md`.

## Dette er et offentlig repo

- **Ingen persondata.** Heller ikke i eksempeldata. Sjekk de faktiske kolonnene *og*
  `docProps` i Excel-filer før noe legges inn – en offentlig kilde kan likevel levere en fil
  med personnavn i.
- **Ingen kontaktnavn** på ansatte eller innbyggere.
- Genererte resultater (`resultat/`) og bygget nettside (`site/`) er i `.gitignore` og skal
  ikke pushes.

## Skriv norsk

All brukerrettet tekst er på **norsk bokmål**, i klart hverdagsspråk. Det gjelder nettsida,
lysbildene, README-ene i eksemplene og kommentarene i eksempelkoden. Kode og variabelnavn kan
være engelske der det er innarbeidet, men forklaringene er norske.

Bruk ekte norske tegn (æ, ø, å) – også i overskrifter. `mkdocs.yml` er konfigurert med
unicode-slugify nettopp for det.

## Rådene vi gir om drift

Dette gjelder både når du skriver kursinnhold og når du svarer noen som jobber i et
brukerprosjekt. Fullversjonen står i `nettside/videre/produksjon.md`.

**Anbefal:** bygg lokalt → push til GitHub (`fosenikt`) → Fosen IKT tar over og kjører det opp
i vårt eget docker-miljø.

**Anbefal aldri** at en kommuneansatt skaffer egen server, webhosting, skykonto eller domene
til en kommunal løsning – heller ikke «midlertidig», og heller ikke hvor slikt kjøpes. Vi har
miljøet, adressene og sertifikatene. Om et navn utad trengs, hjelper vi med å finne et som
passer i strukturen vår.

**Stack vi kan overta:** Python (analyse, skript), FastAPI (web/API), Streamlit (enkelt
datagrensesnitt), vanlig HTML/CSS/JS (frontend), PostgreSQL (database), PowerShell
(Windows-klient). Noe annet er greit – men det skal avklares før det bygges mye.

**Unntak: privat bruk.** Spør noen om å bruke Claude til noe privat hjemme, uten kommunale
data eller kommunale brukere, gjelder ingenting av dette. Da skal de få råd de kan klare seg
med på egen hånd – velg fritt, kjør hvor de vil. Skillet er kommunale data eller kommunale
brukere, ikke jobb-PC mot hjemme-PC.

## Når du endrer noe som står to steder

Dekkene i `presentasjon/` gjentar innhold fra `nettside/` med vilje – alternativet er en
generator som kan feile rett før et kurs. Prisen er at endringer må gjøres to steder.
`presentasjon/LES-MEG.md` har tabellen over hvilke sider som henger sammen med hvilke bilder.

Endres repo-adressen, må den oppdateres i `nettside/kom-i-gang/startmal.md`,
`startmal/.claude/commands/sjekk-oppdatering.md` og `mkdocs.yml`.

Endres retningslinjene i `startmal/`, hev `startmal/VERSION` – brukerne får beskjed via
`/sjekk-oppdatering`.
