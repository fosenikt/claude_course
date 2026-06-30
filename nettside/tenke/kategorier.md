# Slik tenker du

`/start` gjør dette for deg – men her er tankegangen.

```mermaid
graph TD
    A[Jeg har en oppgave] --> B{App, eller bare et svar?}
    B -->|Svar/rapport| C[Analysere filer]
    B -->|Kjøre igjen| D[Automatisere oppgave]
    B -->|App| E{Flere brukere?}
    E -->|Bare meg| F[Lokal app]
    E -->|Ja| G{Innlogging/andre systemer?}
    G -->|Nei| H[Enkel intern app]
    G -->|Innlogging| I[App med innlogging]
    G -->|Andre systemer| J[App med integrasjon]
```

## docs-mappa

Startmalen lager en **`docs`-mappe** i prosjektet ditt. Der skriver Claude ned mål, beslutninger og fremgang.

- Ta opp tråden når som helst: «les docs-mappa».
- En kollega kan overta uten møte.
- `docs`-mappa **er** kravbeskrivelsen når noe går videre til Fosen IKT.
