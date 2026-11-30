# NUTRIX 4.9 — Consistency Engine

Identical text-only requests reuse a locally stored nutritional recipe. Simple explicit total weights are scaled deterministically; explicit ingredient quantities and preparation qualifiers are preserved in cache keys. A generic garlic pasta reference (94% cooked pasta, 3% oil, 3% garlic, no cheese assumed) is available offline. Other meals use the existing hybrid pipeline, then store a complete validated result. The cache holds up to 100 recipes and is included in local backups. User corrections are stored when saving a Smart Scan meal. Use **Weitere Optionen > Neu analysieren (ohne Rezeptcache)** to refresh a recipe. Photos are not cached or matched to text recipes. Different preparation descriptions may require a new analysis. Cached estimates are not measured nutritional values. The full BLS dataset remains absent. Missing micronutrients remain unknown. Gemini temperature is set to zero to reduce variability on new requests; this does not guarantee determinism. The frontend cache is what provides repeatability. Cache eviction, clearing local data, or switching devices may produce new estimates. Existing security limitations remain.

## Deployment

Upload `index.html`, `sw.js`, `manifest.json`, both icons and optionally `README.md` to the existing GitHub Pages repository. Deploy `worker.txt` to the existing Cloudflare Worker to use the updated inference configuration. Keep existing secrets and model configuration. Back up existing data first. No additional key is required.

## Tests

Run `node consistency-test.cjs` and `python consistency-browser-test.py` in addition to the prior tests. New tests cover reference calculation, aliases, recipe variants, scaling, validation and offline mobile Chromium logging without fetch calls. Physical iOS and live Gemini tests were not performed. The reference recipe is an assumption, not a weighed-meal benchmark.

---

# NUTRIX 4.8 – Cycle & Dark Mode

Dark mode is the default for new installations; existing theme preferences are preserved. The optional cycle tracker includes month navigation, daily bleeding and symptom logs, mood, pain, temperature, notes, cycle history and descriptive symptom counts. Period predictions use recent recorded intervals or the configured default; displayed ranges are heuristic, not validated confidence intervals. Possible fertile days are calendar estimates only, not contraception or ovulation confirmation. Cycle data remains in local browser storage and is included in unencrypted backups.

Deployment: upload index.html, sw.js, manifest.json and both icons to GitHub Pages. The 4.7 Worker is unchanged and included for completeness. Existing credentials stay unchanged.

Tests: node test.cjs; node hybrid-test.cjs; node scanner-test.cjs; node worker-test.mjs; python cycle-browser-test.py; python desktop-test.py; python simple-test.py. These passed in this environment using Chromium and mocked external APIs where applicable. Physical iOS/Android tests and clinical validation remain outstanding.

---

# NUTRIX 4.6 — Nutrition engine update

## Deployment
Replace `index.html` and `sw.js` in the existing GitHub Pages root. Replace the Cloudflare Worker code with `worker.txt` (identical to `worker.mjs`) and deploy. Existing secrets and the configured `GEMINI_MODEL` remain unchanged. `USDA_API_KEY` is optional. Export a backup before updating; storage keys are unchanged.

## Changes
- Canonical food-name matching for cooked pasta variants, including “Spaghetti, gegart”; raw and dry preparations stay separate.
- Reconcile simple explicit total meal weights, preserving relative ingredient proportions.
- Automatically query the optional USDA endpoint and Open Food Facts for unresolved foods. Only unique canonical exact matches are accepted automatically; other results require manual confirmation.
- Batch request Gemini for estimated kcal/protein/carbohydrate/fat per 100 g when database matching fails. Estimates carry a source label and are validated for nonnegative values, energy/macro consistency and plausible mass. These checks do not prove nutritional accuracy. Unknown vitamins, minerals, fiber and sugar are not estimated by the fallback. Daily tracking sums known values only.
- Hide incomplete totals and disable saving when ingredients remain unresolved; allow users to correct assignments. Retain the current mobile scanner, barcode support and desktop navigation alignment.
- Connection diagnostics now accepts Worker versions 4.3–4.6; the new fallback specifically requires 4.6.

## Data sources and limitations
Local references are generic approximations; USDA search requires the optional key; automatic matching remains conservative and does not implement full semantic search. Full BLS 4.0 dataset integration is not included (the official download returned a security challenge during research). Open Food Facts search is best suited to branded products. Missing values are not proof of zero intake. The fallback can require an additional Gemini request per meal, consuming free-tier quota. Portion ranges do not include nutrient-composition uncertainty. No live API, real iPhone, or weighed-meal accuracy benchmark has been performed. Existing security findings remain open.

## Tests
Run `node test.cjs`, `node hybrid-test.cjs`, `node scanner-test.cjs`, `node worker-test.mjs`, `python browser-test.py`, `python desktop-test.py`, and `python accuracy-browser-test.py` with Playwright, Pillow and Chromium installed. API responses are mocked. The garlic pasta regression fixture produces approximately 891 kcal for 500 g, not a measured nutrition value.

## Version 4.7

Gemini returns optional per-100 g macro estimates alongside recognized ingredients, including whole dishes. Local and optional USDA matches take precedence. Valid same-response estimates avoid a separate estimation request; unresolved or invalid results display an explicit error and retain the capture form. Ingredient editing is collapsed by default. Update index.html, sw.js and the deployed Worker (worker.txt). Existing secrets remain unchanged. Tests: node test.cjs, node hybrid-test.cjs, node worker-test.mjs, node scanner-test.cjs, python accuracy-browser-test.py, python simple-test.py, python desktop-test.py. These use simulated API responses. The legacy browser-test.py did not complete in the available test window. No physical iOS or live Gemini test performed.


## Version 5.0 — Daily diary

Tap the energy heading or remaining calorie number to view daily entries, grouped by meal. Edit individual ingredients or scale an entire recorded meal; calorie and nutrient totals update immediately. Estimated gram ranges scale with portions and can be edited per ingredient. Day ranges sum the available estimates and are not calibrated confidence intervals. Food and supplement nutrient coverage is recalculated from the selected date, using known nutrient data only. Generic nutrient profiles remain approximations; missing data is not zero.

Update the frontend and service worker; the 4.9 backend is unchanged.

New mobile Chromium tests: `python diary-browser-test.py` and `python nutrient-browser-test.py`. Physical iOS and live API testing remain outstanding.
