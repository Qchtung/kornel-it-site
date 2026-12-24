# Kornel IT – strona firmowa

Statyczna strona (HTML + CSS + trochę JS), bez frameworka i bez kroku build.
Hosting: Cloudflare Workers (static assets) albo Cloudflare Pages. Wszystkie pliki strony są w `public/`.

```
tools/build.py          generator: WSZYSTKIE teksty (NL/PL/EN) są tutaj
tools/logo-inline.svg   logo do nagłówka (kolory ze zmiennych CSS)
public/
  index.html            NL (domyślny)      ← generowane
  pl/index.html         PL                  ← generowane
  en/index.html         EN                  ← generowane
  */privacy/index.html  privacy NL/PL/EN    ← generowane
  fonts/                Bricolage Grotesque, Public Sans (OFL, hostowane lokalnie)
  404.html
  styles.css, main.js, og-image.png
  favicon.ico, favicon.svg, apple-touch-icon.png
  robots.txt, sitemap.xml
wrangler.jsonc          konfiguracja Workers (assets.directory = ./public)
```

## Placeholdery do podmiany

Brak placeholderów. Uzupełnione: klucz Web3Forms, domena `kornel-it.nl`, e-mail `info@kornel-it.nl` (Cloudflare Email Routing), telefon `+31 6 87 74 09 36`, ceny z biznesplanu, reakcja 24 h, wizyty w soboty i niedziele 07:30–19:00.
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

## Wygląd: petrol i bursztyn

Kolory, fonty i rozmiary pisma są zmiennymi w `:root` w `public/styles.css` (osobny zestaw dla trybu ciemnego). Komponenty używają tylko zmiennych, bez kodów HEX.

| Zmienna | Użycie |
|---|---|
| `--c-bg`, `--c-bg-alt`, `--c-surface` | tło strony, tło pomocnicze, karty |
| `--c-text`, `--c-text-muted`, `--c-border` | tekst, tekst drugorzędny, ramki i twardy cień |
| `--c-primary` | petrol: kolor marki, wyróżnienia, linki, focus |
| `--c-accent` | bursztyn: tylko `.btn-primary` |

Fonty: Bricolage Grotesque 700 (nagłówki, ceny), Public Sans 400 i 600 (cała reszta).

Logo w nagłówku: `tools/logo-inline.svg`, wklejane inline przez `tools/build.py`. Po zmianie stylów podnieś `styles.css?v=` w `tools/build.py` i `public/404.html`.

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
