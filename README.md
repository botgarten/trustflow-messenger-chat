# TrustFlow Messenger Chat – Website

Marketing website for **TrustFlow Messenger Chat**: an AI customer service agent for WhatsApp and Telegram
(sister product of TrustFlow Email Chat). Trilingual: English, German, Indonesian (`?lang=en|de|id`).

Live: https://botgarten.github.io/trustflow-messenger-chat/

## Structure

| File | Purpose |
|------|---------|
| `tools/build.py` | Generator: shared navigation, footer, modals; writes all `*.html` and `i18n.js` |
| `tools/pages_*.py` | Page content – every text written side by side in EN / DE / ID |
| `tools/partials/legal-*.html` | Imprint, privacy policy, terms of use (German only) |
| `demo-data.js` | Scenarios and UI texts of the animated chat demo (7 industries × 3 languages) |
| `index.js` | Theme, language switch, chat demo player, mailto contact forms |
| `index.css` | Design system (shared with the Email Chat site) + messenger chat styles |

**The `*.html` files and `i18n.js` are generated – edit `tools/*.py`, then run:**

```bash
python3 tools/build.py
python3 -m http.server 8000   # preview at http://localhost:8000
```

## Deployment

Every push to `main` runs `.github/workflows/pages.yml`: it regenerates the pages and deploys them to GitHub Pages.
