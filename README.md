# Kornel IT – strona firmowa

Statyczna strona (HTML + CSS + trochę JS), bez frameworka i bez kroku build.
Hosting: Cloudflare Workers (static assets) albo Cloudflare Pages. Wszystkie pliki strony są w `public/`.

```
public/
  index.html            NL (domyślny)
  en/index.html         EN
  privacy/index.html    privacyverklaring (NL)
  en/privacy/index.html privacy statement (EN)
  404.html
  styles.css, main.js, favicon.svg, og-image.png
  robots.txt, sitemap.xml
wrangler.jsonc          konfiguracja Workers (assets.directory = ./public)
```

## Placeholdery do podmiany

| Placeholder | Co wstawić | Gdzie |
|---|---|---|
| `[WEB3FORMS_KEY]` | access key z web3forms.com (zarejestrowany na info@kornel-it.nl) | `index.html`, `en/index.html` |

Uzupełnione: domena `kornel-it.nl`, e-mail `info@kornel-it.nl` (Cloudflare Email Routing), ceny z biznesplanu, reakcja 24 h, dostępność 07:30–19:00.
KvK celowo nie jest jeszcze pokazany. Po rejestracji dodaj go w stopkach (`index.html`, `en/index.html`, privacy) i w treści privacy.

Szybkie sprawdzenie, co jeszcze zostało:

```sh
grep -rnoE '\[[A-Z0-9_-]+\]' public | sort | uniq -c
```

Wstawienie klucza we wszystkich plikach:

```sh
grep -rl '\[WEB3FORMS_KEY\]' public | xargs sed -i 's/\[WEB3FORMS_KEY\]/TWOJ-KLUCZ/g'
```

Klucz Web3Forms jest publiczny z założenia (widać go w HTML), więc może stać w repo. Hasła i dane logowania nie trafiają do repo.

## Lokalny podgląd

```sh
npx wrangler dev        # albo: python3 -m http.server -d public 8080
```

## Wdrożenie

**Cloudflare Workers (obecna konfiguracja):** projekt połączony z GitHubem, deploy command `npx wrangler deploy`, build command pusty. Każdy push na `main` wdraża stronę.

**Cloudflare Pages (alternatywa):** Create → Pages → Connect to Git, build command pusty, output directory `public`.

Domena: w projekcie Cloudflare → Settings → Domains & Routes → Add custom domain.

## Checklist po podmianie placeholderów
- [ ] wysłać testowy formularz (NL i EN) i sprawdzić skrzynkę
- [ ] sprawdzić podgląd linku (og-image) np. w WhatsApp
- [ ] dodać domenę w Google Search Console i zgłosić `sitemap.xml`
- [ ] privacy: potwierdzić treść (AVG) z księgowym/doradcą
