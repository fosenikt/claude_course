# Fra prototype til drift

Alt du bygger i kurset kjører på **din egen maskin**. Denne sida handler om hva som skjer
når noe skal leve videre – og hva du *ikke* skal gjøre.

## Kort fortalt

1. **Bygg det ferdig lokalt.** Få det til å virke hos deg først.
2. **Push til GitHub** – `fosenikt`-organisasjonen. Ta med `docs`-mappa.
3. **Si ifra til oss.** Vi tar over derfra og kjører det opp i **vårt eget docker-miljø**:
   adresse, sertifikat, backup og overvåking.

Du trenger ikke tenke på drift for å begynne. Du trenger bare å ikke bygge deg inn i et hjørne.

!!! warning "Ikke skaff dette selv"
    Ikke kjøp **egen server**, **webhosting**, **skykonto** eller **domene** til en kommunal
    løsning. Heller ikke «bare midlertidig» – det er nesten alltid det som blir permanent.

    Det er ikke prisen som er problemet. Det er at ingen skal sitte som personlig eier av en
    tjeneste kommunen er blitt avhengig av, og at vi ikke kan drifte, sikre eller ta over noe
    vi ikke har tilgang til.

## Domenenavn

Skal løsningen ha et navn utad, **hjelper vi med å finne et som passer i strukturen vår**.
Vi sier ikke hvor du skal kjøpe det – for du skal ikke kjøpe det. Vi har allerede domenene og
sertifikatene.

## Bygg i noe vi kan overta

Dette er den gjeldende standarden. Den finnes for at drift skal være forutsigbar, ikke for å
begrense deg.

| Til | Bruk | Hvorfor |
|-----|------|---------|
| Analyse og skript | **Python** | Standarden vår. Alle kan lese det. |
| Web-app eller API | **Python med FastAPI** | Containeriseres rett, ingen overraskelser |
| Enkelt datagrensesnitt | **Streamlit** | Raskest fra ingenting til brukbart |
| Frontend | **Vanlig HTML, CSS og JS** | Ingen byggekjede å vedlikeholde |
| Database | **PostgreSQL** | Det vi allerede drifter |
| Windows-verktøy og klientskript | **PowerShell** | Finnes på hver klient |

Trenger oppgaven noe annet? Det er helt greit – men **snakk med oss før du bygger mye**.

## Fire ting som gjør overtakelsen enkel

1. **`Dockerfile`** i rota. Trenger ikke være avansert – den skal bare starte løsningen.
2. **All konfigurasjon i miljøvariabler.** Ingen passord, nøkler eller servernavn i koden.
3. **Låste versjoner** – `requirements.txt` med versjonsnumre, ikke bare pakkenavn.
4. **`docs`-mappa.** Den *er* kravbeskrivelsen. Mål, beslutninger, hva som er bygd,
   hva som gjenstår, og hvilke tilganger løsningen trenger.

!!! tip "Test at det virker uten deg"
    Kan en kollega klone repoet og få det til å kjøre ved å følge `docs`, er du klar.
    Må du forklare noe muntlig, hører det inn i `docs`.

## Sjekkliste før du sier «klar»

- [ ] Løsningen virker lokalt, og du vet hvorfor
- [ ] Ingen hemmeligheter i koden eller i git-historikken
- [ ] Ingen persondata i repoet – heller ikke i eksempeldata ([les GDPR-sida](../trygg-bruk/gdpr.md))
- [ ] `docs/mål.md` forklarer hva dette er for noen som aldri har sett det
- [ ] `docs/arkitektur.md` sier hvilke systemer det snakker med, og hvordan
- [ ] Pushet til `fosenikt` på GitHub
- [ ] Fosen IKT er varslet

## Hjemme gjelder andre regler

Vil du prøve Claude på noe privat – bygge noe til deg selv, lære, tulle med et hobbyprosjekt –
er **alt over irrelevant**. Da bestemmer du selv, og du klarer deg helt på egen hånd:
velg det du vil, kjør det hvor du vil, kjøp det du vil.

Skillet er enkelt:

| Situasjon | Hva gjelder |
|-----------|-------------|
| Kommunale data, eller kommunale brukere | Reglene over. Snakk med oss. |
| Ditt eget, hjemme, uten kommunale data | Du bestemmer. Vi støtter det ikke, men vi står ikke i veien. |

!!! danger "Én absolutt grense"
    Bruk **aldri** kommunale data, eksporter eller innlogginger i et privat prosjekt – uansett
    hvor godt du sikrer det.

Og for ordens skyld: å tulle med verktøyet hjemme er den beste måten å lære det. Folk som har
gjort det, får mest ut av det på jobb.
