# Eksempel: Driveplikt-analyse

Et komplett **engangs-analyse**-eksempel: Claude leser tre offentlige datasett, kobler dem
på eiendom og finner dyrka jord som verken er omsøkt produksjonstilskudd på eller leid bort
– altså areal som kanskje ikke er i drift.

Dette er den typiske oppgaven som før tok dager manuelt, og som her løses på minutter uten
en eneste linje kode skrevet for hånd.

## Slik kjører du den
```
python src/driveplikt.py
```
Resultatet havner i `resultat/` (Excel + en lesbar oppsummering), og en topp-15 vises i terminalen.

## Datasettene (`data/`)
| Fil | Kilde | Innhold |
|-----|-------|---------|
| `jordregister.csv` | NIBIO (report1) | Jordbruksareal per eiendom |
| `produksjonstilskudd.xlsx` | Landbruksdirektoratet | Godkjent omsøkt areal per eiendom |
| `leieavtaler.csv` | Føres manuelt i kommunen | Bortleid areal (her: noen eksempelrader) |

Alt er offentlig tilgjengelige norske data. Analysen bruker bare gnr/bnr/fnr + areal.
Navnekolonnene i tilskuddsfila (`Navn eier`, `Navn søker`, `Orgnr.`) er **tømt før fila ble
lagt her** – de trengs ikke for analysen, så de skal ikke ligge i et offentlig repo.
Overskriftene står igjen med vilje, slik at du ser hva som ble fjernet.

## Logikken
```
udokumentert = jordregister − omsøkt (godkjent) − leid     (per eiendom)
```
- **Stort positivt tall** → dyrka jord uten tilskudd/leie → kandidat for oppfølging.
- **Negativt tall** → mer er omsøkt enn jordregisteret viser → datakvalitetsavvik, ikke brudd.

## Hva dette eksempelet viser i kurset
- At Claude kan lese rotete, ekte eksportfiler (semikolon, desimalkomma, hodelinjer, Excel).
- At man kobler flere kilder på en nøkkel og regner ut noe nyttig.
- At man fjerner persondata man ikke trenger.
- At en engangs-analyse lett kan gjentas årlig – og senere bli en kravspek for en full app.

> Logikken er hentet fra en tidligere, intern driveplikt-applikasjon som ble for stor å
> vedlikeholde. Poenget med kurset er nettopp at fagpersonen selv kan eie og kjøre en
> enklere versjon som denne.
