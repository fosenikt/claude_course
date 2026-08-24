# Presentasjonsmodus

Lysbilder til kursene våre, som **selvstendige HTML-filer**. Åpne `index.html` for å velge dekk.

Brukerveiledningen står i `index.html` – denne fila er for den som skal *endre* dekkene.

## Filene

| Fil | Hva det er |
|-----|------------|
| `index.html` | Startside: velger dekk, tastaturoversikt, sjekkliste før kurs |
| `kommune-kurset.html` | Dekk 1 – for kommuneansatte, ikke-tekniske |
| `it-demoer.html` | Dekk 2 – internt for IKT, tjue prompter |
| `dekk.css` | Delt utseende for alle dekk |
| `dekk.js` | Delt navigasjon: piltaster, oversikt, notater, tema, kopier-knapper |

## Hvorfor HTML og ikke markdown eller PowerPoint

- **Markdown kan ikke presenteres.** Det er fint å lese gjennom, men ikke å vise fra scenen.
- **Ingen byggesteg.** Rediger HTML-fila, last siden på nytt. Ingen generator som må kjøres,
  ingenting som kan være ute av sync med kilden.
- **Ingen eksterne ressurser.** Ingen webfonter, ingen CDN, ingen `fetch`. Dekkene virker
  offline og på et lukket nett – der en PowerPoint med innebygde lenker ofte ryker.
- **Fungerer som tre ting samtidig:** presentasjon, oppslagsverk (tast `O`) og utdelingsark
  (`Ctrl+P` gir ett bilde per side, notatene blir med).

## Legge til et lysbilde

```html
<section class="lysbilde" data-seksjon="Kom i gang" data-ov="Kort tittel i oversikten">
  <div class="inner">
    <p class="kicker">Overlinje</p>
    <h2>Overskrift</h2>
    <ul class="punkter">
      <li><strong>Poeng</strong> – forklaring</li>
    </ul>
  </div>
  <aside class="notat">
    <p class="tit">Presentatørnotat</p>
    <ul><li>Det du trenger å huske, men ikke skal vise.</li></ul>
  </aside>
</section>
```

- `data-seksjon` grupperer bildet i oversikten (`O`). Uten den havner det under «Uten bolk».
- `data-ov` er teksten i oversikten. Uten den brukes overskriften.
- Rekkefølgen i fila **er** rekkefølgen i presentasjonen. Ingen nummerering å vedlikeholde.

### Klasser du får bruk for

| Klasse | Til |
|--------|-----|
| `lysbilde tittel` | Åpnings- og avslutningsbilde (lys flate) |
| `lysbilde bolk` | Kapittelskille (farget flate) |
| `lysbilde bred` | Bredere innhold – bruk til store tabeller |
| `ul.punkter` / `ol.steg` | Kulepunkter og nummererte steg |
| `.kort` | Rad med 2–4 like bokser |
| `.ramme` / `.ramme.pass` / `.ramme.stopp` | Nøytral · gul advarsel · rød grense |
| `.merke.ok` / `.warn` / `.stop` | Små statusmerker |
| `pre.prompt` | Prompt-blokk. Får kopier-knapp automatisk. |
| `.krever` med `.chip` | «Trenger: …»-linja på demobildene |

Prompt-blokker: pakk URL-er i `<span class="url">` og instrukser til Claude i
`<span class="hint">`. Innholdet i `<code>` kopieres ordrett, hint inkludert.

## Presentatørnotater

Notatene er **skjult som standard** og vises med `N`. De ligger i samme fil som dekket, så en
deltaker som får fila kan trykke `N` og lese dem. Skriv dem derfor slik at det ikke er noe
problem: timing, hva som skal vektlegges, hva som pleier å gå galt. Ingenting om publikum som
du ikke ville sagt høyt.

## Duplisering mot nettsida

Dekkene gjentar innhold fra `nettside/`. Det er et **bevisst valg**: alternativet er en
generator som må kjøres, og som kan feile rett før et kurs.

Prisen er at endringer må gjøres to steder. Endrer du noe av dette på nettsida, sjekk dekk 1:

| Endring på nettsida | Bilde i `kommune-kurset.html` |
|---------------------|-------------------------------|
| `kom-i-gang/installasjon.md` | «Installer» |
| `kom-i-gang/startmal.md` | «Hent startmalen», «/start» |
| `tenke/kategorier.md` · `hva-kan-loses.md` | «De fem oppgavetypene» og de fire typebildene |
| `trygg-bruk/gdpr.md` | «Risikotrappa», «Tre kjøreregler» |
| `videre/produksjon.md` | Bolken «Fra prototype til drift» i dekk 2 |

## Etter et kurs

Gikk noe galt, skriv det inn i presentatørnotatet på bildet det gjelder – ikke i hukommelsen.
Notatene er stedet den erfaringen overlever til neste gang.
