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
