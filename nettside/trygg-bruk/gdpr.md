# GDPR og data

Dette handler om **å vurdere risiko**, ikke om å være redd. Tilpass forsiktigheten til hvor
sensitive dataene faktisk er. Spørsmålet er ikke «er dette persondata?», men
**«hva er konsekvensen hvis dette kom på avveie?»**

## Risikotrappa

| Datatype | Eksempel | Hva gjør du |
|----------|----------|-------------|
| 🟢 **Åpne/offentlige** | Matrikkel, gårds- og organisasjonsnavn (også på brreg.no), NIBIO, Kystverket, statistikk uten navn | Bruk fritt – ingen grunn til alarm |
| 🟡 **Interne, ikke sensitive** | Saksnumre, gebyrsatser, lister uten navn | Tenk deg om, men som regel greit |
| 🟠 **Personopplysninger** | Navn koblet til noe, e-post, lønn | Fjern det du ikke trenger · testdata først |
| 🔴 **Sensitive** | Fødselsnummer, helse, barn, straff | Ikke uten Fosen IKT |

!!! tip "Sjekk kolonnene, ikke kildens rykte"
    En offentlig kilde kan likevel levere en fil med navn i. Eksempeldataene i
    [driveplikt-eksempelet](../eksempler/driveplikt.md) kom fra Landbruksdirektoratet, men
    hadde 948 navngitte privatpersoner i en kolonne analysen aldri brukte – de ble tømt før
    fila ble delt. **Organisasjonsnavn er 🟢. Personnavn er 🟠, uansett hvor åpen kilden er.**

## Tre kjøreregler

1. **Fjern det du ikke trenger.** Ofte trenger analysen bare tall og ID – ikke navn.
2. **Testdata først** når oppgaven gjelder personopplysninger.
3. **I tvil = spør.**

## Hvordan Claude beskytter deg

Claude Code har innebygde vern:

- Den **spør om lov** før den kjører kommandoer eller endrer filer.
- Den **nekter som standard å lese hemmeligheter** (passord, API-nøkler) inn i et svar.
- Det du deler behandles av Anthropic (Claudes leverandør). Hva som lagres, og hvor lenge,
  styres av avtalen Fosen IKT har – spør oss hvis du er usikker.

!!! warning "Men: ikke stol blindt på det"
    Se på dette som ekstra sikkerhetsnett, ikke som din garanti. **Ansvaret for hva du deler
    er ditt.** Ikke lim inn sensitive opplysninger «fordi Claude nok håndterer det».

## Når oppgaven krever sensitive persondata

- Koble **aldri** direkte mot HR, økonomi eller Microsoft 365 – kun via Fosen IKT sitt lokale mellomledd.
- Reelle sensitive data skjer alltid i samråd med Fosen IKT.
