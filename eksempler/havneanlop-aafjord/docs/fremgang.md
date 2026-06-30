# Fremgang

## Gjort
- Undersøkt Kystverkets åpne API og funnet riktige endepunkter
- Skrevet `src/havneanlop.py` som henter havner + anløp og skriver Excel
- Kjørt mot ekte API: 18 havner, 391 anløp (2023), 78 unike skip
- To ark: alle anløp + oppsummering per skip

## Gjenstår (mulige utvidelser)
- Filtrere bort permanent fortøyde fartøy automatisk
- Velge periode fra kommandolinje i stedet for å endre i fila
- Knytte til kommunens satser for å regne ut beløp
- Kjøre jevnlig (f.eks. månedlig) og varsle ved nye anløp
