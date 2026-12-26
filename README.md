# @halba/design-system

Il design system di Halba in un unico pacchetto, usato da tutti i frontend: sito (halba.ai), dashboard
(sandbox.halba.ai), pagine `pay.halba.ai` e overlay di halba.js.

La fonte è l'artifact **Halba Design System** su claude.ai
(`https://claude.ai/artifact/SNLsXy6NJRXYqoMrXWyvRH`). Le regole (contenuti, colori, tipografia, motion,
immagini) sono in [`upstream/README.md`](upstream/README.md) e nei README dei componenti in
[`upstream/components/`](upstream/components). **Un pezzo che manca si aggiunge prima all'artifact, poi qui.**

## Contenuto

| Percorso | Cosa |
| --- | --- |
| `upstream/` | Copia esatta dei file `project/` dell'artifact (versione `1798279353-8d06`, 26 dicembre 2026): token, bundle, tipi, README e preview. Non modificare a mano: si sovrascrive a ogni aggiornamento. |
| `tokens/tokens.json` | Token (copia di `upstream/tokens.json`), unica fonte. |
| `tokens/tokens.css` | Variabili CSS, tema chiaro su `:root` e scuro su `[data-theme="dark"]`. Generato: `npm run tokens`. |
| `tokens/typography.css` | Classi `hb-type-<stile>` (display-xl, h1, body, label-mono…). Generato. |
| `src/components.css` | CSS dei componenti (classi `hb-*`), copia di `upstream/components/bundle.css`. Generato. |
| `src/bundle.js` | Tutti i componenti come modulo ES, generato da `upstream/components/bundle.js` (`npm run sync`). |
| `src/index.d.ts` | Tipi (da `upstream/components/index.d.ts`, più `className`). Generato. |
| `tailwind/preset.js` | Preset Tailwind 3 che collega le variabili shadcn ai token. |
| `checkout/` | Pagina di pagamento in HTML e CSS senza React (copia di `upstream/checkout/`): `halba-checkout.css`, font Inter facoltativi, sprite delle icone. Regole in [`upstream/checkout.md`](upstream/checkout.md). |
| `brand/` | Marchio (`halba-mark*.svg`), favicon, icone app e logo per la fattura (`halba-invoice-logo.png`, lockup su bianco) (copia di `upstream/brand/`). |
| `upstream/invoice.md`, `upstream/invoice/` | Fattura halba in Odoo: guida, impostazioni del layout (`odoo-settings.json`), testi HTML di testata e piè di pagina, email di invio e promemoria in italiano, inglese e tedesco. Si applicano in Odoo, non nelle app. |
| `catalog/` | Catalogo di token, componenti e storie: `npm run catalog` (porta 4400). |

## Uso

```js
// una volta per app: token + tipografia + componenti
import "@halba/design-system/styles.css";
import { Button, Badge, CheckoutStory } from "@halba/design-system";
```

- **Astro**: con `@astrojs/react`, i componenti statici si usano senza direttiva (HTML puro, zero JS); le storie
  con `client:visible`. Il render lato server mostra lo stato finale, quindi senza JS o con
  `prefers-reduced-motion` si vede subito il risultato.
- **HTML senza React** (pagine `pay.halba.ai`, overlay di halba.js): le classi `hb-*` e le variabili funzionano
  anche scritte a mano, per esempio `<a class="hb-btn hb-btn--primary hb-btn--md">`.
- **Tema scuro**: `data-theme="dark"` su `<html>`. Mai valori esadecimali nel codice delle app.
- **Font**: DM Sans 400/500/600/700 e DM Mono 400/500 da Google Fonts, caricati dall'app; in più Plus Jakarta Sans 700
  solo per la parola `halba` del logo. DM Mono resta per codice, id e importi.

## Componenti

