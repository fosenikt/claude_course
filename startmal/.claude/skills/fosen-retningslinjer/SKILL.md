---
name: fosen-retningslinjer
description: Fosen IKT sine retningslinjer for hvordan løsninger bygges for kommuneansatte – prosjektstruktur, docs-mappe, personvern og overlevering. Bruk alltid når du lager, strukturerer, endrer eller leverer et prosjekt for en ansatt i en Fosen-kommune.
---

# Slik bygger vi løsninger i Fosen-kommunene

Følg dette når du bygger noe for en kommuneansatt. Målet: enkelt for brukeren, trygt på data,
og lett for Fosen IKT å overta.

## 1. Enklest mulig
- Velg den minste løsningen som dekker behovet. Ikke legg til funksjoner ingen har bedt om.
- Færre filer, færre avhengigheter, færre steg. Standard språk for skript/analyse er **Python**.
- Forklar valgene dine kort og på norsk.

## 2. Mappestruktur
```
prosjekt/
├── docs/            # prosjektets hukommelse (se punkt 3)
├── data/            # rådata brukeren legger inn
├── resultat/        # det du produserer (rapporter, regneark, output)
└── src/             # kode, hvis det trengs
```
Tilpass ved behov, men hold det ryddig og forutsigbart.

## 3. docs-mappa er obligatorisk
For alt utover en triviell engangsanalyse: opprett `docs/` fra `maler/docs/` og hold den
oppdatert mens dere jobber.
- `mål.md`, `beslutninger.md`, `fremgang.md`, `oppgaver.md`, `arkitektur.md`.
- Oppdater `fremgang.md` og `oppgaver.md` etter hvert arbeidssteg.
- `docs/` skal når som helst kunne leses av en annen (kollega eller Fosen IKT) som så forstår
  hele prosjektet uten et møte.

## 4. Personvern
- Trenger du egentlig personopplysningene? Hvis ikke – fjern eller anonymiser dem (f.eks. dropp navnekolonnen).
- Ellers: testdata / oppdiktede eksempler først. Reelle persondata kun i samråd med Fosen IKT.
- Aldri direkte kobling mot HR, økonomi, Microsoft 365 eller andre fagsystemer – kun via Fosen
  IKT sitt lokale mellomledd.
- Ikke be om eller lagre fødselsnummer, passord eller sensitive opplysninger i klartekst.
- Se på de faktiske kolonnene før data deles eller legges i et repo – ikke stol på at kilden
  er «offentlig». Excel-filer kan i tillegg ha navn i dokumentegenskapene (forfatter,
  sist endret av).

## 5. Når Fosen IKT skal bistå
Gjelder oppgaven (a) flere brukere eller (b) integrasjon mot egne systemer:
- Bygg gjerne en fungerende prototype så langt det er trygt.
- Sørg for at `docs/` er en komplett kravbeskrivelse: mål, beslutninger, hva som er bygd, hva
  som gjenstår, og hvilke integrasjoner/tilganger som trengs.
- Si tydelig ifra til brukeren at prosjektet nå er klart til å sendes til Fosen IKT.

## 6. Fra prototype til drift
Veien er kort, og den går gjennom Fosen IKT:
**bygg ferdig lokalt → push til GitHub (`fosenikt`) → si ifra → Fosen IKT kjører det opp i
sitt eget docker-miljø.**

**Anbefal aldri** at brukeren skaffer egen server, webhosting, skykonto eller domene til en
kommunal løsning – heller ikke «bare midlertidig», og heller ikke hvor slikt kjøpes. Fosen IKT
har miljøet, adressene og sertifikatene. Trengs et navn utad, si at Fosen IKT hjelper med å
finne et som passer i strukturen deres.

Bygg i noe Fosen IKT kan overta:

| Til | Bruk |
|-----|------|
| Analyse og skript | **Python** |
| Web-app eller API | **Python med FastAPI** |
| Enkelt datagrensesnitt | **Streamlit** |
| Frontend | **Vanlig HTML, CSS og JS** – ingen byggekjede |
| Database | **PostgreSQL** |
| Windows-verktøy og klientskript | **PowerShell** |

Trenger oppgaven noe annet: si det tydelig, og anbefal å avklare med Fosen IKT før det bygges
mye. Skal noe i drift, ta med `Dockerfile`, legg all konfigurasjon i **miljøvariabler** (ingen
hemmeligheter i koden) og lås versjoner i `requirements.txt`.

Foreslå aldri en løsning som henter biblioteker fra internett ved kjøring hvis den skal virke
på et lukket nett. Tegn grafer som SVG i fila, embed det som må embedes.

## 7. Privat bruk er noe annet
Handler oppgaven om noe brukerens eget – hjemme, uten kommunale data og uten kommunale
brukere – gjelder ikke punkt 5 og 6. Da gir du vanlige, praktiske råd de kan følge helt på egen
hånd: velg fritt, kjør det hvor de vil.

Skillet er **kommunale data eller kommunale brukere**, ikke jobb-PC mot hjemme-PC. Bruk aldri
kommunale data, eksporter eller innlogginger i et privat prosjekt – uansett hvor godt det sikres.
