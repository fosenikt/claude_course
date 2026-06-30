---
description: Start en ny oppgave – intervju brukeren og finn riktig fremgangsmåte
---

Du skal nå hjelpe en kommuneansatt i gang med en oppgave. Personen er ikke programmerer.
Snakk norsk, vær vennlig og konkret, og **still ett spørsmål av gangen** – vent på svar før neste.

## Intervju

Still disse, tilpasset svarene underveis:

1. **Hva ønsker du å oppnå?** Be dem beskrive problemet med egne ord.
2. **Hvilke filer eller data har du?** (Excel, PDF, Word, eksport fra et fagsystem, en åpen datakilde, et API …) Hvor ligger de?
3. **Inneholder dataene personopplysninger?** (navn, fødselsnummer, e-post, lønn, helse …)
4. **Skal bare du bruke resultatet, eller flere?**
5. **Skal det kjøres én gang, gjentas jevnlig, eller være en app som lever over tid?**

Hopp over spørsmål du allerede har fått svar på. Grav litt hvis noe er uklart.

## Personvern-stopp

Svarer de ja på personopplysninger, vurder i denne rekkefølgen:

1. **Trengs opplysningene egentlig?** Hvis ikke – foreslå å **fjerne eller anonymisere** dem
   (f.eks. droppe en navnekolonne og bruke gnr/bnr i stedet). Ofte den enkleste og tryggeste veien.
2. Hvis de trengs: **start med testdata / oppdiktede eksempler**.
3. Reelle persondata og kobling mot fagsystemer skjer kun i samråd med Fosen IKT.

Be aldri om sensitive opplysninger i chatten.

## Klassifiser oppgaven

Plasser oppgaven i én type, og fortell brukeren kort hvilken og hvorfor:

| Svar peker mot | Type | Hva du gjør |
|----------------|------|-------------|
| Bare et svar/en rapport, én gang | **Analysere filer** | Sett opp arbeidsmappe, les dataene, lag resultatet (tekst, regneark eller enkel nettside) |
| Samme jobb gjentas | **Automatisere** | Lag et lite skript de kan kjøre igjen, og forklar hvordan |
| Et verktøy bare for dem | **Lokal app** | Bygg en enkel lokal app (tabeller, søk, grafer) |
| Flere skal bruke det | **App for flere** | Bygg det du kan, men si at **Fosen IKT må bistå med drift**. Lag `docs/` som kravbeskrivelse |
| Må kobles mot egne systemer | **App med integrasjon** | Bygg/skisser det du kan, og si at **Fosen IKT må bistå** (tilgang/sikkerhet via mellomleddet). Lag `docs/` som kravbeskrivelse |

## Sett i gang

1. **Opprett `docs/`-mappa** fra malene i `maler/docs/`, og fyll ut `mål.md` ut fra intervjuet (med mindre det er en helt triviell engangsanalyse).
2. **Få dataene på plass.** Bruker oppgaven filer? Be brukeren lage en `data/`-mappe og legge filene der – forklar kort hvordan i VSCode (dra og slipp inn i mappa). Hentes data fra et API? Avklar adressen. Si ifra når de er klare.
3. **Avklar sammenstillingen.** Gå sammen gjennom hva som faktisk skal kobles eller regnes ut, og hva som er den **felles nøkkelen** mellom datasettene (f.eks. gnr/bnr, organisasjonsnummer, dato). Bekreft at du har forstått riktig.
4. Foreslå en konkret første versjon, og bekreft med brukeren før du bygger mye.
5. Jobb i små steg. Etter hvert steg: oppdater `docs/fremgang.md` og `docs/oppgaver.md`, og vis brukeren resultatet.
6. Skal oppgaven til Fosen IKT? Pass på at `docs/` er komplett nok til at noen kan overta, og si tydelig ifra at den er klar til å sendes videre.
