# WEB-U website

Official website of WEB-U: *Your business. Our digital world.*

- `src/` source: `content.py` (all texts), `build.py` (page generator), `assets/` (CSS, JS, images)
- `docs/` built site served by GitHub Pages at https://www.web-u.com

## Edit and rebuild

```bash
python3 src/build.py docs                 # production build for www.web-u.com
python3 src/build.py preview --preview    # local preview with relative links
```

Change texts in `src/content.py`, then rebuild and commit `docs/`.

## Configuration (no rebuild needed)

Edit `docs/assets/js/config.js` (and `src/assets/js/config.js` to keep them in sync):

- `email`, `phone`, `whatsapp`, `bookingUrl`, `social`: shown only when filled in
- `formEndpoint`: URL that receives questionnaire and contact submissions as JSON
  (Formspree, Basin, a Make/Zapier webhook or your CRM). It sends the lead to the CRM and notifies the team.
- `pricing`: override the starting prices shown on the pricing page
- `budgets`: budget ranges offered in the questionnaire
- `ga4`: Google Analytics 4 measurement ID

## Internal quote builder

`/en/quote-builder/` (not indexed): paste a brief received from the questionnaire, add line items and
save a branded proposal as PDF with the browser's print dialog.

## Languages

English is the default (`/en/`). French and Spanish are planned: the build adds `/fr/` and `/es/`
pages and hreflang tags once their content is added to `LANGS` in `build.py`.
