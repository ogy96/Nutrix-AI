# NUTRIX

A mobile-first nutrition tracking application with AI-assisted meal recognition, adaptive energy expenditure estimation, supplement management, and nutritional analytics.

NUTRIX is an offline-first Progressive Web App (PWA) with an optional serverless AI backend. It supports iOS, Android, and desktop browsers without mandatory registration or native app installation.

**Live application:** [ogy96.github.io/Nutrix-AI](https://ogy96.github.io/Nutrix-AI/)

## Features

### Nutrition tracking

- Daily calorie and macronutrient tracking
- Adaptive calorie and macronutrient targets
- AI-assisted photo and natural-language meal recognition
- Editable ingredient identification and portion estimates
- Barcode lookup through Open Food Facts
- Custom foods, recipes, water and fiber tracking
- Combined nutrient coverage from food and supplements

### Supplement management

- Configurable daily routines, dosages and intake schedules
- In-app reminders and one-tap intake confirmation
- Automatic integration into daily nutrient totals
- Nutrient coverage relative to reference intake values

### Analytics and wellness

- Weight history, trend analysis and adaptive TDEE estimation
- Weight forecasting with model-based uncertainty intervals
- Body recomposition tracking
- Correlations between nutrition, sleep, hunger and training performance
- Budget-constrained meal optimization and nutritional product comparison
- Optional menstrual cycle, symptom and mood tracking

### Interface

- Responsive, mobile-first layout
- Light and dark themes
- Stageshow-inspired motion and dynamic nutrient visualization
- Progressive disclosure and reduced-motion support
- Offline access to core tracking functionality

## Architecture

Personal tracking data is stored on the client. A Cloudflare Worker provides a token-protected gateway to the Gemini API.

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Application | Progressive Web App |
| Hosting | GitHub Pages |
| Backend | Cloudflare Workers |
| AI inference | Google Gemini |
| Food data | Open Food Facts, local food records |
| Persistence | Browser local storage |
| Authentication | Private access token |
| Offline support | Service Worker |
| Testing | Node.js |

### Request flow

```text
Client (iOS / Android / Desktop)
    |-- Local storage: tracking records and preferences
    |-- Open Food Facts API
    +-- Cloudflare Worker
          |-- Token and origin validation
          +-- Gemini API
                |-- Ingredient identification
                +-- Portion estimation
                      |
                      v
               Hybrid Nutrition Engine
                      |
                      v
               User review and confirmation
```

## Hybrid Nutrition Engine

The hybrid engine separates AI-based food recognition from nutritional calculations. Gemini identifies ingredients and estimates portion sizes from meal images or descriptions. NUTRIX matches ingredients against available food records and calculates nutritional values from those records. Users review and correct quantities before saving meals.

This approach reduces reliance on AI-generated nutrient values. Unresolved ingredients require manual assignment or correction. Database coverage and portion estimation remain limitations.

## Getting Started

### Prerequisites

- GitHub account
- Cloudflare account
- Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)
- Modern web browser
- Node.js for local development and testing

### Frontend deployment

Upload the following files to the root of a GitHub repository:

```text
index.html
sw.js
manifest.json
icon-192.png
icon-512.png
```

Under **Settings > Pages**, configure:

| Setting | Value |
|---|---|
| Source | Deploy from a branch |
| Branch | main |
| Directory | / (root) |

The application will be available at `https://<username>.github.io/<repository>/` after deployment. Backend credentials and development tests are not required in the public frontend deployment.

### Backend deployment

