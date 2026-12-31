<img src=".github/readme-cover.svg" width="100%" alt="World Atlas — 197 countries in Cover Flow." />

[Visual tour](#tour)　·　[**Explore the atlas ↗**](https://hackero112.github.io/world-countries-atlas-197/)　·　[Data checks](#guide-1)　·　[Quick start](#guide-2)　·　[Verify](#guide-3)

# World Countries Atlas 197

Swipe through the maps or search by capital. Open a country, tap its population and explore the society chapter. The data notes distinguish UN projections from historical profile text.

> **Check a figure**  
> The [country audit](docs/audit-2026-12-31.csv) compares the earlier population figures with the UN mid-year projection. Other profile fields have separate sources and dates.

<sub>I built this project with substantial help from AI tools, from early design through code and revisions.</sub>

---

<a name="tour"></a>

## From a country card to a chapter

<a href=".github/walkthrough.jpg"><img src=".github/walkthrough.jpg" width="100%" alt="The Japan card centred in the Cover Flow carousel." /></a>

<sub>Browser captures of the atlas and country reader.</sub>

1. Swipe or use the arrow keys to move between country cards.
2. Search for `India` and select **Explore country**.
3. Open the population card to jump to **Society**, or use the sidebar to browse other chapters.

### Inside the reader

<a href=".github/after.jpg"><img src=".github/after.jpg" width="100%" alt="The India overview groups its map, key figures and chapter navigation in one place." /></a>

The India overview groups its map, key figures and chapter navigation in one place.

<a name="guide-1"></a>

## Data checks

The atlas covers 193 UN members plus Vatican City, Palestine, Taiwan and Kosovo. Narrative content is a historical snapshot. Verification varies by field.

[Compare all 197 countries](docs/audit-2026-12-31.csv) against the UN July 2026 population projection. Differences include rounding and differences in methodology. This audit does not certify every field. The older static reference and regional generation inputs are archived, not current sources. Rebuilding from them would revert corrections.

- The app selects the UTC year's **medium projection** from [UN DESA World Population Prospects 2024](https://population.un.org/wpp/), or the latest bundled year if unavailable. Values are projections, not live counts. Atlas ranks cover only these 197 entries. The series array contains population, people per km² of land, life expectancy at birth, median age and rank. The bundled file covers 2026–2030. WPP 2024 is pinned. A new UN revision requires reviewing its schema and switching the source.
- The UN nominal GDP row uses [UN Statistics Division](https://data.un.org/Default.aspx) national accounts in millions of current US dollars with the actual reporting year. No matched series for Taiwan, Kosovo or Vatican City. Other estimates and narrative text are separate.
- Leadership corrections for nine profiles have source links. Other political information, economic estimates, travel notes and free text need human review. A profile date does not certify those fields.
- Run `python3 scripts/refresh.py` to rebuild `indicators.json` from public bulk files. The scheduled job targets the 1st and 15th each month, UTC. It uses a standard GitHub-hosted runner and repository write permission, without any user API key. A failed download, missing series or major revision leaves the previous file in place. Review failures under Actions. On Pages the app checks the public main-branch JSON file and falls back to its local snapshot.

## ✨ What you get

- **Interactive 3D Cover Flow atlas** — browse country cards with a keyboard, mouse, trackpad or scroll wheel.
- **Fast search** — find countries by name, capital, demonym, ISO code, language or region.
- **Continent filters** — Africa, Asia, Europe, North America, South America and Oceania.
- **Read progress tracker** — mark countries as read, see completion stats and keep progress in browser `localStorage`.
- **Detailed dossiers** — open any country for identity, geography, government, history, society, economy, culture, symbols and sources.
- **Random discovery** — jump to a random unread country with one click.
- **Export and import** — back up or move your reading data as JSON.
- **Zero-build web app** — serve the project directory on any static host. Keep `index.html`, `atlas.css`, `countries.json`, `indicators.json`, `flags.json` and `shapes.json` together.
- **Open dataset** — `countries.json` contains structured data with **37+ fields** for every country.

## 🗂️ Repository structure

| File | Purpose |
| :--- | :--- |
| [`index.html`](index.html) | Interactive atlas and country reader for GitHub Pages |
| [`countries.json`](countries.json) | Complete structured dataset for all 197 countries |
| [`docs/COUNTRY_REFERENCE.md`](docs/COUNTRY_REFERENCE.md) | Full static reference with continent tables and detailed profiles for all 197 countries |
| [`data/`](data/) | Regional JSON source files |
| [`scripts/`](scripts/) | Build and verification scripts |
| [`README.md`](README.md) | This SEO-friendly project overview |

<a name="guide-2"></a>

## 🚀 Quick start

### Use the live app

Open **https://hackero112.github.io/world-countries-atlas-197/** in any modern browser.

### Run locally

```bash
git clone https://github.com/HackerO112/world-countries-atlas-197.git
cd world-countries-atlas-197
python3 -m http.server 8000
# Open http://localhost:8000
```

### Enable GitHub Pages

1. Go to **Settings → Pages**.
2. Select **Deploy from a branch**.
3. Choose branch **main** and folder **/ (root)**.
4. Save and open **https://hackero112.github.io/world-countries-atlas-197/**.

## 🆓 Free alternative to paid tools

The World Countries Atlas 197 is free and open to use. It replaces paid country-reference subscriptions and data portals:

| Paid tool | What people pay for | Free alternative in World Countries Atlas 197 |
| :--- | :--- | :--- |
| **Encyclopaedia Britannica Online** | Subscription for country articles and statistics | Free profiles for 197 countries with geography, government, society, economy and culture data |
| **World Book Online** | Subscription for student country reference | Free searchable country encyclopedia with flags, maps, capitals and population data |
| **CultureGrams (ProQuest)** | Institutional subscription for country culture guides | Free cultural, demographic and geographic fields in one open JSON dataset |
| **Europa World Plus** | Subscription for country surveys and statistics | Free country overviews, trade, economy and infrastructure data with sources |
| **CountryReports.org** | Paid membership for country profiles | Free interactive atlas, full data export and offline browser tracking |

## 🔎 Keywords and use cases

World atlas, country encyclopedia, 197 countries, sovereign states, flags, capitals, population, GDP, languages, geography, travel reference, study guide, current affairs, general knowledge, open data, JSON dataset, education, offline-capable browser app.

## 📚 Data sources

- **United Nations Statistics Division & DESA** — member status, demographics and population projections.
- **World Bank Open Data** — GDP, sector shares, life expectancy and trade.
- **IMF World Economic Outlook** — GDP per capita, inflation and sovereign debt.
- **CIA World Factbook** — geography, terrain, natural hazards and maritime claims.
- **UNESCO World Heritage Centre** — cultural and natural heritage sites.
- **Wikimedia Commons & FlagCDN** — flags, locator maps and landmark media.
- **National statistical offices** — censuses, holidays and constitutions.

The dataset uses neutral nomenclature and lists the 197 canonical entities. See the [full reference and methodology](docs/COUNTRY_REFERENCE.md#-sources-methodology--license) for details.

<a name="guide-3"></a>

## ✅ Verify

```bash
python3 scripts/verify_all.py
```

## 📄 License

Open source under the **MIT License**. See the [license section](docs/COUNTRY_REFERENCE.md#-sources-methodology--license). Use, fork, adapt and share the atlas and dataset.


## Cover Flow controls and artwork

Swipe or drag the cards, tap a neighboring card, or use the arrow keys. Home and End jump to the ends of the list. Enter opens the profile, Space toggles reading progress, and / focuses search. Use the menu for reading filters, sort order and backups.

The 197 simplified country outlines in `shapes.json` are derived from [Natural Earth via geo-countries](https://github.com/datasets/geo-countries) (PDDL). Each outline is scaled independently for recognition. These illustrations are approximate, omit some small islands and follow the source's boundary conventions. They are unsuitable for comparing size or determining legal borders.

The WebP images in `flags.json` are converted from [flag-icons](https://github.com/lipis/flag-icons) under the [MIT license](FLAG-LICENSE).
