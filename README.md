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
