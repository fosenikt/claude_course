# Eksempel: Havneanløp

Et **gjentakende skript** som svarer på en ekte forespørsel:

> «Er det mulig å lage en automatisk liste over alle båter som legger seg til havn i Åfjord
> kommune, da de skal faktureres?»

Ja – og uten innlogging, fordi Kystverket har **åpne data**.

## Hva den gjør
To kall mot Kystverkets åpne API (Kystdatahuset):

1. Finn havnene i Åfjord (kommunenr. 5058).
2. Hent alle anløp i perioden – skip, ankomst, avgang, timer i havn.

Resultat: en Excel-fil med ett anløp per rad + en oppsummering per skip.
På ekte data: **18 havner, 391 anløp i 2023, 78 unike skip**.

## Kjør den
Ligger i `eksempler/havneanlop-aafjord/`:

```
python src/havneanlop.py
```

## Poenget
- Claude kan hente data fra et **åpent API**, ikke bare filer.
- En **gjentakende oppgave** blir et skript du kjører når du vil.
- Åpne API-er uten innlogging kan fagpersonen trygt gjøre **selv** – ingen Fosen IKT nødvendig.
- Se resultatet med et menneskeøye: permanent fortøyde fartøy må lukes ut.
