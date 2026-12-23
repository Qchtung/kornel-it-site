# Kornel IT – strona firmowa

Statyczna strona (HTML + CSS + trochę JS), bez frameworka i bez kroku build.
Hosting: Cloudflare Workers (static assets) albo Cloudflare Pages. Wszystkie pliki strony są w `public/`.

```
tools/build.py          generator: WSZYSTKIE teksty (NL/PL/EN) są tutaj
public/
  index.html            NL (domyślny)      ← generowane
  pl/index.html         PL                  ← generowane
  en/index.html         EN                  ← generowane
  */privacy/index.html  privacy NL/PL/EN    ← generowane
  fonts/                Bricolage Grotesque, Public Sans, IBM Plex Mono (OFL, hostowane lokalnie)
  404.html
  styles.css, main.js, favicon.svg, og-image.png
  robots.txt, sitemap.xml
wrangler.jsonc          konfiguracja Workers (assets.directory = ./public)
```

## Placeholdery do podmiany

Brak placeholderów. Uzupełnione: klucz Web3Forms, domena `kornel-it.nl`, e-mail `info@kornel-it.nl` (Cloudflare Email Routing), telefon `+31 6 87 74 09 36`, ceny z biznesplanu, reakcja 24 h, dostępność 07:30–19:00.
Link do strony na Facebooku (stała `FACEBOOK` w `tools/build.py`) jest w kontakcie, stopkach i danych strukturalnych.
Numer KvK (stała `KVK` w `tools/build.py`) jest w kontakcie, stopkach, treści privacy i danych strukturalnych. Numer btw jeszcze nie jest podany: dodaj go, gdy przyjdzie z Belastingdienst.

Szybkie sprawdzenie, co jeszcze zostało:

```sh
grep -rnoE '\[[A-Z0-9_-]+\]' public | sort | uniq -c
```

Wstawienie klucza we wszystkich plikach:

```sh
grep -rl '\[WEB3FORMS_KEY\]' public | xargs sed -i 's/\[WEB3FORMS_KEY\]/TWOJ-KLUCZ/g'
```

Klucz Web3Forms jest publiczny z założenia (widać go w HTML), więc może stać w repo. Hasła i dane logowania nie trafiają do repo.

## Zmiana tekstów

Teksty i ceny zmieniasz w `tools/build.py` (słownik `T`), potem:

```sh
python3 tools/build.py
```

Skrypt nadpisuje HTML w `public/` (strony główne, privacy, sitemap). Wynik commitujesz; Cloudflare nie robi żadnego buildu.

## Wygląd: paleta „Sygnał”

| Token | Kolor | Użycie |
|---|---|---|
| `--ink` | `#13233b` granat | tekst, logo, ramki |
| `--paper` | `#f5f0e6` papier | tło |
| `--signal` | `#e2571e` pomarańcz sygnałowy | akcent, przyciski |
| `--ok` | `#2f6b4f` zieleń | dobre wartości pomiaru |

Fonty: Bricolage Grotesque (nagłówki), Public Sans (tekst), IBM Plex Mono (liczby, etykiety).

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
