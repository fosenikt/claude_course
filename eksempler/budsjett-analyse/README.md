# Eksempel: Budsjettanalyse

En **engangs-analyse** som ble prøvd live i kurs og virket: en periodisert budsjettrapport
fra Excel inn, en ferdig HTML-rapport med grafer ut.

Svarer på det en enhetsleder faktisk spør om:
> «Hvor ligger vi an, og hva er det som stikker seg ut?»

## Slik kjører du den

```
python src/lag_testdata.py      # lager eksempeldataene (én gang)
python src/budsjett.py          # lager rapporten
```

Åpne `resultat/budsjett-rapport.html` i nettleseren.

Krever Python og `openpyxl` (`pip install openpyxl`).

## Hva den gjør

Leser `data/budsjett-2026.xlsx` og regner ut per tjeneste:

```
avvik = regnskap hittil − periodisert budsjett
```

Rapporten inneholder:

| Del | Innhold |
|-----|---------|
| Nøkkeltall | Årsbudsjett, periodisert, regnskap, samlet avvik |
| De ti største overskridelsene | Sortert på kroner, med avvik i prosent og forbruksgrad |
| Graf per ansvar | Periodisert budsjett mot regnskap, som stolpediagram |
| Graf per tjeneste | Prosentavvik, størst først, fargelagt etter terskel |
| «Hva peker seg ut» | Automatiske, etterprøvbare observasjoner |

## Rapporten er én fil

Grafene tegnes som **SVG rett i HTML-fila**. Ingen graf-bibliotek, ingen CDN, ingen server.
Det betyr at rapporten:

- kan åpnes rett fra fil, også uten nett
- kan sendes videre på e-post som én vedlagt fil
- ser like ut hos mottakeren som hos deg
- følger lyst eller mørkt tema automatisk

Det er verdt å be om eksplisitt når du bygger noe selv – ellers får du gjerne en løsning som
henter et bibliotek fra internett og går i stykker på et lukket nett.

## Eksempeldataene

`data/budsjett-2026.xlsx` er **oppdiktet**. 21 tjenester i fem ansvarsområder, med tall som er
tilfeldig generert rundt et forbruksmønster. Ingen ekte kommunale tall, ingen navn – derfor
kan fila ligge i et offentlig repo.

`src/lag_testdata.py` bruker fast `random.seed`, så fila blir identisk hver gang. Det gjør
kurset forutsigbart: alle får samme tall, og demoen ser lik ut hver gang.

## Poenget i kurset

- **Alle kjenner igjen inndataene.** Et periodisert budsjett ser sånn ut i alle kommuner.
- **Resultatet er noe man kan sende til noen.** Ikke en tabell i et terminalvindu.
- **Tall ut av en analyse er en hypotese, ikke en konklusjon.** Rapporten sier selv at
  periodiseringen i økonomisystemet sjelden er jevn over året, og at avvik må ses mot hva
  enheten faktisk gjør i perioden.
- **Underforbruk er ikke automatisk godt nytt.** Det kan være ubesatte stillinger, forsinket
  aktivitet eller feil periodisering. Rapporten flagger det største underforbruket også.

## Vil du gjøre dette på egne tall?

Bytt ut fila i `data/` med din egen eksport, og sjekk at kolonnenavnene stemmer med de
`src/budsjett.py` forventer (står øverst i fila). Trenger du å justere terskelen for hva som
regnes som et avvik, står den som `TERSKEL_PROSENT`.

> **Før du bruker ekte tall:** budsjettall er som regel 🟡 interne, ikke persondata – men se
> gjennom kolonnene før du deler resultatet. Excel-filer har navn i dokumentegenskapene også.
> Se [GDPR-sida](../../nettside/trygg-bruk/gdpr.md).

Skal rapporten kjøres jevnlig for flere enn deg, er det ikke lenger en engangs-analyse –
se [Fra prototype til drift](../../nettside/videre/produksjon.md).
