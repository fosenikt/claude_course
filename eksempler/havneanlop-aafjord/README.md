# Eksempel: Havneanløp i Åfjord

Et **gjentakende skript**: henter automatisk alle båter som har lagt til havn i Åfjord
kommune i en periode, og lager et faktureringsgrunnlag i Excel.

Svarer på den ekte forespørselen:
> «Er det mulig å lage en automatisk liste over alle båter som legger seg til havn i Åfjord
> kommune, da de skal faktureres?»

Svaret er ja – og uten innlogging, fordi Kystverket har åpne data.

## Slik kjører du den
```
python src/havneanlop.py
```
Resultatet havner i `resultat/havneanlop-aafjord.xlsx` (ett ark med alle anløp, ett med
oppsummering per skip).

## Datakilde
Kystverkets åpne API (Kystdatahuset), to kall – ingen innlogging:

| Steg | Endepunkt | Hva |
|------|-----------|-----|
| 1 | `GET /api/location/norway/all` | Finn havnene i Åfjord (kommunenr. 5058) |
| 2 | `POST /api/location/time-in-port` | Hent anløp (skip, ankomst, avgang, timer) |

Data er fritt tilgjengelig under norsk lisens for offentlige data (NLOD).

## Hva resultatet inneholder
Per anløp: skip, type, havn, ankomst (eta), avgang (etd) og timer i havn. Pluss en
oppsummering per skip (antall anløp + totale timer) – grunnlaget for fakturering.

!!! merk
    Se gjennom resultatet med et menneskeøye. På ekte data dukker det opp f.eks. fartøy
    som ligger permanent fortøyd (urealistisk mange timer) – de skal neppe faktureres som
    vanlige anløp.

## Hva dette eksempelet viser i kurset
- At Claude kan hente data fra et **åpent API**, ikke bare filer.
- At en **gjentakende oppgave** kan automatiseres til et skript man kjører når man vil.
- At åpne API-er uten innlogging er noe fagpersonen trygt kan gjøre **selv** – det utløser
  ikke behov for Fosen IKT (ingen pålogging, ingen interne systemer).
