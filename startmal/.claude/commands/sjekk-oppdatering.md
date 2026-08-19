---
description: Sjekk om startmalen har en nyere versjon hos Fosen IKT
---

Sjekk om denne startmalen er oppdatert.

1. Les lokal versjon fra `VERSION` (første linje).
2. Hent siste versjon fra Fosen IKT:
   `https://raw.githubusercontent.com/fosenikt/claude_course/main/startmal/VERSION`
   *(Fosen IKT: bytt til riktig adresse hvis repoet flyttes.)*
3. Sammenlign versjonsnumrene:
   - **Likt:** si kort at malen er oppdatert. Ferdig.
   - **Nyere finnes:** forklar i én setning hva som er nytt (hvis det går fram), og **spør om
     brukeren vil oppdatere**.
4. Hvis ja: hent ned hele innholdet i `startmal/`-mappa fra repoet og legg det over de gamle
   filene – det vil si `CLAUDE.md`, `.claude/`, `maler/` **og `VERSION`**. Glemmer du `VERSION`,
   vil neste sjekk melde om oppdatering på nytt i evighet.

   **Rør aldri brukerens egne prosjektfiler eller `docs/`-mappa** – bare selve malen oppdateres.
   Alt som ligger i `startmal/` i repoet skal kopieres; ingenting annet.
5. Oppsummer hva som ble endret.

Klarer du ikke å nå nettadressen, si det rolig og foreslå at brukeren spør Fosen IKT.
