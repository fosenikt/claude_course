# Eksempel: Driveplikt

En ferdig **engangs-analyse**: tre offentlige datasett kobles på eiendom for å finne dyrka
jord som verken er omsøkt tilskudd på eller leid bort.

## Hva den gjør
Leser jordregister, produksjonstilskudd og leieavtaler, og regner ut per eiendom:

```
udokumentert = jordregister − omsøkt − leid
```

Resultat: en rapport sortert på mest udokumentert areal. På ekte data: 1293 eiendommer,
171 mulige oppfølgingssaker – på minutter.

## Kjør den
Ligger i `eksempler/landbruk-driveplikt/`:

```
python src/driveplikt.py
```

## Poenget
- Claude leser rotete, ekte eksportfiler (semikolon, desimalkomma, Excel med hodelinjer).
- Bare gnr/bnr/fnr + areal brukes. Navnekolonnene er tømt før dataene ble delt – nettopp
  det kurset lærer bort: fjern det du ikke trenger.
- En engangs-analyse kan gjentas årlig, og senere bli kravspek for en full app.
- Se resultatet med et menneskeøye: 479 av radene får negativt areal, altså mer omsøkt enn
  registrert. Det er datakvalitetsavvik, ikke lovbrudd. Rapporten er et utgangspunkt for
  saksbehandling – ikke en dom.
