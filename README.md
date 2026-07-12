# House Hunting

Small toolkit for tracking properties you're viewing. It includes:

- **`template.csv`** — ready-to-import Google Sheets template (**recommended for two-person collaboration**).
- **`index.html`** — self-contained web app, hostable on GitHub Pages, for personal use or JSON/CSV backups.

---

## Which one should you use?

### 👉 Google Sheets (recommended)

If you want real-time collaboration from any device, **Google Sheets is the pragmatic best choice**:

- Simultaneous editing, version history, comments.
- Free security: share with just the two of you (private link via Google account).
- Decent mobile app for adding listings on the go.
- Formulas, filters, conditional formatting — no code needed.

**How to start:**
1. Go to [sheets.new](https://sheets.new) → **File → Import → Upload** → upload `template.csv`.
2. Choose "Replace spreadsheet" and "Detect automatically" for the separator.
3. The formulas `=IFERROR(L2/K2;"")` for `£/sqm` and `=IFERROR((Y2+Z2)/2;"")` for `Avg score` are already in place. Drag them down as you add rows (or use an **ArrayFormula** in row 1).
4. **Data → Data validation** to create dropdowns on `Status`, `Property type`, `Tenure`, `EPC`, etc.
5. **Format → Conditional formatting** to colour rows by status (e.g. green for "Offer accepted", red for "Rejected").
6. **Share** in the top right → add your wife's email as **Editor**. Done.

### 👉 HTML web app (`index.html`)

Useful if:
- you want a more visual, purpose-built interface;
- you want to host it on GitHub Pages as your personal tool;
- you like the idea and might later add a backend (Supabase / Firebase).

**Important limitation:** the page is static. Data is saved in the browser's `localStorage` → **each device keeps its own copy, there's no automatic sync**. To share between you and your wife:
- **Manual backup**: use **Export JSON** → send it via WhatsApp → the other person clicks **Import**. Works but manual.
- **Sync via repo** (for the tech-inclined): commit a `data.json` in the repo after each change. Not practical for daily use.
- **Add a backend** (Firebase/Supabase — generous free tiers): a bit of setup, but it becomes a real collaborative app.

**Deploy on GitHub Pages:**
1. Repo settings → **Pages** → Source: **Deploy from branch** → branch **main**, folder `/ (root)`.
2. Wait 1-2 minutes. URL will be `https://ggfirenze.github.io/househunting/`.
3. Is the repo public? **Heads up**: anyone can open the page, but your data lives only in your browser (localStorage), so it stays private. The code doesn't.

---

## Included columns

Based on the user's original list + additions tailored for the UK market:

| Column | Notes |
|---|---|
| Status | To view / Viewed / On hold / Offer made / Offer accepted / Rejected |
| Date added / Date viewed | History |
| Area | Wimbledon, Richmond… |
| Postcode | For school catchment and TfL zone |
| Address | Full address |
| Listing link | Rightmove / Zoopla / OnTheMarket… |
| Property type | Flat / House / Maisonette / Bungalow / Studio |
| Bedrooms / Bathrooms | Count |
| Size (sqm) | m² |
| Price (£) | Asking price |
| £/sqm | **Formula** (auto) |
| Tenure | Freehold / Leasehold / Share of freehold |
| **Lease years left** | Below 80 years → marriage value, costs thousands to extend |
| Service charge (£/yr) | For Leasehold / Share of freehold |
| **Ground rent (£/yr)** | Often overlooked but relevant |
| **Council tax band** | A–H, monthly impact |
| EPC | A–G |
| **Chain** | Chain-free is an advantage when making an offer |
| **Year built** | Victorian / Edwardian / new-build → very different maintenance |
| Floorplan link | Link to the PDF |
| Outdoor space | No / Balcony / Terrace / Garden / Roof terrace |
| Parking | Yes / No / Shared |
| **Commute (min)** | To work/school |
| **Your score / Her score** (1–10) | Separate scores — great for spotting disagreements |
| Avg score | **Formula** (average of the two) |
| Pros | 2-3 words |
| Cons | 2-3 words |
| Next step | Second viewing / offer / reject |
| Notes | Free text (noise, neighbours, smells, light…) |

---

## Security — summary

| Scenario | Secure? |
|---|---|
| Google Sheet shared with just the two of you | ✅ Yes, protected by Google login |
| HTML on GitHub Pages, **private** repo | ⚠️ The page isn't publicly reachable, but data still lives in local `localStorage` — safe as long as your device is |
| HTML on GitHub Pages, **public** repo | ⚠️ The code is public, but the data is **not** (stays in the browser). Never commit a `data.json` with sensitive info. |
| HTML + Firebase/Supabase with auth | ✅ Yes, if configured with proper security rules |

For your concrete case (buying a house in London, two people) → **Google Sheets covers 95% of the needs with zero risk**.
