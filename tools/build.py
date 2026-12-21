#!/usr/bin/env python3
"""Generuje strony public/{,pl/,en/}index.html i privacy z jednego szablonu.

Użycie:  python3 tools/build.py
Teksty są w słowniku T poniżej (nl / pl / en). Wynik (HTML) jest commitowany,
więc Cloudflare nie potrzebuje kroku build.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "public"
DOMAIN = "https://kornel-it.nl"
EMAIL = "info@kornel-it.nl"
W3F_KEY = "4beb99a4-10bb-4140-b94e-6f752f48d4cf"
LANGS = ["nl", "pl", "en"]
PATH = {"nl": "/", "pl": "/pl/", "en": "/en/"}
PRIV = {"nl": "/privacy/", "pl": "/pl/privacy/", "en": "/en/privacy/"}
OG_LOCALE = {"nl": "nl_NL", "pl": "pl_PL", "en": "en_GB"}

LOGO = ('<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" fill="#13233b"/>'
        '<path d="M14 14v36" stroke="#f5f0e6" stroke-width="7"/><g fill="none" stroke="#e2571e" stroke-width="6">'
        '<path d="M24 32a12 12 0 0 1 12-12"/><path d="M24 32a22 22 0 0 1 22-22"/></g>'
        '<path d="M24 32l18 18" stroke="#f5f0e6" stroke-width="7"/></svg>')

T = {
"nl": dict(
  title="Kornel IT – Wi-Fi dat gewoon werkt | Tilburg & Berkel-Enschot",
  desc="Wi-Fi en netwerken voor thuis en kleine bedrijven in Tilburg, Berkel-Enschot en omgeving. Wi-Fi Check, installatie, bedrijfsnetwerk en IT-beheer.",
  og_title="Kornel IT – Wi-Fi dat gewoon werkt",
  og_desc="Wi-Fi en netwerken voor thuis en kleine bedrijven in Tilburg en omgeving.",
  skip="Naar inhoud", menu="Menu", nav_label="Hoofdmenu",
  nav=[("diensten","Diensten"),("werkwijze","Werkwijze"),("over","Over mij"),("faq","Vragen"),("contact","Contact")],
  kicker=["Tilburg · Berkel-Enschot", "NL · PL · EN"],
  h1='Wi-Fi dat <em>gewoon werkt.</em>',
  lead="Traag internet op zolder, haperende videocalls of een netwerk dat niemand meer snapt? Ik meet eerst wat er echt aan de hand is en los het daarna op. Thuis en op kantoor.",
  cta1="Plan een Wi-Fi Check", cta2="Bekijk prijzen",
  meter_title="Wi-Fi Check", meter_tag="voorbeeldmeting",
  meter_cols=("Ruimte","Voor","Na"),
  rooms=["Woonkamer","Keuken","Werkkamer","Slaapkamer","Zolder","Tuin"],
  meter_foot="Signaal in dBm. Hoe dichter bij 0, hoe beter.",
  s1_no="01 / Diensten", s1_h="Vaste prijzen, geen verrassingen",
  s1_lead="Voor huishoudens, zzp'ers en kleine bedrijven tot zo'n 20 medewerkers.",
  services=[
    ("Wi-Fi Check (thuis)","Ik meet het signaal in elke ruimte, zoek storingen en zwakke plekken en los kleine problemen meteen op. Je krijgt een rapport van één pagina met advies.","€75","excl. btw (€90,75 incl.). Bestel je binnen 30 dagen een installatie, dan trek ik dit bedrag eraf."),
    ("IT-check voor bedrijven","Ik loop je kantoor, praktijk of winkel na: netwerk, gastenwifi, Microsoft 365 en tweestapsverificatie, back-up en updates. Je krijgt een rapport met de grootste risico's en een concreet plan.","€129","excl. btw (€156,09 incl.). Kies je binnen 30 dagen een installatie of abonnement, dan trek ik dit bedrag eraf."),
    ("Wi-Fi thuis","Eén of twee access points op de juiste plek, netjes gemonteerd, met een apart gastnetwerk.","vanaf €199","excl. btw (€240,79 incl.) + apparatuur"),
    ("Netwerk voor kantoor","Router/firewall, access points en gescheiden netwerken voor bedrijf, gasten en camera's. Met documentatie.","vanaf €499","excl. btw + apparatuur"),
    ("Start voor je bedrijf","Domein, zakelijke e-mail, laptops, printer en back-up goed ingericht.","vanaf €349","excl. btw"),
    ("Netwerk Basis","Abonnement: ik bewaak je netwerk dag en nacht met automatische meldingen, houd de firmware bij en maak back-ups van de configuratie. Hulp op afstand apart (€15 per 15 min).","€29 / maand","excl. btw, contract 12 maanden"),
    ("Netwerk Plus","Netwerk Basis plus tot 1 uur hulp op afstand per maand, een kwartaalrapport met advies en voorrang bij een bezoek op zaterdag.","€49 / maand","excl. btw, contract 12 maanden"),
    ("Kantoor Zorgeloos","Netwerk Plus plus beheer van je werkplekken: updates, schijven, back-up en accounts in Microsoft 365 of Google. Eén bezoek per jaar inbegrepen.","€79 / maand","excl. btw, incl. 3 werkplekken, +€15 per extra werkplek"),
  ],
  s1_note="Losse hulp buiten een pakket: €65 per uur excl. btw. Voorrijden tot 15 km is inbegrepen; Breda en Den Bosch met reistoeslag.",
  s2_no="02 / Werkwijze", s2_h="Eerst meten, dan pas adviseren",
  steps=[("Bericht sturen","Vertel via het formulier wat er speelt. Je hoort binnen 24 uur van me."),
         ("Meten & advies","Ik kom langs, meet het netwerk door en je krijgt een rapport met een vaste prijs."),
         ("Oplossen & nameten","Na je akkoord los ik het op. Daarna meet ik opnieuw, zodat je ziet dat het werkt.")],
  s3_no="03 / Over mij", s3_h="Hoi, ik ben Kornel",
  about=["Ik werk dagelijks met netwerken en datacenter-infrastructuur. Met Kornel IT breng ik die kennis naar huishoudens en kleine bedrijven in mijn eigen regio.",
         "Geen verkooppraatjes en geen dozen vol apparatuur die je niet nodig hebt. Ik meet, leg in gewone taal uit wat er aan de hand is en kies wat bij jouw situatie past."],
  spec=[("Vak","Netwerken & Wi-Fi"),("Talen","Nederlands, Pools, Engels"),("Werkgebied","Tilburg, Berkel-Enschot, Oisterwijk, Goirle, Waalwijk, Dongen"),("Bereikbaar","Elke dag 07:30–19:00"),("Reactie","Binnen 24 uur")],
  s4_no="04 / Vragen", s4_h="Veelgestelde vragen",
  faq=[("Mijn provider zegt dat de snelheid goed is. Waarom is mijn Wi-Fi dan traag?","De snelheid tot aan je router klopt vaak wel, maar daarna gaat het mis: muren, vloeren, storing van de buren of een router op de verkeerde plek. Met een Wi-Fi Check zie je precies waar het signaal wegvalt."),
       ("Moet ik nieuwe apparatuur kopen?","Niet altijd. Soms is een andere plek of instelling genoeg. Is er toch iets nieuws nodig, dan adviseer ik alleen wat je echt nodig hebt."),
       ("Wat kost het?","De Wi-Fi Check voor thuis kost €75 excl. btw (€90,75 incl.), de IT-check voor bedrijven €129 excl. btw (€156,09 incl.). Voor een installatie of bedrijfsnetwerk krijg je vooraf een vaste prijs."),
       ("Hoe werkt een abonnement?","Je netwerk heeft beheerbare apparatuur nodig, bijvoorbeeld UniFi. De start kost eenmalig €99 en is gratis als ik je netwerk heb aangelegd. Meldingen pak ik 's avonds en op zaterdag op. Het contract loopt 12 maanden en is daarna per maand opzegbaar."),
       ("Werk je ook voor bedrijven?","Ja, voor zzp'ers en kleine bedrijven tot ongeveer 20 medewerkers: kantoren, praktijken, winkels en horeca."),
       ("Wanneer kun je langskomen?","Ik ben elke dag bereikbaar van 07:30 tot 19:00. Laat in het formulier weten wanneer het jou uitkomt.")],
  s5_no="05 / Contact", s5_h="Vertel wat er speelt",
  s5_lead="Beschrijf kort je situatie. Je hoort binnen 24 uur van me.",
  c_email="E-mail", c_hours="Bereikbaar", c_hours_v="Elke dag 07:30–19:00", c_area="Werkgebied", c_area_v="Tilburg en omgeving",
  f_name="Naam", f_email="E-mail", f_type="Waar gaat het om?", f_msg="Bericht",
  f_types=["Wi-Fi Check","IT-check voor bedrijven","Wi-Fi thuis","Netwerk voor kantoor","Start voor je bedrijf","IT-abonnement","Iets anders"],
  f_ph="Bijv. op de bovenverdieping valt de Wi-Fi steeds weg…",
  f_consent='Ik ga akkoord met de verwerking van mijn gegevens volgens de <a href="{priv}">privacyverklaring</a>.',
  f_send="Verstuur bericht", f_subject="Nieuw bericht via kornel-it.nl (NL)",
  f_ok="Bedankt! Je bericht is verstuurd. Je hoort binnen 24 uur van me.",
  f_err="Versturen lukte niet. Probeer het later opnieuw of mail naar " + EMAIL + ".",
  f_sending="Bezig met versturen…",
  foot_priv="Privacyverklaring",
  lang_name="Nederlands",
),
"pl": dict(
  title="Kornel IT – Wi-Fi, które po prostu działa | Tilburg i okolice",
  desc="Wi-Fi i sieci dla domów i małych firm w Tilburgu, Berkel-Enschot i okolicy. Obsługa po polsku. Wi-Fi Check, instalacja, sieć dla firmy i opieka IT.",
  og_title="Kornel IT – Wi-Fi, które po prostu działa",
  og_desc="Wi-Fi i sieci dla domów i małych firm w Tilburgu i okolicy. Po polsku.",
  skip="Przejdź do treści", menu="Menu", nav_label="Menu główne",
  nav=[("uslugi","Usługi"),("jak","Jak pracuję"),("o-mnie","O mnie"),("faq","Pytania"),("kontakt","Kontakt")],
  kicker=["Tilburg · Berkel-Enschot", "NL · PL · EN"],
  h1='Wi-Fi, które <em>po prostu działa.</em>',
  lead="Wolny internet na piętrze, zrywające się rozmowy wideo albo sieć, której nikt już nie rozumie? Najpierw mierzę, co naprawdę się dzieje, a potem to naprawiam. W domu i w firmie, po polsku.",
  cta1="Umów Wi-Fi Check", cta2="Zobacz ceny",
  meter_title="Wi-Fi Check", meter_tag="przykładowy pomiar",
  meter_cols=("Pomieszczenie","Przed","Po"),
  rooms=["Salon","Kuchnia","Biuro","Sypialnia","Poddasze","Ogród"],
  meter_foot="Sygnał w dBm. Im bliżej 0, tym lepiej.",
  s1_no="01 / Usługi", s1_h="Stałe ceny, bez niespodzianek",
  s1_lead="Dla domów, samozatrudnionych i małych firm do ok. 20 osób.",
  services=[
    ("Wi-Fi Check (dom)","Mierzę sygnał w każdym pomieszczeniu, szukam zakłóceń i słabych miejsc, drobne problemy poprawiam od razu. Dostajesz raport na jedną stronę z zaleceniami.","€75","netto (€90,75 brutto). Jeśli w ciągu 30 dni zamówisz instalację, odliczam tę kwotę."),
    ("IT-check dla firm","Sprawdzam biuro, gabinet albo sklep: sieć, Wi-Fi dla gości, Microsoft 365 i logowanie dwuetapowe, backup i aktualizacje. Dostajesz raport z największymi ryzykami i konkretnym planem.","€129","netto (€156,09 brutto). Jeśli w ciągu 30 dni zamówisz instalację albo abonament, odliczam tę kwotę."),
    ("Wi-Fi w domu","Jeden lub dwa punkty dostępowe we właściwym miejscu, porządny montaż i osobna sieć dla gości.","od €199","netto (€240,79 brutto) + sprzęt"),
    ("Sieć dla firmy","Router/firewall, punkty dostępowe i oddzielne sieci: firma, goście, kamery. Z dokumentacją.","od €499","netto + sprzęt"),
    ("Start firmy","Domena, firmowe maile, laptopy, drukarka i kopia zapasowa ustawione jak należy.","od €349","netto"),
    ("Netwerk Basis","Abonament: pilnuję sieci całą dobę z automatycznymi alertami, aktualizuję firmware i robię kopie konfiguracji. Pomoc zdalna osobno (€15 za 15 min).","€29 / mies.","netto, umowa na 12 miesięcy"),
    ("Netwerk Plus","Netwerk Basis plus do 1 godziny pomocy zdalnej w miesiącu, raport kwartalny z poradami i pierwszeństwo przy wizycie w sobotę.","€49 / mies.","netto, umowa na 12 miesięcy"),
    ("Kantoor Zorgeloos","Netwerk Plus plus opieka nad stanowiskami: aktualizacje, dyski, kopie zapasowe i konta Microsoft 365 lub Google. Jedna wizyta w roku w cenie.","€79 / mies.","netto, z 3 stanowiskami, +€15 za każde kolejne"),
  ],
  s1_note="Pomoc spoza pakietu: €65 za godzinę netto. Dojazd do 15 km w cenie; Breda i Den Bosch z dopłatą za dojazd.",
  s2_no="02 / Jak pracuję", s2_h="Najpierw pomiar, potem porada",
  steps=[("Napisz","Opisz w formularzu, co się dzieje. Odpowiem w ciągu 24 godzin."),
         ("Pomiar i porada","Przyjeżdżam, mierzę sieć i dostajesz raport ze stałą ceną."),
         ("Naprawa i ponowny pomiar","Po Twojej akceptacji naprawiam. Potem mierzę jeszcze raz, żebyś widział, że działa.")],
  s3_no="03 / O mnie", s3_h="Cześć, jestem Kornel",
  about=["Na co dzień pracuję przy sieciach i infrastrukturze data center. W Kornel IT przenoszę to doświadczenie do domów i małych firm w mojej okolicy.",
         "Bez sprzedażowej gadki i bez pudeł sprzętu, którego nie potrzebujesz. Mierzę, tłumaczę po ludzku, co się dzieje, i dobieram rozwiązanie do Twojej sytuacji."],
  spec=[("Specjalność","Sieci i Wi-Fi"),("Języki","polski, niderlandzki, angielski"),("Obszar","Tilburg, Berkel-Enschot, Oisterwijk, Goirle, Waalwijk, Dongen"),("Dostępność","Codziennie 07:30–19:00"),("Odpowiedź","W ciągu 24 godzin")],
  s4_no="04 / Pytania", s4_h="Najczęstsze pytania",
  faq=[("Dostawca mówi, że prędkość jest dobra. Dlaczego Wi-Fi jest wolne?","Prędkość do routera często się zgadza, ale problem zaczyna się dalej: ściany, stropy, zakłócenia od sąsiadów albo router w złym miejscu. Wi-Fi Check pokazuje dokładnie, gdzie sygnał słabnie."),
       ("Czy muszę kupić nowy sprzęt?","Nie zawsze. Czasem wystarczy inne miejsce albo ustawienia. Jeśli coś nowego jest potrzebne, polecam tylko to, czego naprawdę potrzebujesz."),
       ("Ile to kosztuje?","Wi-Fi Check dla domu kosztuje €75 netto (€90,75 brutto), IT-check dla firm €129 netto (€156,09 brutto). Przy instalacji albo sieci dla firmy dostajesz z góry stałą cenę."),
       ("Jak działa abonament?","Sieć musi mieć sprzęt zarządzany, np. UniFi. Start kosztuje jednorazowo €99 i jest gratis, jeśli to ja instalowałem sieć. Alerty obsługuję wieczorami i w soboty. Umowa jest na 12 miesięcy, potem z miesięcznym wypowiedzeniem."),
       ("Czy pracujesz też dla firm?","Tak, dla samozatrudnionych i małych firm do ok. 20 osób: biura, gabinety, sklepy, gastronomia, firmy budowlane i transportowe."),
       ("Kiedy możesz przyjechać?","Jestem dostępny codziennie od 07:30 do 19:00. Napisz w formularzu, jaki termin Ci pasuje.")],
  s5_no="05 / Kontakt", s5_h="Napisz, co się dzieje",
  s5_lead="Opisz krótko sytuację. Odpowiem w ciągu 24 godzin.",
  c_email="E-mail", c_hours="Dostępność", c_hours_v="Codziennie 07:30–19:00", c_area="Obszar", c_area_v="Tilburg i okolice",
  f_name="Imię", f_email="E-mail", f_type="Czego dotyczy?", f_msg="Wiadomość",
  f_types=["Wi-Fi Check","IT-check dla firm","Wi-Fi w domu","Sieć dla firmy","Start firmy","Abonament IT","Coś innego"],
  f_ph="Np. na piętrze Wi-Fi ciągle się rozłącza…",
  f_consent='Zgadzam się na przetwarzanie moich danych zgodnie z <a href="{priv}">polityką prywatności</a>.',
  f_send="Wyślij wiadomość", f_subject="Nowa wiadomość z kornel-it.nl (PL)",
  f_ok="Dziękuję! Wiadomość wysłana. Odpowiem w ciągu 24 godzin.",
  f_err="Nie udało się wysłać. Spróbuj później albo napisz na " + EMAIL + ".",
  f_sending="Wysyłanie…",
  foot_priv="Polityka prywatności",
  lang_name="Polski",
),
"en": dict(
  title="Kornel IT – Wi-Fi that just works | Tilburg & Berkel-Enschot",
  desc="Wi-Fi and networks for homes and small businesses in Tilburg, Berkel-Enschot and the surrounding area. Wi-Fi Check, installation, office networks and IT support.",
  og_title="Kornel IT – Wi-Fi that just works",
  og_desc="Wi-Fi and networks for homes and small businesses in and around Tilburg.",
  skip="Skip to content", menu="Menu", nav_label="Main menu",
  nav=[("services","Services"),("how","How it works"),("about","About"),("faq","Questions"),("contact","Contact")],
  kicker=["Tilburg · Berkel-Enschot", "NL · PL · EN"],
  h1='Wi-Fi that <em>just works.</em>',
  lead="Slow internet upstairs, choppy video calls or a network nobody understands anymore? I measure what is really going on first, then fix it. At home and at the office.",
  cta1="Book a Wi-Fi Check", cta2="See prices",
  meter_title="Wi-Fi Check", meter_tag="sample measurement",
  meter_cols=("Room","Before","After"),
  rooms=["Living room","Kitchen","Home office","Bedroom","Attic","Garden"],
  meter_foot="Signal in dBm. The closer to 0, the better.",
  s1_no="01 / Services", s1_h="Fixed prices, no surprises",
  s1_lead="For households, freelancers and small businesses with up to around 20 people.",
  services=[
    ("Wi-Fi Check (home)","I measure the signal in every room, find interference and weak spots and fix small issues on the spot. You get a one-page report with advice.","€75","excl. VAT (€90.75 incl.). Order an installation within 30 days and I deduct this amount."),
    ("IT check for businesses","I review your office, practice or shop: network, guest Wi-Fi, Microsoft 365 and two-factor sign-in, backups and updates. You get a report with the biggest risks and a concrete plan.","€129","excl. VAT (€156.09 incl.). Order an installation or subscription within 30 days and I deduct this amount."),
    ("Home Wi-Fi","One or two access points in the right spots, neatly mounted, with a separate guest network.","from €199","excl. VAT (€240.79 incl.) + equipment"),
    ("Office network","Router/firewall, access points and separate networks for staff, guests and cameras. Fully documented.","from €499","excl. VAT + equipment"),
    ("Business start-up","Domain, business email, laptops, printer and backup set up properly.","from €349","excl. VAT"),
    ("Netwerk Basis","Subscription: I monitor your network around the clock with automatic alerts, keep the firmware up to date and back up the configuration. Remote help billed separately (€15 per 15 min).","€29 / month","excl. VAT, 12-month contract"),
    ("Netwerk Plus","Netwerk Basis plus up to 1 hour of remote help per month, a quarterly report with advice and priority for a Saturday visit.","€49 / month","excl. VAT, 12-month contract"),
    ("Kantoor Zorgeloos","Netwerk Plus plus care for your workstations: updates, disks, backup and Microsoft 365 or Google accounts. One on-site visit per year included.","€79 / month","excl. VAT, incl. 3 workstations, +€15 per extra workstation"),
  ],
  s1_note="Ad-hoc help outside a package: €65 per hour excl. VAT. Travel within 15 km included; Breda and Den Bosch with a travel surcharge.",
  s2_no="02 / How it works", s2_h="Measure first, advise second",
  steps=[("Send a message","Tell me what's going on using the form. You'll hear from me within 24 hours."),
         ("Measure & advise","I visit, measure your network and you get a report with a fixed price."),
         ("Fix & re-measure","Once you agree, I fix it. Then I measure again, so you can see it works.")],
  s3_no="03 / About", s3_h="Hi, I'm Kornel",
  about=["I work with networks and data center infrastructure every day. With Kornel IT I bring that experience to homes and small businesses in my own area.",
         "No sales talk and no boxes of equipment you don't need. I measure, explain the problem in plain language and choose what fits your situation."],
  spec=[("Speciality","Networks & Wi-Fi"),("Languages","Dutch, Polish, English"),("Area","Tilburg, Berkel-Enschot, Oisterwijk, Goirle, Waalwijk, Dongen"),("Available","Daily 07:30–19:00"),("Reply","Within 24 hours")],
  s4_no="04 / Questions", s4_h="Frequently asked questions",
  faq=[("My provider says my speed is fine. Why is my Wi-Fi slow?","The speed up to your router is often fine, but things go wrong after that: walls, floors, interference from neighbours or a router in the wrong place. A Wi-Fi Check shows exactly where the signal drops."),
       ("Do I need to buy new equipment?","Not always. Sometimes a different location or setting is enough. If something new is needed, I only recommend what you actually need."),
       ("What does it cost?","The home Wi-Fi Check costs €75 excl. VAT (€90.75 incl.), the IT check for businesses €129 excl. VAT (€156.09 incl.). For an installation or office network you get a fixed price up front."),
       ("How does a subscription work?","Your network needs manageable equipment, for example UniFi. Onboarding is a one-off €99 and free if I installed your network. I handle alerts in the evenings and on Saturdays. The contract runs 12 months, then it can be cancelled monthly."),
       ("Do you work for businesses?","Yes, for freelancers and small businesses with up to about 20 people: offices, practices, shops and hospitality."),
       ("When can you come by?","I'm available every day from 07:30 to 19:00. Let me know in the form what time suits you.")],
  s5_no="05 / Contact", s5_h="Tell me what's going on",
  s5_lead="Briefly describe your situation. You'll hear from me within 24 hours.",
  c_email="Email", c_hours="Available", c_hours_v="Daily 07:30–19:00", c_area="Area", c_area_v="Tilburg and surroundings",
  f_name="Name", f_email="Email", f_type="What is it about?", f_msg="Message",
  f_types=["Wi-Fi Check","IT check for businesses","Home Wi-Fi","Office network","Business start-up","IT subscription","Something else"],
  f_ph="E.g. the Wi-Fi keeps dropping upstairs…",
  f_consent='I agree to my data being processed as described in the <a href="{priv}">privacy statement</a>.',
  f_send="Send message", f_subject="New message via kornel-it.nl (EN)",
  f_ok="Thank you! Your message has been sent. You'll hear from me within 24 hours.",
  f_err="Sending failed. Please try again later or email " + EMAIL + ".",
  f_sending="Sending…",
  foot_priv="Privacy statement",
  lang_name="English",
),
}

# przykładowy pomiar: (przed, po) w dBm
METER = [(-45, -41), (-58, -46), (-71, -49), (-76, -52), (-84, -55), (-88, -63)]


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def langs_switch(cur, paths):
    out = []
    for l in LANGS:
        if l == cur:
            out.append(f'<span aria-current="true" lang="{l}">{l.upper()}</span>')
        else:
            out.append(f'<a href="{paths[l]}" hreflang="{l}" lang="{l}" title="{T[l]["lang_name"]}">{l.upper()}</a>')
    return '<div class="langs" role="group" aria-label="Language">' + "".join(out) + "</div>"


def head(l, title, desc, path, paths, extra=""):
    alts = "".join(f'<link rel="alternate" hreflang="{x}" href="{DOMAIN}{paths[x]}">\n' for x in LANGS)
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
{alts}<link rel="alternate" hreflang="x-default" href="{DOMAIN}{paths['nl']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/bricolage-grotesque-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<meta name="theme-color" content="#13233b">
<link rel="stylesheet" href="/styles.css?v=2">
{extra}</head>
<body>
"""


