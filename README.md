# NUTRIX 4.4 — Scanner update

## Deploy

Replace `index.html` and `sw.js` in the existing GitHub Pages repository. The Cloudflare Worker remains at version 4.3; its working Gemini model configuration and secrets do not need to be changed. Local storage keys are unchanged. Export a backup before updating.

## Changes

- Separate capture and result views, automatic exact/alias food matching, editable serving sizes, immediate calorie and macronutrient totals, portion-based energy ranges, and collapsible micronutrient details.
- Unmatched ingredients remain explicit; the user can search Open Food Facts from the result view. Incomplete results cannot be saved until ingredients are assigned or deliberately removed. Food source coverage is limited; full BLS and USDA import is not included.
- Raw egg values per 100 g edible portion: USDA FoodData Central SR Legacy, ID 171287 (https://fdc.nal.usda.gov/food-details/171287/nutrients). The other existing reference entries are retained.
- When both image and text are present, the user confirms that they refer to the same meal. This is not automatic contradiction detection.
- AI settings are available from Profile, with the original connection test retained. Invalid header characters are rejected before network requests.
- Local EAN-13, EAN-8 and UPC-A barcode decoding (UPC-A may be represented as EAN-13 with a leading zero); native BarcodeDetector remains an optional acceleration path. Live camera, still-photo fallback and manual entry. Local decoder uses scanlines and checksum validation; angled, blurred, curved, damaged or small barcodes may fail. UPC-E and QR are not supported by the fallback. No external barcode script required.

## Tests

Run `node test.cjs`, `node hybrid-test.cjs`, `node scanner-test.cjs`, `node worker-test.mjs`. Optional Chromium DOM integration test: `python browser-test.py` with Playwright, Pillow and Chromium at `/usr/bin/chromium`. The browser test uses in-memory HTML and simulated local storage and API responses because direct navigation is restricted in the test environment. Tested editable portion, save, unresolved ingredient blocking, online matching, settings, synthetic barcode photo and mocked product lookup. Real iOS camera, live service worker deployment, live Open Food Facts and Gemini requests remain untested in this release. Existing security limitations remain; this is not a security audit.

## Version 4.5

Deploy index.html and sw.js to the existing GitHub Pages root. Replace the Cloudflare Worker code with worker.txt and deploy; existing secrets and GEMINI_MODEL remain unchanged. Optional: create a USDA FoodData Central API key at https://fdc.nal.usda.gov/api-key-signup and store it as the Cloudflare secret USDA_API_KEY to enable the USDA button for unmatched ingredients. No key is required for the expanded local catalog. USDA search results require user confirmation. Generic local additions are approximate reference values, not a verified full BLS/USDA import. Missing micronutrients remain unknown. The Worker prompt requests recipe decomposition and explicit consumed weights; local normalization is limited to simple total-weight descriptions. Confirmed food matches are remembered locally. No automatic AI nutrient fallback, full semantic matching, or ground-truth accuracy benchmark is included. Tests: node test.cjs; node hybrid-test.cjs; node scanner-test.cjs; node worker-test.mjs; python desktop-test.py; python browser-test.py. All passed locally with mocked external services; physical iOS and live API tests outstanding. Existing security findings remain open.
