# NUTRIX 4.3 – Connection diagnostics

Replace index.html and sw.js on GitHub Pages. Replace the Worker code in Cloudflare with worker.mjs (or worker.txt, identical), then Deploy. Keep the existing secrets. Open the app via HTTPS, verify v4.3, open Smart Scan > KI-Verbindung einrichten > Verbindung testen.

The test validates frontend settings, GET /health (public, no secrets), authenticated POST /auth (including browser CORS preflight), and authenticated POST /diagnostics (one real Gemini text inference using a fixed sample). It sends no meal photo or personal data. A successful test does not guarantee image processing works. The test consumes one inference from quota. If a browser blocks a response, DNS/TLS/CORS/redirect/network failures cannot be distinguished conclusively by JavaScript alone. Check Cloudflare Observability logs and the browser network inspector if needed. No live authenticated or iOS tests performed here. The underlying reported TypeError is not conclusively reproduced.

Tests: node test.cjs; node hybrid-test.cjs; node worker-test.mjs. The last uses mocked Gemini responses.