Button (anche come link con `href`, variante `on-brand` sui blocchi colorati), SegmentedControl, Alert, AuthLayout,
PieChart (distribuzioni: OK, KO, Retry), BarChart (valori nel tempo), Logo (marchio e lockup, il nome sempre
`halba` minuscolo), Spinner (`orbit` e `compose`, fatti con il marchio), DocsHeading (titolo di sezione delle docs con link copiabile e id stabile), FilterGroup (chip che filtrano un elenco e vanno a capo; SegmentedControl resta per cambiare vista), i componenti della documentazione
(DocsLayout, DocsHeader, DocsSearch, Endpoint, MethodBadge, CodeBlock, Tabs, Table, Callout), Badge, StatusBadge (gli stati di
pagamento), StatTile, MetricCard, Input, Card, Panel, TextLink, Spinner, Modal, Icon (Lucide), PhotoPanel,
OverlayCard e le storie CheckoutStory, RetryStory (2 o 3 passi con `steps`), RevenueStory. Per la dashboard: ShareBar
(poche parti di un totale, con una spiegazione per riga), PaymentFlow (la storia di un pagamento, dentro un Drawer),
Drawer (pannello laterale per leggere), TerminalStatus, TerminalFrame, IdleScreenUpload e StaffPin. MetricCard
ridimensiona la cifra con la sua larghezza; la riga va in `hb-metric-grid`. Regole della dashboard in
`upstream/README.md` (sezione Dashboard); guida dell'app dei terminali in `upstream/terminal.md`. Statici, tranne
Modal e le storie: si rendono lato server senza JS (anche i due grafici).

Colori dei grafici: `chart-1` (azzurro, serie principale e Retry), `chart-2` (viola), `chart-3`, `chart-4`
(una sola anomalia) e gli stati `chart-success`, `chart-danger`, `chart-warning`, `chart-neutral`; nel preset
Tailwind sono `bg-hb-chart-success` e simili. Riempimenti morbidi senza bordo; solo le linee sono piene (2px).

## Pagina di pagamento

```html
<link rel="stylesheet" href="…/@halba/design-system/checkout.css">
<!-- sprite delle icone (checkout-icons.svg) incollato una volta dopo <body> -->
<div class="halba-checkout halba-checkout--hosted" data-halba-theme="light">…</div>
```

Export: `./checkout.css`, `./checkout-fonts.css` (Inter, facoltativo), `./checkout-icons.svg`, `./checkout/*` (font)
e `./brand/*`. Quattro contenitori (`--hosted`, `--modal`, `--embedded`, `--component`) e la finestra 3DS
(`--challenge`); il merchant imposta `--halba-primary`, `--halba-radius`, `--halba-font`, `--halba-bg`, e
`--halba-on-primary` e `--halba-accent` si calcolano in JavaScript (codice in `upstream/checkout.md`). Gli stati e
le lingue sono nelle anteprime `upstream/components/Checkout*/preview.html`.

## Visual del sito (0.11.0)

Sette componenti per le sezioni del sito che prima usavano segnaposto: `SavedCardsStory`, `CostsStory`,
`ReportsStory`, `RoutingStory`, `FraudStory` e `InStoreStory` (pannelli animati che partono quando entrano nella
vista, ripartono in ciclo e con `prefers-reduced-motion` mostrano subito lo stato finale) e `IconTile` (icona su
riquadro colorato per le card di solo testo). Le story hanno una variante `compact` dove serve (home) e props solo
di testo e array, quindi funzionano come isole Astro. Nuove icone: `shield-check`, `repeat`, `activity`, `lock`,
`key`, `git-branch`, `file-text`, `store`. Dettagli in `upstream/components/<Nome>/README.md`.

## Tipografia (0.10.0)

Dalla 0.10.0 l'interfaccia usa DM Sans al posto di Plus Jakarta Sans:
- **Interlinea più ampia**: `body` 17/28, `body-lg` 19/30, `body-sm` 14/22; i titoli guadagnano 2-8px (`display-xl`
  72/80, `h1` 36/46). Nelle docs i paragrafi passano a 17/28.
- **Titoli meno stretti**: tracking negativo tra -0.005em e -0.03em, mai di più.
- **Etichette** (badge, legende, intestazioni di tabella, occhielli, briciole delle docs): DM Sans 13px semibold in
  maiuscolo e minuscolo normale, non più DM Mono maiuscolo. Il token si chiama ancora `label-mono` per non rompere
  classi e codice.
- **Logo**: la parola `halba` resta in Plus Jakarta Sans 700 (`.hb-logo__word`): l'app deve caricarlo, solo il 700.

## Id unici

Dalla 0.13.1 i componenti senza `id` hanno un identificativo diverso per ogni istanza, da `React.useId()`: Input,
Modal, SegmentedControl, Tabs, Drawer, IdleScreenUpload e StaffPin. Prima due Input senza `id` né `name` avevano lo
stesso, quindi un clic sull'etichetta portava al primo campo. `id` esplicito e `name` valgono come prima; due campi con lo stesso
`name` nella stessa pagina (due moduli) vogliono un `id` ciascuno. Il controllo è in `test/ids.test.mjs` (`npm test`).

