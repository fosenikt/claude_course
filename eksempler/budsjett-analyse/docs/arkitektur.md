# Arkitektur

```
budsjett-analyse/
├── data/
│   └── budsjett-2026.xlsx      # inndata (oppdiktet, generert)
├── resultat/
│   └── budsjett-rapport.html   # utdata (i .gitignore)
└── src/
    ├── lag_testdata.py         # lager eksempeldataene
    └── budsjett.py             # leser, regner, skriver rapport
```

## Flyt
1. `les()` leser regnearket med openpyxl (`data_only=True`, så formler gir verdier) til en
   liste `Rad`-objekter.
2. `Rad` regner ut `avvik`, `avvik_prosent` og `forbruksgrad` som properties – ingen
   mellomlagring, ingen risiko for at et utregnet felt blir utdatert.
3. `graf_per_ansvar()` og `graf_avvik()` returnerer SVG som tekst.
4. `vurdering()` returnerer en liste ferdig formaterte observasjoner.
5. `bygg()` setter sammen én HTML-streng. `main()` skriver den til `resultat/`.

## Forventede kolonner
`Ansvar` · `Ansvarsnavn` · `Tjeneste` · `Tjenestenavn` · `Årsbudsjett` ·
`Periodisert budsjett` · `Regnskap hittil`

Leses **etter posisjon**, ikke etter navn. Endres kolonnerekkefølgen i eksporten, må `les()`
endres. Navnene i overskriftsrada er dokumentasjon for mennesker.

## Perioden rapporten dekker
Utledes fra navnet på arkfanen (`Per 08.2026`). Feiler det, faller den tilbake på 8/12.
Verdien brukes bare til å si hva «brukt av året» burde ligget på.

## Avhengigheter
`openpyxl`. Ingenting annet – rapporten har ingen kjøretidsavhengigheter i det hele tatt.

## Hva som skjer hvis det slutter å virke
Skriptet kjøres manuelt av én person. Feiler det, merkes det umiddelbart av den som kjørte det.
Ingen andre systemer avhenger av det. Mangler inndatafila, sier `les()` ifra hva som må kjøres.
