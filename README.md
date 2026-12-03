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
| `[DOMEIN]` | domena bez `https://`, np. `kornel-it.nl` | wszystkie HTML, `robots.txt`, `sitemap.xml` |
| `[EMAIL]` | firmowy adres e-mail | HTML (mailto, JSON-LD, komunikat błędu formularza), privacy |
| `[WEB3FORMS_KEY]` | access key z web3forms.com (wysyłany na `[EMAIL]`) | `index.html`, `en/index.html` |
| `[KVK-NUMMER]` | numer KvK | stopki, privacy |
| `[PRIJS]` | ceny z biznesplanu | karty usług i FAQ (NL + EN) |
| `[REACTIETIJD]` | np. `1 werkdag` / `1 working day` | sekcja „Werkwijze”/„How it works” |
| `[BESCHIKBAARHEID]` | np. `doordeweekse avonden en zaterdag` | FAQ |
| `[DATUM]` | data aktualizacji privacy | privacy (NL + EN) |
| `[BEWAARTERMIJN]` | np. `12 maanden` / `12 months` | privacy (NL + EN) |
| `[MAILPROVIDER]` | dostawca poczty | privacy (NL + EN) |

Szybkie sprawdzenie, co jeszcze zostało:

```sh
grep -rnoE '\[[A-Z0-9_-]+\]' public | sort | uniq -c
```

Zamiana np. domeny we wszystkich plikach:

```sh
grep -rl '\[DOMEIN\]' public | xargs sed -i 's/\[DOMEIN\]/kornel-it.nl/g'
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