1. Open the [Cloudflare Dashboard](https://dash.cloudflare.com/).
2. Navigate to Workers & Pages and create a Worker using the Hello World template.
3. Name the Worker `nutrix-ai` and deploy it.
4. Replace the generated code with the contents of `worker.mjs`.
5. Deploy the updated Worker.
6. Configure runtime variables under **Settings > Variables and Secrets**.

| Variable | Type | Required | Description |
|---|---|---|---|
| `GEMINI_API_KEY` | Secret | Yes | Google Gemini API credential |
| `NUTRIX_TOKEN` | Secret | Yes | Private endpoint authentication token |
| `APP_ORIGIN` | Text | Yes | Allowed frontend origin |
| `GEMINI_MODEL` | Text | No | Gemini model identifier |

Example non-secret configuration:

```env
APP_ORIGIN=https://yourusername.github.io
GEMINI_MODEL=gemini-3.1-flash-lite
```

`APP_ORIGIN` must exclude the repository path and trailing slash. The private token must contain at least 24 characters; a cryptographically random token of at least 32 characters is recommended. Model availability depends on the associated Google AI Studio project.

Store credentials exclusively as Cloudflare Secrets. Never commit credentials to the repository.

### Client configuration

Open **Smart Scan > AI Connection Settings** in NUTRIX. Enter the Worker URL (including `https://`) and the private `NUTRIX_TOKEN`, then save the connection. Submit a meal description or image to verify the integration.

The application remains usable for manual tracking without an active AI connection.

## Mobile Installation

- **iOS:** Open in Safari, select Share > Add to Home Screen.
- **Android:** Open in Chrome, select Install app or Add to Home screen from the browser menu.

AI inference and external food database queries require an internet connection. No continuously running personal computer is required.

## Security and Privacy

Personal tracking records are stored locally. Meal images and descriptions are transmitted to Gemini only when AI analysis is requested. Profile and menstrual cycle records are not included in these AI requests.

Security controls include server-side API credential management, token-based endpoint authentication, origin validation and HTTPS communication.

### Security limitations

- Local tracking data, backups and the private access token are not encrypted at rest by the application.
- Server-side daily request limits are not implemented.
- Origin validation does not replace authentication.
- Input validation, HTML rendering, backup imports and CSV exports require further security hardening.
- A restrictive Content Security Policy and comprehensive security testing remain outstanding.
- External AI processing is subject to Google's applicable privacy and data usage terms.

Use trusted devices, rotate compromised credentials and avoid publishing secrets. The application has not undergone a comprehensive security audit and should not be considered production-ready.

## Operating Costs

| Service | Deployment model |
|---|---|
| GitHub Pages | Free hosting |
| Cloudflare Workers | Free tier |
| Google Gemini | Usage-based, subject to available free quotas |
| Open Food Facts | Public food database |
| Persistence | Client-side storage |

Private deployments may operate without recurring infrastructure costs within provider free-tier limits. Pricing, quotas and model availability are determined by the providers. NUTRIX does not automatically switch to paid AI models.

## Testing

Run the available tests with Node.js from the project source directory:

```bash
node test.cjs
node hybrid-test.cjs
node worker-test.mjs
```

Worker tests use mocked API responses. The automated test suite does not establish live API reliability, comprehensive device compatibility or security assurance.

## Known Limitations

- AI ingredient and portion estimates are approximate.
- Food database coverage and micronutrient information are incomplete.
- Supplement reminders require an active application session.
- Cross-device synchronization and native health platform integrations are unavailable.
- Browser storage policies may affect data persistence.
- Comprehensive iOS and Android validation remains outstanding.

## Roadmap

### Nutrition engine

- [ ] Bundeslebensmittelschlüssel 4.0 integration
- [ ] USDA FoodData Central integration
- [ ] Improved multilingual ingredient matching and micronutrient coverage
- [ ] Personalized portion estimation
- [ ] Ground-truth validation and calibrated estimation uncertainty

### Infrastructure and security

- [ ] Safe DOM rendering and strict input validation
- [ ] Content Security Policy and CSV export hardening
- [ ] Server-side rate limiting
- [ ] Connection diagnostics
- [ ] Encrypted backups
- [ ] Optional cross-device synchronization
- [ ] Background notifications and native health integrations

### Engineering

- [ ] Automated browser regression and security tests
- [ ] Cross-platform device testing and accessibility audits
- [ ] Performance benchmarking
- [ ] Modularization and continuous integration

## Disclaimer

NUTRIX is intended for informational and personal tracking purposes. It is not a medical device. Nutritional estimates, energy expenditure calculations and menstrual cycle predictions are subject to uncertainty and should not replace professional medical advice. Cycle predictions must not be used as a reliable method of contraception.

## References

- [Google Gemini API](https://ai.google.dev/)
- [Cloudflare Workers](https://developers.cloudflare.com/workers/)
- [GitHub Pages](https://docs.github.com/en/pages)
- [Open Food Facts](https://world.openfoodfacts.org/)
- [Progressive Web Apps](https://web.dev/explore/progressive-web-apps)
- [Stageshow](https://benji.org/stageshow)