def header(l, t, home, nav_html, paths):
    return f"""<a class="skip" href="#main">{t['skip']}</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{home}" aria-label="Kornel IT – home">{LOGO}<span>Kornel<b>IT</b></span></a>
    <nav class="nav" aria-label="{t['nav_label']}">
      {nav_html}
      {langs_switch(l, paths)}
    </nav>
  </div>
</header>
"""


def page(l):
    t = T[l]
    ids = [k for k, _ in t["nav"]]
    nav = ('<button class="menu-btn" aria-expanded="false" aria-controls="menu">' + t["menu"] + '</button>\n      <ul id="menu">'
           + "".join(f'<li><a href="#{k}">{v}</a></li>' for k, v in t["nav"]) + "</ul>")
    og = f"""<meta property="og:type" content="website">
<meta property="og:locale" content="{OG_LOCALE[l]}">
<meta property="og:site_name" content="Kornel IT">
<meta property="og:title" content="{esc(t['og_title'])}">
<meta property="og:description" content="{esc(t['og_desc'])}">
<meta property="og:url" content="{DOMAIN}{PATH[l]}">
<meta property="og:image" content="{DOMAIN}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
"""
    if l == "nl":
        og += ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"LocalBusiness","name":"Kornel IT",'
               f'"url":"{DOMAIN}/","email":"{EMAIL}","image":"{DOMAIN}/og-image.png","openingHours":"Mo-Su 07:30-19:00",'
               '"knowsLanguage":["nl","pl","en"],"areaServed":["Tilburg","Berkel-Enschot","Oisterwijk","Goirle","Waalwijk","Dongen"],'
               '"address":{"@type":"PostalAddress","addressLocality":"Berkel-Enschot","addressCountry":"NL"}}</script>\n')
    rows = []
    for room, (b, af) in zip(t["rooms"], METER):
        pct = lambda v: max(4, min(100, round((v + 95) / 60 * 100)))
        rows.append(f'<tr><td>{room}</td><td class="v bad">{b}</td><td class="v good">{af}</td>'
                    f'<td aria-hidden="true"><span class="bar"><i class="w" style="width:{pct(b)}%"></i></span>'
                    f'<span class="bar" style="margin-top:3px"><i style="width:{pct(af)}%"></i></span></td></tr>')
    c = t["meter_cols"]
    meter = f"""<figure class="meter" aria-label="{t['meter_title']} – {t['meter_tag']}" style="margin:0">
      <header><span class="mono">{t['meter_title'].upper()}</span><span class="mono">{t['meter_tag']}</span></header>
      <table>
        <thead><tr><th scope="col">{c[0]}</th><th scope="col" style="text-align:right">{c[1]}</th><th scope="col" style="text-align:right">{c[2]}</th><th aria-hidden="true"></th></tr></thead>
        <tbody>{''.join(rows)}</tbody>
      </table>
      <footer class="mono">{t['meter_foot']}</footer>
    </figure>"""
    services = "".join(
        f'<li><span class="no">{i+1:02d}</span><div><h3>{n}</h3><p>{d}</p></div><div class="price">{p}<small>{s}</small></div></li>'
        for i, (n, d, p, s) in enumerate(t["services"]))
    steps = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["steps"])
    spec = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in t["spec"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a_}</p></details>" for q, a_ in t["faq"])
    opts = "".join(f"<option>{o}</option>" for o in t["f_types"])
    about = "".join(f"<p>{p}</p>" for p in t["about"])
    s = ids
    return head(l, t["title"], t["desc"], PATH[l], PATH, og) + header(l, t, PATH[l], nav, PATH) + f"""
<main id="main">
<section class="hero">
  <div class="wrap">
    <div>
      <p class="kicker mono">{''.join(f'<span>{k}</span>' for k in t['kicker'])}</p>
      <h1>{t['h1']}</h1>
      <p class="lead">{t['lead']}</p>
      <div class="cta">
        <a class="btn btn-primary" href="#{s[4]}">{t['cta1']} <span aria-hidden="true">→</span></a>
        <a class="btn btn-ghost" href="#{s[0]}">{t['cta2']}</a>
      </div>
    </div>
    {meter}
  </div>
</section>

<section id="{s[0]}">
  <div class="wrap">
    <div class="sec-head"><span class="sec-no">{t['s1_no']}</span><div><h2>{t['s1_h']}</h2><p class="lead">{t['s1_lead']}</p></div></div>
    <ul class="services">{services}</ul>
    <p class="note">{t['s1_note']}</p>
  </div>
</section>

<section id="{s[1]}">
  <div class="wrap">
    <div class="sec-head"><span class="sec-no">{t['s2_no']}</span><h2>{t['s2_h']}</h2></div>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section id="{s[2]}">
  <div class="wrap">
    <div class="sec-head"><span class="sec-no">{t['s3_no']}</span><h2>{t['s3_h']}</h2></div>
    <div class="about">
      <div class="lead" style="color:var(--ink)">{about}</div>
      <dl class="spec">{spec}</dl>
    </div>
  </div>
</section>

<section id="{s[3]}">
  <div class="wrap">
    <div class="sec-head"><span class="sec-no">{t['s4_no']}</span><h2>{t['s4_h']}</h2></div>
    {faq}
  </div>
</section>

<section id="{s[4]}">
  <div class="wrap">
    <div class="sec-head"><span class="sec-no">{t['s5_no']}</span><h2>{t['s5_h']}</h2></div>
    <div class="contact">
      <div>
        <p class="lead">{t['s5_lead']}</p>
        <ul class="contact-list">
          <li><span class="mono">{t['c_email']}</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><span class="mono">{t['c_hours']}</span><span>{t['c_hours_v']}</span></li>
          <li><span class="mono">{t['c_area']}</span><span>{t['c_area_v']}</span></li>
        </ul>
      </div>
      <form id="contact-form" action="https://api.web3forms.com/submit" method="POST"
        data-ok="{esc(t['f_ok'])}" data-err="{esc(t['f_err'])}" data-sending="{esc(t['f_sending'])}">
        <input type="hidden" name="access_key" value="{W3F_KEY}">
        <input type="hidden" name="subject" value="{esc(t['f_subject'])}">
        <input type="hidden" name="from_name" value="Kornel IT website">
        <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div><label for="name">{t['f_name']}</label><input id="name" name="name" autocomplete="name" required></div>
        <div><label for="email">{t['f_email']}</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div><label for="type">{t['f_type']}</label><select id="type" name="type">{opts}</select></div>
        <div><label for="message">{t['f_msg']}</label><textarea id="message" name="message" required placeholder="{esc(t['f_ph'])}"></textarea></div>
        <label class="consent"><input type="checkbox" name="privacy" required> <span>{t['f_consent'].format(priv=PRIV[l])}</span></label>
        <div><button class="btn btn-primary" type="submit">{t['f_send']}</button></div>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>
</main>
{footer(l, t)}<script src="/main.js" defer></script>
</body>
</html>
"""


