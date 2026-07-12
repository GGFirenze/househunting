# House Hunting

Piccolo toolkit per tenere traccia delle case che state visitando. Include:

- **`template.csv`** — template pronto da importare in Google Sheets (**consigliato per collaborazione a due**).
- **`index.html`** — webapp autonoma, ospitabile su GitHub Pages, per uso singolo o per condividere backup via JSON/CSV.

---

## Quale usare?

### 👉 Google Sheets (consigliato)

Se vuoi collaborare in tempo reale con tua moglie da qualsiasi dispositivo, **Google Sheets è la scelta pragmatica migliore**:

- Editing simultaneo, storico versioni, commenti.
- Sicurezza gratuita: condividi solo con voi due (link privato via Google account).
- App mobile decente per aggiungere annunci al volo.
- Formule, filtri, conditional formatting senza codice.

**Come partire:**
1. Vai su [sheets.new](https://sheets.new) → **File → Import → Upload** → carica `template.csv`.
2. Scegli "Replace spreadsheet" e "Detect automatically" per il separatore.
3. Le formule `=IFERROR(L2/K2;"")` per `£/sqm` e `=IFERROR((Y2+Z2)/2;"")` per `Avg score` si attivano automaticamente. Trascinale in giù quando aggiungi righe (o usa un **ArrayFormula** in riga 1).
4. Menu **Data → Data validation** per creare dropdown su `Status`, `Property type`, `Tenure`, `EPC`, ecc.
5. Menu **Format → Conditional formatting** per colorare le righe per status (es. verde = "Accettata", rosso = "Scartata").
6. **Share** in alto a destra → aggiungi l'email di tua moglie come **Editor**. Fatto.

### 👉 Webapp HTML (`index.html`)

Utile se:
- vuoi un'interfaccia più visuale e specifica per il caso "casa";
- vuoi ospitarla su GitHub Pages come tuo strumento personale;
- ti piace il concetto e magari in futuro vuoi aggiungere un backend (Supabase / Firebase).

**Limite importante da conoscere:** la pagina è statica. I dati sono salvati nel `localStorage` del browser → **ogni dispositivo ha la sua copia, non c'è sync automatica**. Per condividere tra te e tua moglie:
- **Backup manuale**: usa **Esporta JSON** → invialo su WhatsApp → l'altra persona fa **Importa**. Funziona ma è manuale.
- **Sync via repo** (per smanettoni): committate un `data.json` nel repo dopo ogni modifica. Non pratico per uso quotidiano.
- **Aggiungere un backend** (Firebase/Supabase, piani gratuiti): serve un po' di setup ma diventa una vera app collaborativa.

**Deploy su GitHub Pages:**
1. Repo settings → **Pages** → Source: **Deploy from branch** → branch **main**, folder `/ (root)`.
2. Aspetta 1-2 minuti. L'URL sarà `https://ggfirenze.github.io/househunting/`.
3. Il repo è pubblico? **Attenzione**: chiunque vede la pagina, ma i vostri dati stanno solo sul vostro browser (localStorage), quindi non sono pubblici. Il codice sì.

---

## Colonne incluse

Basate sulla tua lista + aggiunte utili per il mercato UK:

| Colonna | Note |
|---|---|
| Status | Da vedere / Visitata / In attesa / Offerta / Accettata / Scartata |
| Date added / Date viewed | Storico |
| Area | Wimbledon, Richmond… |
| Postcode | Per school catchment e TfL zone |
| Address | Indirizzo completo |
| Listing link | Rightmove / Zoopla / OnTheMarket… |
| Property type | Flat / House / Maisonette / Bungalow / Studio |
| Bedrooms / Bathrooms | Numero |
| Size (sqm) | m² |
| Price (£) | Prezzo richiesto |
| £/sqm | **Formula** (auto) |
| Tenure | Freehold / Leasehold / Share of freehold |
| **Lease years left** | Sotto 80 anni → marriage value, costa migliaia estenderlo |
| Service charge (£/anno) | Per Leasehold / Share of freehold |
| **Ground rent (£/anno)** | Voce spesso ignorata ma rilevante |
| **Council tax band** | A–H, impatto mensile |
| EPC | A–G |
| **Chain** | Chain-free è vantaggio in fase di offerta |
| **Year built** | Vittoriana / edwardiana / new-build → manutenzione diversa |
| Floorplan | Link al PDF |
| Garden/Balcony | No / Balcony / Terrace / Garden / Roof terrace |
| Parking | Sì / No / Sì in comune |
| **Commute (min)** | Verso lavoro/scuola |
| **Your score / Her score** (1–10) | Voti separati, molto utile per vedere disallineamenti |
| Avg score | **Formula** (media dei due) |
| Pros | 2-3 parole |
| Cons | 2-3 parole |
| Next step | Seconda visita / offerta / scartare |
| Notes | Libero (rumore, vicini, odori, luce…) |

---

## Sicurezza — riassunto

| Scenario | Sicuro? |
|---|---|
| Google Sheet condiviso solo con voi due | ✅ Sì, protetto da login Google |
| HTML su GitHub Pages, repo **privato** | ⚠️ La pagina non è raggiungibile pubblicamente ma i dati stanno comunque in localStorage locale — sicuri finché lo è il vostro dispositivo |
| HTML su GitHub Pages, repo **pubblico** | ⚠️ Il codice è pubblico, i dati **no** (restano nel browser). Non committare mai `data.json` con info sensibili. |
| HTML + Firebase/Supabase con auth | ✅ Sì, se configurato con regole di sicurezza |

Per il vostro caso concreto (comprare casa a Londra, due persone) → **Google Sheets copre il 95% dei bisogni con zero rischi**.
