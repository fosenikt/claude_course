# Slik tenker du

`/start` gjør dette for deg – men her er tankegangen.

```mermaid
graph TD
    A[Jeg har en oppgave] --> B{App, eller bare et svar?}
    B -->|Svar/rapport| C[1. Analysere filer]
    B -->|Kjøre igjen| D[2. Automatisere oppgave]
    B -->|App| E{Flere brukere?}
    E -->|Bare meg| F[3. Lokal app]
    E -->|Ja| G{Kobling mot egne systemer?}
    G -->|Nei| H[4. App for flere]
    G -->|Ja| I[5. App med integrasjon]
```

Type 1–3 gjør du selv. Type 4 og 5 kan du gjerne bygge selv også, men da
[må Fosen IKT bistå](../hva-kan-loses.md#når-bør-du-koble-inn-fosen-ikt): med drift når
flere skal bruke løsningen, og med tilgang og sikkerhet når den kobles mot egne systemer.

## docs-mappa

Startmalen lager en **`docs`-mappe** i prosjektet ditt. Der skriver Claude ned mål, beslutninger og fremgang.

- Ta opp tråden når som helst: «les docs-mappa».
- En kollega kan overta uten møte.
- `docs`-mappa **er** kravbeskrivelsen når noe går videre til Fosen IKT.