def footer(l, t):
    return f"""<footer class="site-footer">
  <div class="wrap">
    <p class="mono">© <span id="year">2026</span> Kornel IT · {t['c_hours_v']}</p>
    <p><a href="{PRIV[l]}">{t['foot_priv']}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</footer>
"""


PRIVACY = {
"nl": ("Privacyverklaring", "Hoe Kornel IT omgaat met je persoonsgegevens.", """
<p class="mono">Laatst bijgewerkt: 3 december 2026</p>
<p>Kornel IT, gevestigd in Berkel-Enschot, is verantwoordelijk voor de verwerking van persoonsgegevens zoals beschreven in deze verklaring. Contact: <a href="mailto:{e}">{e}</a>.</p>
<h2>Welke gegevens</h2>
<p>Als je het contactformulier invult of mailt, verwerk ik je naam, e-mailadres en de inhoud van je bericht. Voor een opdracht kunnen daar adresgegevens en factuurgegevens bij komen.</p>
<h2>Waarom</h2>
<ul><li>Om je vraag te beantwoorden en een afspraak of offerte te maken (op jouw verzoek).</li><li>Om een opdracht uit te voeren en te factureren (uitvoering van de overeenkomst).</li><li>Om te voldoen aan wettelijke verplichtingen, zoals de fiscale bewaarplicht.</li></ul>
<h2>Hoe lang</h2>
<p>Berichten zonder vervolg bewaar ik maximaal 12 maanden. Factuur- en administratiegegevens bewaar ik 7 jaar, zoals de wet vereist.</p>
<h2>Met wie deel ik gegevens</h2>
<p>Ik verkoop je gegevens nooit. Ik gebruik wel deze dienstverleners:</p>
<ul><li><strong>Web3Forms</strong>: verstuurt het contactformulier naar mijn mailbox.</li><li><strong>Cloudflare</strong>: host deze website en stuurt e-mail door naar mijn mailbox.</li></ul>
<h2>Cookies en statistieken</h2>
<p>Deze website gebruikt geen cookies en geen analytics. Lettertypen worden vanaf deze website zelf geladen.</p>
<h2>Jouw rechten</h2>
<p>Je mag je gegevens inzien, laten corrigeren of laten verwijderen, en bezwaar maken tegen de verwerking. Stuur daarvoor een mail naar <a href="mailto:{e}">{e}</a>. Je kunt ook een klacht indienen bij de <a href="https://autoriteitpersoonsgegevens.nl">Autoriteit Persoonsgegevens</a>.</p>
<p><a href="/">← Terug naar de homepage</a></p>"""),
"pl": ("Polityka prywatności", "Jak Kornel IT przetwarza Twoje dane osobowe.", """
<p class="mono">Ostatnia aktualizacja: 3 grudnia 2026</p>
<p>Kornel IT z siedzibą w Berkel-Enschot (Holandia) odpowiada za przetwarzanie danych osobowych opisane w tej polityce. Kontakt: <a href="mailto:{e}">{e}</a>.</p>
<h2>Jakie dane</h2>
<p>Gdy wypełniasz formularz kontaktowy albo piszesz maila, przetwarzam Twoje imię, adres e-mail i treść wiadomości. Przy zleceniu dochodzą do tego dane adresowe i dane do faktury.</p>
<h2>W jakim celu</h2>
<ul><li>Żeby odpowiedzieć na pytanie i umówić wizytę albo przygotować wycenę (na Twoją prośbę).</li><li>Żeby wykonać zlecenie i wystawić fakturę (wykonanie umowy).</li><li>Żeby spełnić obowiązki prawne, np. przechowywanie dokumentów podatkowych.</li></ul>
<h2>Jak długo</h2>
<p>Wiadomości bez dalszego zlecenia przechowuję maksymalnie 12 miesięcy. Faktury i dokumenty księgowe przechowuję 7 lat, zgodnie z holenderskim prawem.</p>
<h2>Komu przekazuję dane</h2>
<p>Nigdy nie sprzedaję Twoich danych. Korzystam z tych usługodawców:</p>
<ul><li><strong>Web3Forms</strong>: przesyła formularz kontaktowy do mojej skrzynki.</li><li><strong>Cloudflare</strong>: hostuje stronę i przekazuje e-maile do mojej skrzynki.</li></ul>
<h2>Cookies i statystyki</h2>
<p>Ta strona nie używa cookies ani narzędzi analitycznych. Czcionki są ładowane z tej strony.</p>
<h2>Twoje prawa</h2>
<p>Masz prawo wglądu do swoich danych, ich poprawienia lub usunięcia oraz sprzeciwu wobec przetwarzania. Napisz na <a href="mailto:{e}">{e}</a>. Możesz też złożyć skargę do holenderskiego urzędu ochrony danych (<a href="https://autoriteitpersoonsgegevens.nl">Autoriteit Persoonsgegevens</a>).</p>
<p><a href="/pl/">← Wróć na stronę główną</a></p>"""),
"en": ("Privacy statement", "How Kornel IT handles your personal data.", """
<p class="mono">Last updated: 3 December 2026</p>
<p>Kornel IT, based in Berkel-Enschot, the Netherlands, is responsible for processing personal data as described in this statement. Contact: <a href="mailto:{e}">{e}</a>.</p>
<h2>What data</h2>
<p>When you use the contact form or send an email, I process your name, email address and the content of your message. For an assignment this may include address and billing details.</p>
<h2>Why</h2>
<ul><li>To answer your question and arrange an appointment or quote (at your request).</li><li>To carry out and invoice an assignment (performance of a contract).</li><li>To meet legal obligations, such as tax record keeping.</li></ul>
<h2>How long</h2>
<p>Messages without follow-up are kept for at most 12 months. Invoices and administrative records are kept for 7 years, as required by Dutch law.</p>
<h2>Who I share data with</h2>
<p>I never sell your data. I do use these service providers:</p>
<ul><li><strong>Web3Forms</strong>: delivers the contact form to my mailbox.</li><li><strong>Cloudflare</strong>: hosts this website and forwards email to my mailbox.</li></ul>
<h2>Cookies and analytics</h2>
<p>This website uses no cookies and no analytics. Fonts are served from this website itself.</p>
<h2>Your rights</h2>
<p>You may access, correct or delete your data and object to its processing. Email <a href="mailto:{e}">{e}</a>. You can also file a complaint with the Dutch Data Protection Authority (<a href="https://autoriteitpersoonsgegevens.nl/en">Autoriteit Persoonsgegevens</a>).</p>
<p><a href="/en/">← Back to the homepage</a></p>"""),
}


def privacy(l):
    t = T[l]
    h, d, body = PRIVACY[l]
    return head(l, f"{h} – Kornel IT", d, PRIV[l], PRIV) + header(l, t, PATH[l], "", PRIV) + f"""
<main id="main"><section style="border:0"><div class="wrap legal">
<h1>{h}</h1>
{body.format(e=EMAIL)}
</div></section></main>
{footer(l, t)}<script src="/main.js" defer></script>
</body>
</html>
"""


def write(rel, html):
    p = ROOT / rel.lstrip("/") / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html)
    print("wrote", p.relative_to(ROOT.parent))


if __name__ == "__main__":
    for l in LANGS:
        write(PATH[l], page(l))
        write(PRIV[l], privacy(l))
    urls = []
    for group in (PATH, PRIV):
        for l in LANGS:
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{x}" href="{DOMAIN}{group[x]}"/>' for x in LANGS)
            urls.append(f"  <url><loc>{DOMAIN}{group[l]}</loc>{alts}</url>")
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    print("wrote public/sitemap.xml")
