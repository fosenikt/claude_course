# Eksempel: Budsjettanalyse

En **engangs-analyse** som ble prøvd live i kurs og virket: periodisert budsjettrapport fra
Excel inn, ferdig HTML-rapport med grafer ut.

Svarer på det en enhetsleder faktisk spør om:

> «Hvor ligger vi an, og hva er det som stikker seg ut?»

## Hva den gjør
Leser regnearket og regner ut per tjeneste:

```
avvik = regnskap hittil − periodisert budsjett
```

Rapporten gir nøkkeltall, de ti største overskridelsene, to grafer og en liste over hva som
peker seg ut. På eksempeldataene: **21 tjenester, +6,5 % samlet avvik, 9 tjenester over
5 %-terskelen** – med vikarbruk på topp.

## Kjør den
Ligger i `eksempler/budsjett-analyse/`:

```
python src/lag_testdata.py
python src/budsjett.py
```

Åpne `resultat/budsjett-rapport.html`.

## Poenget
- **Alle kjenner igjen inndataene.** Et periodisert budsjett ser sånn ut i alle kommuner.
- **Resultatet er noe du kan sende til noen** – ikke en tabell i et terminalvindu.
- **Grafene er SVG i selve fila.** Ingen graf-bibliotek, ingen CDN. Rapporten er én fil som
  kan åpnes offline og sendes på e-post. Be om det eksplisitt når du bygger noe selv, ellers
  får du en løsning som ryker på et lukket nett.
- **Se resultatet med et menneskeøye:** periodiseringen i økonomisystemet er sjelden jevn over
  året. Et avvik er en hypotese å ta med til enheten, ikke en konklusjon.
- **Underforbruk er ikke automatisk godt nytt.** Det kan være ubesatte stillinger, forsinket
  aktivitet eller feil periodisering.

## Eksempeldataene er oppdiktede
21 tjenester i fem ansvarsområder, tilfeldig generert med fast `random.seed` – samme tall hver
gang, så en demo ser lik ut hver gang. Ingen ekte kommunale tall, ingen navn. Derfor kan fila
ligge i et offentlig repo.

Skal rapporten kjøres jevnlig for flere enn deg, er det ikke lenger en engangs-analyse –
se [Fra prototype til drift](../videre/produksjon.md).