### Navigazione delle docs


DocsLayout disegna la navigazione due volte (menu sotto i 900px, colonna sopra; se ne vede una sola). Dalla 0.9.1
ogni copia ha i suoi id, ricavati da `React.useId()` (per esempio `docsnav-r0-menu-0` e `docsnav-r0-full-0`), quindi
una pagina non ha più id duplicati, anche con più DocsLayout. `useId` richiede React 18, che il pacchetto chiedeva già
(`peerDependencies` `>=18`); chi usa il bundle come script classico deve caricare React 18. Gli id sono uguali tra
render lato server e browser.

## Differenze dal bundle originale

`src/bundle.js` è `upstream/components/bundle.js` trasformato da `scripts/build-bundle.mjs`, che cambia solo:

1. `import React` al posto di `window.React`, `export` al posto di `window.Halba`;
2. `reducedMotion()` controlla che `window` esista (render lato server);
3. le storie partono dallo stato finale (progress 1) e ricominciano da 0 quando entrano in vista: senza questo
   il render lato server mostrerebbe un modulo vuoto. Tempi, testi e classi sono invariati.

Se il bundle dell'artifact cambia in quei punti lo script si ferma e va aggiornato.

## Aggiornare dall'artifact

1. Rileggere i file `project/` dell'artifact e sovrascrivere `upstream/` (e `tokens/tokens.json` con
   `upstream/tokens.json`).
2. `npm run sync`: rigenera token, bundle, CSS e tipi. Non tocca `checkout/` e `brand/`, che ricevono anche modifiche
   dirette; per copiarli da `upstream/` (sovrascrivendo i file con lo stesso nome) `node scripts/build-bundle.mjs --assets`.
3. `git diff upstream/` per vedere cosa è cambiato; aggiungere al catalogo i componenti nuovi e al preset
   Tailwind i colori nuovi; `npm run catalog` per controllare.
4. Alzare la versione in `package.json`, committare, `git tag vX.Y.Z`, `git push --follow-tags`, poi aggiornare
   il tag nei frontend.

## Piano di adozione per la dashboard (`colorful-landing-world`)

Non ancora applicato. Un passo per PR, ognuno rilasciabile da solo.

1. **Token e preset Tailwind.** Aggiungere la dipendenza; in `src/index.css` importare
   `@halba/design-system/styles.css` e **togliere** il blocco `:root`/`.dark` di shadcn: le sue variabili HSL
   (`--border`, `--accent`, `--ring`…) hanno gli stessi nomi dei token e li sovrascriverebbero. In
   `tailwind.config.ts` usare `presets: [halba]` e togliere `theme.extend.colors` e `borderRadius`. Cercare
   gli usi diretti di `hsl(var(--…))` nel codice (vanno sostituiti con `var(--…)`) e il selettore del tema
   scuro (`.dark` → `[data-theme="dark"]`, il preset imposta già `darkMode`). Attenzione: in shadcn `accent` è
   lo sfondo di hover (resta così); l'arancio del brand è `bg-hb-accent`. A questo punto la dashboard ha già
   colori, font, raggi e ombre del design system, senza toccare i componenti.
2. **Componenti già nel design system**, schermata per schermata: `Button` (96 import), `Input` (43), `Badge`
   (12) e le card metriche → `MetricCard`. I bottoni diventano pillole e i badge maiuscoli monospazio.
3. **Componenti che mancano** (tabelle, dialog, select, tabs, toast…): prima si aggiungono all'artifact, poi
   al pacchetto, poi si sostituisce il componente shadcn. Fino ad allora restano quelli shadcn, già colorati
   dal preset al passo 1.
4. Quando non resta nessun import da `@/components/ui/*` di un componente, si cancella il suo file.

## Distribuzione

Repository pubblico `alebocca/halba-design-system`, senza registro npm né token. I frontend lo installano da
un tag git:

```json
"@halba/design-system": "github:alebocca/halba-design-system#v0.13.1"
```

Per una nuova versione: `npm test`, aggiornare `version` in `package.json`, committare, `git tag vX.Y.Z`,
`git push --follow-tags`, poi cambiare il tag nei frontend e rifare `npm install`. Il pacchetto non ha passo di
build (moduli ES e CSS), quindi l'installazione da git funziona così com'è.
