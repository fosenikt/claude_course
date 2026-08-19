# Fosen IKT – startmal for Claude Code

Dette er startpakken kommuneansatte henter inn i prosjektmappa si. Den gir Claude Code
retningslinjene våre, så arbeidet følger en felles standard og er trygt på data.

## Kom i gang
1. Åpne mappa der prosjektet skal ligge i VSCode.
2. Be Claude: «Last ned startmalen fra https://github.com/fosenikt/claude_course og pakk ut innholdet i startmal-mappa her.»
3. Skriv `/start`.

## Hva ligger her
| Fil/mappe | Hva det er |
|-----------|------------|
| `CLAUDE.md` | Retningslinjene Claude alltid følger i prosjektet |
| `.claude/commands/start.md` | `/start` – intervjuer brukeren og finner riktig fremgangsmåte |
| `.claude/commands/sjekk-oppdatering.md` | `/sjekk-oppdatering` – sjekker om malen er oppdatert |
| `.claude/skills/fosen-retningslinjer/` | Byggeregler som lastes inn automatisk |
| `maler/docs/` | Maler for prosjektets `docs/`-mappe |
| `VERSION` | Versjon av malen (brukes til oppdateringssjekk) |

## For Fosen IKT (vedlikehold)
- Oppdater innhold + hev `VERSION` når retningslinjene endres. Brukerne får beskjed via `/sjekk-oppdatering`.
- Malen bor i `startmal/` i repoet `fosenikt/claude_course`. Endres adressen, må den
  oppdateres i `README.md`, `nettside/kom-i-gang/startmal.md` og `sjekk-oppdatering.md`.
- `docs/`-mappa i brukernes prosjekter skal aldri overskrives ved oppdatering – kun malfilene.
