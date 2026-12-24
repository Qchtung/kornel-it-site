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
PHONE = "+31 6 87 74 09 36"
PHONE_TEL = PHONE.replace(" ", "")
KVK = "42260234"
FACEBOOK = "https://www.facebook.com/profile.php?id=61597581255246"
CF_BEACON = ('<!-- Cloudflare Web Analytics --><script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
             'data-cf-beacon=\'{"token": "52cd53fa31404fc1b63d5b7cc40a44e7"}\'></script><!-- End Cloudflare Web Analytics -->')
W3F_KEY = "4beb99a4-10bb-4140-b94e-6f752f48d4cf"
LANGS = ["nl", "pl", "en"]
PATH = {"nl": "/", "pl": "/pl/", "en": "/en/"}
PRIV = {"nl": "/privacy/", "pl": "/pl/privacy/", "en": "/en/privacy/"}
OG_LOCALE = {"nl": "nl_NL", "pl": "pl_PL", "en": "en_GB"}

LOGO = (Path(__file__).resolve().parent / "logo-inline.svg").read_text().strip()

T = {
"nl": dict(
  title="Kornel IT – Wi-Fi dat gewoon werkt | Tilburg en omgeving",
  desc="Wi-Fi en netwerken voor thuis en kleine bedrijven in Tilburg en omgeving. Internet aanleggen, camera's, smart home en IT-beheer.",
  og_title="Kornel IT – Wi-Fi dat gewoon werkt",
  og_desc="Wi-Fi, internet, camera's en smart home voor thuis en kleine bedrijven in Tilburg en omgeving.",
  skip="Naar inhoud", menu="Menu", nav_label="Hoofdmenu",
  nav=[("diensten","Diensten"),("werkwijze","Werkwijze"),("over","Over mij"),("faq","Vragen"),("contact","Contact")],
  kicker=["Tilburg en omgeving", "NL · PL · EN"],
  h1='Wi-Fi dat <em>gewoon werkt.</em>',
  lead="Traag internet op zolder, haperende videocalls of een netwerk dat niemand meer snapt? Ik meet eerst wat er echt aan de hand is en los het daarna op. Ook voor internet aanleggen, camera's en smart home, thuis en op kantoor.",
  cta1="Plan een Wi-Fi Check", cta2="Bekijk prijzen",
  meter_title="Wi-Fi Check", meter_tag="voorbeeldmeting",
  meter_cols=("Ruimte","Voor","Na"),
  rooms=["Woonkamer","Keuken","Werkkamer","Slaapkamer","Zolder","Tuin"],
  meter_foot="Signaal in dBm. Hoe dichter bij 0, hoe beter.",
  for_who="Voor wie", incl="Wat je krijgt",
  s1_no="01 / Diensten", s1_h="Vaste prijzen, geen verrassingen",
  s1_lead="Voor huishoudens, zzp'ers en kleine bedrijven tot zo'n 20 medewerkers.",
  service_groups=[('Internetstoring', 'Voor thuis en voor kleine bedrijven.', [('Internet- en wifistoring oplossen', 'Je internet of wifi valt weg, is traag of doet het helemaal niet.', 'Ik kom langs, zoek de oorzaak en los meteen op wat kan.', ['Maximaal anderhalf uur op locatie, voorrijden tot 15 km inbegrepen', 'Controle van modem, router, kabels en wifi', 'Meting voor en na', 'Meer tijd of iets nieuws nodig? Je hoort eerst de prijs', 'Ligt het aan je provider of een kapot apparaat, dan krijg je een duidelijke uitleg voor de vervolgstap'], '€99', 'excl. btw (€119,79 incl.)')]), ('Voor thuis', 'Voor iedereen bij wie de Wi-Fi niet overal goed werkt.', [('Wi-Fi Check', 'Je hebt traag of haperend Wi-Fi en wilt weten waarom.', 'Ik kom langs (ongeveer een uur) en meet ruimte voor ruimte hoe goed je Wi-Fi is. Kleine problemen los ik meteen op.', ['Meting in elke ruimte: signaal, snelheid en reactietijd', 'Controle van router, kanalen en beveiliging', 'Kleine aanpassingen ter plekke, voor en na gemeten', 'Helder rapport met advies en, als het nodig is, een vaste prijs'], '€75', 'excl. btw (€90,75 incl.). Bestel je binnen 30 dagen een installatie, dan trek ik dit bedrag eraf.'), ('Wi-Fi thuis', 'Je wilt overal in huis goed Wi-Fi, ook op zolder en in de tuin.', 'Ik plaats één of twee access points op de juiste plek en richt alles netjes in.', ['Advies over apparatuur, je betaalt alleen wat nodig is', 'Montage, bij voorkeur met een netwerkkabel', 'Eén netwerknaam in het hele huis en een apart gastnetwerk', 'Nameting, zodat je ziet dat het werkt'], 'vanaf €199', 'excl. btw (€240,79 incl.) + apparatuur')]), ("Internet, camera's en smart home", "Voor thuis en voor kleine bedrijven. Ik kom kijken of je stuurt foto's, en daarna krijg je één vaste prijs.", [('Internet aanleggen', 'Je verhuist, verbouwt of wilt vast internet in elke kamer.', 'Je provider levert de aansluiting. Ik zorg dat het internet daarna overal komt waar je het nodig hebt.', ['Netwerkkabels naar werkkamer, tv, kantoor of kassa', 'Modem en router aangesloten en veilig ingesteld', 'Wi-Fi ingesteld en in elke ruimte getest', 'Kabels getest en gelabeld'], 'vanaf €149', 'excl. btw (€180,29 incl.) voor één netwerkkabel en je router ingesteld. Extra kabel €69 (€83,49 incl.). Materiaal apart.'), ("Camera's", 'Je wilt zien wie er voor de deur staat of je zaak in de gaten houden als je er niet bent.', "Ik monteer camera's of een videodeurbel, stel ze goed af en zet ze op een eigen, afgeschermd netwerk.", ['Advies over de juiste plek en het juiste type camera', 'Montage, bij voorkeur met één netwerkkabel voor beeld en stroom', 'Beelden op je eigen recorder en veilig bekijken op je telefoon', 'Instellingen die rekening houden met de privacyregels'], 'vanaf €149', 'excl. btw (€180,29 incl.) voor de eerste camera, elke volgende €79 (€95,59 incl.). Apparatuur apart.'), ('Smart home', 'Je wilt verlichting en verwarming slim regelen, zonder tien losse apps.', 'Ik koppel je slimme apparaten aan elkaar, zodat ze samenwerken en iedereen in huis ze kan bedienen.', ['Slimme verlichting, stekkers, thermostaat en sensoren', 'Bediening in één app', 'Automatisch: bijvoorbeeld licht aan bij zonsondergang', 'Een apart netwerk voor slimme apparaten'], 'vanaf €149', 'excl. btw (€180,29 incl.) + apparatuur. Vast elektrawerk en de meterkast laat ik aan een elektricien over.')]), ('Voor bedrijven: eenmalig', "Voor zzp'ers en kleine bedrijven tot ongeveer 20 medewerkers.", [('IT-check voor bedrijven', 'Je weet niet precies hoe veilig en goed geregeld je IT is.', 'Ik loop je kantoor, praktijk of winkel na (ongeveer anderhalf uur) en vertel in gewone taal wat goed is en wat beter moet.', ['Netwerk, router en gastenwifi', 'E-mail en Microsoft 365 of Google: tweestapsverificatie, accounts, domein', 'Computers: updates, versleuteling, virusscanner', 'Back-up en wachtwoorden', "Rapport met de drie grootste risico's en een plan"], '€99', 'excl. btw (€119,79 incl.). Kies je binnen 30 dagen een installatie of abonnement, dan trek ik dit bedrag eraf.'), ('Start voor je bedrijf', 'Je begint een bedrijf of wilt van Gmail en losse laptops af.', 'Ik richt de basis van je bedrijfs-IT in, zodat alles vanaf dag één goed en veilig werkt.', ['Domein en zakelijke e-mail (Microsoft 365 of Google)', 'Tweestapsverificatie en goede beveiliging van je mail', 'Laptops ingericht', 'Back-up van mail en bestanden'], 'vanaf €349', 'excl. btw'), ('Netwerk voor kantoor', 'Je hebt een kantoor, praktijk of winkel en het netwerk moet gewoon blijven werken.', 'Ik ontwerp en installeer een netwerk dat veilig is en dat ik op afstand kan beheren.', ['Router/firewall en access points (bijvoorbeeld UniFi)', "Aparte netwerken voor bedrijf, gasten en camera's", 'Netjes aangelegd en gelabeld', 'Documentatie van je netwerk'], 'vanaf €499', 'excl. btw + apparatuur')]), ('Voor bedrijven: abonnement', 'Ik houd je IT in de gaten, zodat jij er niet over na hoeft te denken. Contract van 12 maanden, daarna per maand opzegbaar. Start eenmalig €99, gratis als ik je netwerk heb aangelegd.', [('Netwerk Basis', 'Kleine bedrijven die vooral willen dat het netwerk blijft werken.', 'Ik bewaak je netwerk en houd het up-to-date. Hulp heb je zelden nodig, en als het toch nodig is betaal je per kwartier.', ['Bewaking dag en nacht met automatische meldingen', 'Firmware-updates van router en access points', 'Back-up van de netwerkinstellingen', 'Hulp op afstand: €15 per 15 minuten'], '€29 / maand', 'excl. btw. Bij een nieuwe kantoorinstallatie de eerste 3 maanden gratis.'), ('Netwerk Plus', 'Bedrijven die regelmatig een vraag hebben en vaste hulp willen.', 'Alles van Netwerk Basis, plus vaste hulp en advies.', ['Alles uit Netwerk Basis', 'Tot 1 uur hulp op afstand per maand', 'Elk kwartaal een kort rapport met advies', 'Voorrang bij een bezoek op zaterdag'], '€49 / maand', 'excl. btw'), ('Kantoor Zorgeloos', 'Kantoren met een paar werkplekken die IT volledig willen uitbesteden.', 'Alles van Netwerk Plus, plus beheer van je computers en accounts.', ['Alles uit Netwerk Plus', 'Updates, virusscanner en back-up van de werkplekken', 'Accounts in Microsoft 365 of Google: nieuwe medewerker, vertrek, wachtwoord kwijt', 'Eén bezoek per jaar inbegrepen'], '€79 / maand', 'excl. btw, incl. 3 werkplekken, +€15 per extra werkplek')])],
  s1_note="Losse hulp buiten een pakket: €65 per uur excl. btw. Voorrijden tot 15 km is inbegrepen; Breda en Den Bosch met reistoeslag.",
  s2_no="02 / Werkwijze", s2_h="Eerst meten, dan pas adviseren",
  steps=[("Bericht sturen","Vertel via het formulier wat er speelt. Je hoort binnen 24 uur van me."),
         ("Meten & advies","Ik kom langs, meet het netwerk door en je krijgt een rapport met een vaste prijs."),
         ("Oplossen & nameten","Na je akkoord los ik het op. Daarna meet ik opnieuw, zodat je ziet dat het werkt.")],
  s3_no="03 / Over mij", s3_h="Hoi, ik ben Kornel",
  about=["Ik werk dagelijks met netwerken en datacenter-infrastructuur. Met Kornel IT breng ik die kennis naar huishoudens en kleine bedrijven in mijn eigen regio.",
         "Geen verkooppraatjes en geen dozen vol apparatuur die je niet nodig hebt. Ik meet, leg in gewone taal uit wat er aan de hand is en kies wat bij jouw situatie past."],
  spec=[("Vak","Netwerken, Wi-Fi, camera's en smart home"),("Talen","Nederlands, Pools, Engels"),("Werkgebied","Tilburg, Oisterwijk, Goirle, Waalwijk, Dongen"),("Afspraken","Za en zo 07:30–19:00"),("Reactie","Binnen 24 uur")],
  s4_no="04 / Vragen", s4_h="Veelgestelde vragen",
  faq=[("Mijn provider zegt dat de snelheid goed is. Waarom is mijn Wi-Fi dan traag?","De snelheid tot aan je router klopt vaak wel, maar daarna gaat het mis: muren, vloeren, storing van de buren of een router op de verkeerde plek. Met een Wi-Fi Check zie je precies waar het signaal wegvalt."),
       ("Moet ik nieuwe apparatuur kopen?","Niet altijd. Soms is een andere plek of instelling genoeg. Is er toch iets nieuws nodig, dan adviseer ik alleen wat je echt nodig hebt."),
       ("Wat kost het?","Een internet- of wifistoring oplossen kost €99 excl. btw (€119,79 incl.), tot anderhalf uur op locatie. De Wi-Fi Check voor thuis kost €75 excl. btw (€90,75 incl.), de IT-check voor bedrijven €99 excl. btw (€119,79 incl.). Voor een installatie of bedrijfsnetwerk krijg je vooraf een vaste prijs."),
       ("Waar mag ik een camera ophangen?","Richt een camera op je eigen huis of terrein, en liefst niet op de straat of de tuin van de buren. Laat bezoekers weten dat er een camera hangt en bewaar beelden niet langer dan nodig. Voor bedrijven met personeel gelden extra regels. Ik houd hier rekening mee bij de plek en de instellingen, maar jij blijft verantwoordelijk voor het gebruik."),
       ("Hoe werkt een abonnement?","Je netwerk heeft beheerbare apparatuur nodig, bijvoorbeeld UniFi. De start kost eenmalig €99 en is gratis als ik je netwerk heb aangelegd. Meldingen pak ik 's avonds en op zaterdag op. Het contract loopt 12 maanden en is daarna per maand opzegbaar."),
       ("Werk je ook voor bedrijven?","Ja, voor zzp'ers en kleine bedrijven tot ongeveer 20 medewerkers: kantoren, praktijken, winkels en horeca."),
       ("Wanneer kun je langskomen?","Ik kom langs op zaterdag en zondag, tussen 07:30 en 19:00. Laat in het formulier weten welke dag en tijd jou uitkomen. Op berichten reageer ik binnen 24 uur, ook doordeweeks.")],
  s5_no="05 / Contact", s5_h="Vertel wat er speelt",
  s5_lead="Beschrijf kort je situatie. Je hoort binnen 24 uur van me.",
  c_email="E-mail", c_phone="Telefoon", c_hours="Afspraken", c_hours_v="Za en zo 07:30–19:00", c_area="Werkgebied", c_area_v="Tilburg en omgeving",
  f_name="Naam", f_email="E-mail", f_type="Waar gaat het om?", f_msg="Bericht",
  f_types=["Internetstoring","Wi-Fi Check","IT-check voor bedrijven","Wi-Fi thuis","Internet aanleggen","Camera's","Smart home","Netwerk voor kantoor","Start voor je bedrijf","IT-abonnement","Iets anders"],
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
  desc="Wi-Fi i sieci dla domów i małych firm w Tilburgu i okolicy. Instalacja internetu, kamery, smart home i opieka IT. Po polsku.",
  og_title="Kornel IT – Wi-Fi, które po prostu działa",
  og_desc="Wi-Fi, internet, kamery i smart home dla domów i małych firm w Tilburgu i okolicy. Po polsku.",
  skip="Przejdź do treści", menu="Menu", nav_label="Menu główne",
  nav=[("uslugi","Usługi"),("jak","Jak pracuję"),("o-mnie","O mnie"),("faq","Pytania"),("kontakt","Kontakt")],
  kicker=["Tilburg i okolice", "NL · PL · EN"],
  h1='Wi-Fi, które <em>po prostu działa.</em>',
  lead="Wolny internet na piętrze, zrywające się rozmowy wideo albo sieć, której nikt już nie rozumie? Najpierw mierzę, co naprawdę się dzieje, a potem to naprawiam. Zakładam też internet, kamery i smart home, w domu i w firmie, po polsku.",
  cta1="Umów Wi-Fi Check", cta2="Zobacz ceny",
  meter_title="Wi-Fi Check", meter_tag="przykładowy pomiar",
  meter_cols=("Pomieszczenie","Przed","Po"),
  rooms=["Salon","Kuchnia","Biuro","Sypialnia","Poddasze","Ogród"],
  meter_foot="Sygnał w dBm. Im bliżej 0, tym lepiej.",
  for_who="Dla kogo", incl="Co dostajesz",
  s1_no="01 / Usługi", s1_h="Stałe ceny, bez niespodzianek",
  s1_lead="Dla domów, samozatrudnionych i małych firm do ok. 20 osób.",
  service_groups=[('Awaria internetu', 'Dla domów i małych firm.', [('Naprawa internetu i Wi-Fi', 'Internet albo Wi-Fi zrywa, działa wolno lub nie działa wcale.', 'Przyjeżdżam, znajduję przyczynę i co się da, naprawiam od razu.', ['Do półtorej godziny na miejscu, z dojazdem do 15 km', 'Sprawdzenie modemu, routera, kabli i Wi-Fi', 'Pomiar przed i po', 'Potrzeba więcej czasu albo czegoś nowego? Najpierw podaję cenę', 'Jeśli winny jest dostawca albo zepsuty sprzęt, dostajesz jasny opis, co zrobić dalej'], '€99', 'netto (€119,79 brutto)')]), ('Dla domu', 'Dla każdego, u kogo Wi-Fi nie działa dobrze w całym domu.', [('Wi-Fi Check', 'Masz wolne albo zrywające się Wi-Fi i chcesz wiedzieć dlaczego.', 'Przyjeżdżam (ok. godzinę) i mierzę Wi-Fi w każdym pomieszczeniu. Drobne problemy poprawiam od razu.', ['Pomiar w każdym pomieszczeniu: sygnał, prędkość i czas reakcji', 'Sprawdzenie routera, kanałów i zabezpieczeń', 'Drobne poprawki na miejscu, z pomiarem przed i po', 'Czytelny raport z zaleceniami i, jeśli trzeba, stałą ceną'], '€75', 'netto (€90,75 brutto). Jeśli w ciągu 30 dni zamówisz instalację, odliczam tę kwotę.'), ('Wi-Fi w domu', 'Chcesz mieć dobre Wi-Fi w całym domu, także na poddaszu i w ogrodzie.', 'Montuję jeden lub dwa punkty dostępowe we właściwym miejscu i porządnie wszystko konfiguruję.', ['Dobór sprzętu: płacisz tylko za to, co potrzebne', 'Montaż, najlepiej z kablem sieciowym', 'Jedna nazwa sieci w całym domu i osobna sieć dla gości', 'Pomiar po instalacji, żebyś widział efekt'], 'od €199', 'netto (€240,79 brutto) + sprzęt')]), ('Internet, kamery i smart home', 'Dla domów i małych firm. Oglądam miejsce albo wysyłasz zdjęcia, a potem dostajesz jedną stałą cenę.', [('Instalacja internetu', 'Przeprowadzasz się, remontujesz albo chcesz mieć internet po kablu w każdym pokoju.', 'Łącze dostarcza Twój dostawca. Ja dbam o to, żeby internet dotarł wszędzie tam, gdzie go potrzebujesz.', ['Kable sieciowe do pokoju, telewizora, biura albo kasy', 'Modem i router podłączone i bezpiecznie ustawione', 'Wi-Fi ustawione i sprawdzone w każdym pomieszczeniu', 'Kable sprawdzone i opisane'], 'od €149', 'netto (€180,29 brutto) za jeden kabel sieciowy i ustawienie routera. Kolejny kabel €69 (€83,49 brutto). Materiały osobno.'), ('Kamery', 'Chcesz widzieć, kto stoi pod drzwiami, albo mieć oko na firmę, gdy Cię nie ma.', 'Montuję kamery lub wideodzwonek, dobrze je ustawiam i podłączam do osobnej, odizolowanej sieci.', ['Dobór miejsca i typu kamery', 'Montaż, najlepiej na jednym kablu sieciowym do obrazu i zasilania', 'Nagrania na Twoim rejestratorze i bezpieczny podgląd w telefonie', 'Ustawienia uwzględniające przepisy o prywatności'], 'od €149', 'netto (€180,29 brutto) za pierwszą kamerę, każda kolejna €79 (€95,59 brutto). Sprzęt osobno.'), ('Smart home', 'Chcesz wygodnie sterować światłem i ogrzewaniem, bez dziesięciu osobnych aplikacji.', 'Łączę inteligentne urządzenia tak, żeby działały razem i żeby każdy domownik umiał z nich korzystać.', ['Inteligentne oświetlenie, gniazdka, termostat i czujniki', 'Sterowanie w jednej aplikacji', 'Automatyka, np. światło włączane o zachodzie słońca', 'Osobna sieć dla urządzeń smart'], 'od €149', 'netto (€180,29 brutto) + sprzęt. Stałą instalację elektryczną i rozdzielnicę zostawiam elektrykowi.')]), ('Dla firm: jednorazowo', 'Dla samozatrudnionych i małych firm do ok. 20 osób.', [('IT-check dla firm', 'Nie wiesz dokładnie, czy IT w firmie jest bezpieczne i dobrze ustawione.', 'Sprawdzam biuro, gabinet albo sklep (ok. półtorej godziny) i mówię prostym językiem, co jest dobrze, a co trzeba poprawić.', ['Sieć, router i Wi-Fi dla gości', 'Poczta i Microsoft 365 lub Google: logowanie dwuetapowe, konta, domena', 'Komputery: aktualizacje, szyfrowanie, antywirus', 'Backup i hasła', 'Raport z trzema największymi ryzykami i planem'], '€99', 'netto (€119,79 brutto). Jeśli w ciągu 30 dni zamówisz instalację albo abonament, odliczam tę kwotę.'), ('Start firmy', 'Zakładasz firmę albo chcesz skończyć z Gmailem i przypadkowymi laptopami.', 'Ustawiam podstawy IT w firmie, żeby od pierwszego dnia wszystko działało dobrze i bezpiecznie.', ['Domena i firmowa poczta (Microsoft 365 lub Google)', 'Logowanie dwuetapowe i dobre zabezpieczenie poczty', 'Konfiguracja laptopów', 'Backup poczty i plików'], 'od €349', 'netto'), ('Sieć dla firmy', 'Masz biuro, gabinet albo sklep i sieć musi po prostu działać.', 'Projektuję i montuję bezpieczną sieć, którą mogę zarządzać zdalnie.', ['Router/firewall i punkty dostępowe (np. UniFi)', 'Osobne sieci dla firmy, gości i kamer', 'Porządny montaż i opisane kable', 'Dokumentacja sieci'], 'od €499', 'netto + sprzęt')]), ('Dla firm: abonament', 'Pilnuję Twojego IT, żebyś nie musiał o nim myśleć. Umowa na 12 miesięcy, potem wypowiedzenie z miesiąca na miesiąc. Start jednorazowo €99, gratis, jeśli to ja zbudowałem Twoją sieć.', [('Netwerk Basis', 'Małe firmy, którym zależy głównie na tym, żeby sieć działała.', 'Monitoruję sieć i dbam o aktualizacje. Pomocy potrzebujesz rzadko, a gdy jest potrzebna, płacisz za kwadrans.', ['Monitoring dzień i noc z automatycznymi alertami', 'Aktualizacje firmware routera i punktów dostępowych', 'Kopia ustawień sieci', 'Pomoc zdalna: €15 za 15 minut'], '€29 / mies.', 'netto. Przy nowej instalacji w firmie pierwsze 3 miesiące gratis.'), ('Netwerk Plus', 'Firmy, które regularnie mają pytania i chcą stałej pomocy.', 'Wszystko z Netwerk Basis plus stała pomoc i doradztwo.', ['Wszystko z Netwerk Basis', 'Do 1 godziny pomocy zdalnej miesięcznie', 'Co kwartał krótki raport z zaleceniami', 'Pierwszeństwo przy wizycie w sobotę'], '€49 / mies.', 'netto'), ('Kantoor Zorgeloos', 'Biura z kilkoma stanowiskami, które chcą oddać IT w całości.', 'Wszystko z Netwerk Plus plus opieka nad komputerami i kontami.', ['Wszystko z Netwerk Plus', 'Aktualizacje, antywirus i backup stanowisk', 'Konta w Microsoft 365 lub Google: nowy pracownik, odejście, zapomniane hasło', 'Jedna wizyta w roku w cenie'], '€79 / mies.', 'netto, w cenie 3 stanowiska, +€15 za każde kolejne')])],
  s1_note="Pomoc spoza pakietu: €65 za godzinę netto. Dojazd do 15 km w cenie; Breda i Den Bosch z dopłatą za dojazd.",
  s2_no="02 / Jak pracuję", s2_h="Najpierw pomiar, potem porada",
  steps=[("Napisz","Opisz w formularzu, co się dzieje. Odpowiem w ciągu 24 godzin."),
         ("Pomiar i porada","Przyjeżdżam, mierzę sieć i dostajesz raport ze stałą ceną."),
         ("Naprawa i ponowny pomiar","Po Twojej akceptacji naprawiam. Potem mierzę jeszcze raz, żebyś widział, że działa.")],
  s3_no="03 / O mnie", s3_h="Cześć, jestem Kornel",
  about=["Na co dzień pracuję przy sieciach i infrastrukturze data center. W Kornel IT przenoszę to doświadczenie do domów i małych firm w mojej okolicy.",
         "Bez sprzedażowej gadki i bez pudeł sprzętu, którego nie potrzebujesz. Mierzę, tłumaczę po ludzku, co się dzieje, i dobieram rozwiązanie do Twojej sytuacji."],
  spec=[("Specjalność","Sieci, Wi-Fi, kamery i smart home"),("Języki","polski, niderlandzki, angielski"),("Obszar","Tilburg, Oisterwijk, Goirle, Waalwijk, Dongen"),("Wizyty","Sob. i niedz. 07:30–19:00"),("Odpowiedź","W ciągu 24 godzin")],
  s4_no="04 / Pytania", s4_h="Najczęstsze pytania",
  faq=[("Dostawca mówi, że prędkość jest dobra. Dlaczego Wi-Fi jest wolne?","Prędkość do routera często się zgadza, ale problem zaczyna się dalej: ściany, stropy, zakłócenia od sąsiadów albo router w złym miejscu. Wi-Fi Check pokazuje dokładnie, gdzie sygnał słabnie."),
       ("Czy muszę kupić nowy sprzęt?","Nie zawsze. Czasem wystarczy inne miejsce albo ustawienia. Jeśli coś nowego jest potrzebne, polecam tylko to, czego naprawdę potrzebujesz."),
       ("Ile to kosztuje?","Naprawa internetu lub Wi-Fi kosztuje €99 netto (€119,79 brutto), do półtorej godziny na miejscu. Wi-Fi Check dla domu kosztuje €75 netto (€90,75 brutto), IT-check dla firm €99 netto (€119,79 brutto). Przy instalacji albo sieci dla firmy dostajesz z góry stałą cenę."),
       ("Gdzie mogę powiesić kamerę?","Kamera powinna obejmować Twój dom albo teren, a nie ulicę czy ogród sąsiadów. Poinformuj odwiedzających, że jest kamera, i nie przechowuj nagrań dłużej, niż to potrzebne. Firmy z pracownikami mają dodatkowe obowiązki. Uwzględniam to przy wyborze miejsca i ustawień, ale za korzystanie z kamer odpowiadasz Ty."),
       ("Jak działa abonament?","Sieć musi mieć sprzęt zarządzany, np. UniFi. Start kosztuje jednorazowo €99 i jest gratis, jeśli to ja instalowałem sieć. Alerty obsługuję wieczorami i w soboty. Umowa jest na 12 miesięcy, potem z miesięcznym wypowiedzeniem."),
       ("Czy pracujesz też dla firm?","Tak, dla samozatrudnionych i małych firm do ok. 20 osób: biura, gabinety, sklepy, gastronomia, firmy budowlane i transportowe."),
       ("Kiedy możesz przyjechać?","Przyjeżdżam w soboty i niedziele, między 07:30 a 19:00. Napisz w formularzu, jaki dzień i godzina Ci pasują. Na wiadomości odpowiadam w ciągu 24 godzin, także w tygodniu.")],
  s5_no="05 / Kontakt", s5_h="Napisz, co się dzieje",
  s5_lead="Opisz krótko sytuację. Odpowiem w ciągu 24 godzin.",
  c_email="E-mail", c_phone="Telefon", c_hours="Wizyty", c_hours_v="Sob. i niedz. 07:30–19:00", c_area="Obszar", c_area_v="Tilburg i okolice",
  f_name="Imię", f_email="E-mail", f_type="Czego dotyczy?", f_msg="Wiadomość",
  f_types=["Awaria internetu","Wi-Fi Check","IT-check dla firm","Wi-Fi w domu","Instalacja internetu","Kamery","Smart home","Sieć dla firmy","Start firmy","Abonament IT","Coś innego"],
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
  title="Kornel IT – Wi-Fi that just works | Tilburg and surroundings",
  desc="Wi-Fi and networks for homes and small businesses in Tilburg and the surrounding area. Internet installation, cameras, smart home and IT support.",
  og_title="Kornel IT – Wi-Fi that just works",
  og_desc="Wi-Fi, internet, cameras and smart home for homes and small businesses in and around Tilburg.",
  skip="Skip to content", menu="Menu", nav_label="Main menu",
  nav=[("services","Services"),("how","How it works"),("about","About"),("faq","Questions"),("contact","Contact")],
  kicker=["Tilburg and surroundings", "NL · PL · EN"],
  h1='Wi-Fi that <em>just works.</em>',
  lead="Slow internet upstairs, choppy video calls or a network nobody understands anymore? I measure what is really going on first, then fix it. I also install internet, cameras and smart home, at home and at the office.",
  cta1="Book a Wi-Fi Check", cta2="See prices",
  meter_title="Wi-Fi Check", meter_tag="sample measurement",
  meter_cols=("Room","Before","After"),
  rooms=["Living room","Kitchen","Home office","Bedroom","Attic","Garden"],
  meter_foot="Signal in dBm. The closer to 0, the better.",
  for_who="Who it's for", incl="What you get",
  s1_no="01 / Services", s1_h="Fixed prices, no surprises",
  s1_lead="For households, freelancers and small businesses with up to around 20 people.",
  service_groups=[('Internet problems', 'For homes and small businesses.', [('Internet and Wi-Fi repair', 'Your internet or Wi-Fi drops out, is slow or does not work at all.', 'I visit, find the cause and fix what I can right away.', ['Up to an hour and a half on site, travel up to 15 km included', 'Check of modem, router, cables and Wi-Fi', 'Measured before and after', 'More time or something new needed? You hear the price first', 'If the cause is your provider or a broken device, you get a clear explanation of the next step'], '€99', 'excl. VAT (€119.79 incl.)')]), ('For homes', "For anyone whose Wi-Fi doesn't work well everywhere.", [('Wi-Fi Check', 'Your Wi-Fi is slow or drops out and you want to know why.', 'I visit (about an hour) and measure your Wi-Fi room by room. Small problems I fix on the spot.', ['Measurement in every room: signal, speed and response time', 'Check of router, channels and security', 'Small fixes on site, measured before and after', 'Clear report with advice and, if needed, a fixed price'], '€75', 'excl. VAT (€90.75 incl.). Order an installation within 30 days and I deduct this amount.'), ('Home Wi-Fi', 'You want good Wi-Fi everywhere, including the attic and garden.', 'I place one or two access points in the right spots and set everything up properly.', ['Equipment advice: you only pay for what you need', 'Installation, preferably with a network cable', 'One network name throughout the house and a separate guest network', 'Measurement afterwards, so you see it works'], 'from €199', 'excl. VAT (€240.79 incl.) + equipment')]), ('Internet, cameras and smart home', 'For homes and small businesses. I come and have a look or you send photos, and then you get one fixed price.', [('Internet installation', "You're moving, renovating or want wired internet in every room.", 'Your provider supplies the connection. I make sure the internet then reaches every place you need it.', ['Network cables to your home office, TV, office or till', 'Modem and router connected and securely set up', 'Wi-Fi set up and tested in every room', 'Cables tested and labelled'], 'from €149', 'excl. VAT (€180.29 incl.) for one network cable and router setup. Extra cable €69 (€83.49 incl.). Materials extra.'), ('Cameras', "You want to see who's at the door or keep an eye on your business when you're away.", 'I install cameras or a video doorbell, aim them properly and put them on their own isolated network.', ['Advice on the right spot and type of camera', 'Installation, preferably with one network cable for video and power', 'Footage on your own recorder, viewed securely on your phone', 'Settings that take the privacy rules into account'], 'from €149', 'excl. VAT (€180.29 incl.) for the first camera, each extra one €79 (€95.59 incl.). Equipment extra.'), ('Smart home', 'You want smart control of lighting and heating, without ten separate apps.', 'I connect your smart devices so they work together and everyone at home can use them.', ['Smart lighting, plugs, thermostat and sensors', 'Control in one app', 'Automation, such as lights on at sunset', 'A separate network for smart devices'], 'from €149', 'excl. VAT (€180.29 incl.) + equipment. Fixed electrical wiring and the fuse box I leave to an electrician.')]), ('For businesses: one-off', 'For freelancers and small businesses with up to around 20 people.', [('IT check for businesses', "You're not sure how secure and well organised your IT is.", "I review your office, practice or shop (about an hour and a half) and explain in plain language what's fine and what needs work.", ['Network, router and guest Wi-Fi', 'Email and Microsoft 365 or Google: two-factor sign-in, accounts, domain', 'Computers: updates, encryption, antivirus', 'Backups and passwords', 'Report with the three biggest risks and a plan'], '€99', 'excl. VAT (€119.79 incl.). Order an installation or subscription within 30 days and I deduct this amount.'), ('Business start-up', "You're starting a business or want to move away from Gmail and random laptops.", 'I set up the basics of your business IT so everything works well and securely from day one.', ['Domain and business email (Microsoft 365 or Google)', 'Two-factor sign-in and proper email security', 'Laptops set up', 'Backup of email and files'], 'from €349', 'excl. VAT'), ('Office network', 'You have an office, practice or shop and the network simply has to keep working.', 'I design and install a secure network that I can manage remotely.', ['Router/firewall and access points (e.g. UniFi)', 'Separate networks for business, guests and cameras', 'Neatly installed and labelled', 'Network documentation'], 'from €499', 'excl. VAT + equipment')]), ('For businesses: subscription', "I keep an eye on your IT so you don't have to. 12-month contract, then cancel monthly. One-off start €99, free if I built your network.", [('Netwerk Basis', 'Small businesses that mainly want the network to keep working.', 'I monitor your network and keep it up to date. You rarely need help, and when you do, you pay per quarter hour.', ['Monitoring day and night with automatic alerts', 'Firmware updates for router and access points', 'Backup of network settings', 'Remote help: €15 per 15 minutes'], '€29 / month', 'excl. VAT. First 3 months free with a new office installation.'), ('Netwerk Plus', 'Businesses that regularly have questions and want steady help.', 'Everything in Netwerk Basis, plus regular help and advice.', ['Everything in Netwerk Basis', 'Up to 1 hour of remote help per month', 'A short report with advice every quarter', 'Priority for a Saturday visit'], '€49 / month', 'excl. VAT'), ('Kantoor Zorgeloos', 'Offices with a few workstations that want to outsource IT completely.', 'Everything in Netwerk Plus, plus management of your computers and accounts.', ['Everything in Netwerk Plus', 'Updates, antivirus and backup of workstations', 'Accounts in Microsoft 365 or Google: new starter, leaver, forgotten password', 'One visit per year included'], '€79 / month', 'excl. VAT, incl. 3 workstations, +€15 per extra workstation')])],
  s1_note="Ad-hoc help outside a package: €65 per hour excl. VAT. Travel within 15 km included; Breda and Den Bosch with a travel surcharge.",
  s2_no="02 / How it works", s2_h="Measure first, advise second",
  steps=[("Send a message","Tell me what's going on using the form. You'll hear from me within 24 hours."),
         ("Measure & advise","I visit, measure your network and you get a report with a fixed price."),
         ("Fix & re-measure","Once you agree, I fix it. Then I measure again, so you can see it works.")],
  s3_no="03 / About", s3_h="Hi, I'm Kornel",
  about=["I work with networks and data center infrastructure every day. With Kornel IT I bring that experience to homes and small businesses in my own area.",
         "No sales talk and no boxes of equipment you don't need. I measure, explain the problem in plain language and choose what fits your situation."],
  spec=[("Speciality","Networks, Wi-Fi, cameras and smart home"),("Languages","Dutch, Polish, English"),("Area","Tilburg, Oisterwijk, Goirle, Waalwijk, Dongen"),("Visits","Sat and Sun 07:30–19:00"),("Reply","Within 24 hours")],
  s4_no="04 / Questions", s4_h="Frequently asked questions",
  faq=[("My provider says my speed is fine. Why is my Wi-Fi slow?","The speed up to your router is often fine, but things go wrong after that: walls, floors, interference from neighbours or a router in the wrong place. A Wi-Fi Check shows exactly where the signal drops."),
       ("Do I need to buy new equipment?","Not always. Sometimes a different location or setting is enough. If something new is needed, I only recommend what you actually need."),
       ("What does it cost?","Internet or Wi-Fi repair costs €99 excl. VAT (€119.79 incl.), up to an hour and a half on site. The home Wi-Fi Check costs €75 excl. VAT (€90.75 incl.), the IT check for businesses €99 excl. VAT (€119.79 incl.). For an installation or office network you get a fixed price up front."),
       ("Where can I put up a camera?","Point a camera at your own home or premises, and preferably not at the street or the neighbours' garden. Let visitors know there is a camera and don't keep footage longer than needed. Businesses with staff have extra obligations. I take this into account when choosing the spot and settings, but you remain responsible for how the cameras are used."),
       ("How does a subscription work?","Your network needs manageable equipment, for example UniFi. Onboarding is a one-off €99 and free if I installed your network. I handle alerts in the evenings and on Saturdays. The contract runs 12 months, then it can be cancelled monthly."),
       ("Do you work for businesses?","Yes, for freelancers and small businesses with up to about 20 people: offices, practices, shops and hospitality."),
       ("When can you come by?","I visit on Saturdays and Sundays, between 07:30 and 19:00. Let me know in the form which day and time suit you. I reply to messages within 24 hours, on weekdays too.")],
  s5_no="05 / Contact", s5_h="Tell me what's going on",
  s5_lead="Briefly describe your situation. You'll hear from me within 24 hours.",
  c_email="Email", c_phone="Phone", c_hours="Visits", c_hours_v="Sat and Sun 07:30–19:00", c_area="Area", c_area_v="Tilburg and surroundings",
  f_name="Name", f_email="Email", f_type="What is it about?", f_msg="Message",
  f_types=["Internet problem","Wi-Fi Check","IT check for businesses","Home Wi-Fi","Internet installation","Cameras","Smart home","Office network","Business start-up","IT subscription","Something else"],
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
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/bricolage-grotesque-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<meta name="theme-color" content="#10282D">
<link rel="stylesheet" href="/styles.css?v=5">
{extra}</head>
<body>
"""


def header(l, t, home, nav_html, paths):
    return f"""<a class="skip" href="#main">{t['skip']}</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{home}" aria-label="Kornel IT – home">{LOGO}</a>
    <nav class="nav" aria-label="{t['nav_label']}">
      {nav_html}
      {langs_switch(l, paths)}
    </nav>
  </div>
</header>
"""


def sig(v):
    """Klasa koloru w tabeli Wi-Fi Check według siły sygnału w dBm."""
    return "sig-top" if v >= -55 else "sig-ok" if v >= -67 else "sig-weak" if v >= -80 else "sig-bad"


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
               f'"url":"{DOMAIN}/","email":"{EMAIL}","telephone":"{PHONE_TEL}","image":"{DOMAIN}/og-image.png","identifier":{{"@type":"PropertyValue","propertyID":"KvK","value":"{KVK}"}},"openingHours":"Sa-Su 07:30-19:00","sameAs":["{FACEBOOK}"],'
               '"knowsLanguage":["nl","pl","en"],"areaServed":["Tilburg","Oisterwijk","Goirle","Waalwijk","Dongen"],'
               '"address":{"@type":"PostalAddress","addressLocality":"Tilburg","addressCountry":"NL"}}</script>\n')
    rows = []
    for room, (b, af) in zip(t["rooms"], METER):
        pct = lambda v: max(4, min(100, round((v + 95) / 60 * 100)))
        rows.append(f'<tr><td>{room}</td><td class="v {sig(b)}"><b>{b}</b></td><td class="v {sig(af)}"><b>{af}</b></td>'
                    f'<td aria-hidden="true"><span class="bar"><i class="w {sig(b)}" style="width:{pct(b)}%"></i></span>'
                    f'<span class="bar" style="margin-top:3px"><i class="{sig(af)}" style="width:{pct(af)}%"></i></span></td></tr>')
    c = t["meter_cols"]
    meter = f"""<figure class="meter" aria-label="{t['meter_title']} – {t['meter_tag']}" style="margin:0">
      <header><span class="mono">{t['meter_title'].upper()}</span><span class="mono">{t['meter_tag']}</span></header>
      <table>
        <thead><tr><th scope="col">{c[0]}</th><th scope="col" style="text-align:right">{c[1]}</th><th scope="col" style="text-align:right">{c[2]}</th><th aria-hidden="true"></th></tr></thead>
        <tbody>{''.join(rows)}</tbody>
      </table>
      <footer class="mono">{t['meter_foot']}</footer>
    </figure>"""
    services, i = "", 0
    for gname, glead, items in t["service_groups"]:
        lis = ""
        for (n, who, d, bullets, p, sm) in items:
            i += 1
            bl = "".join(f"<li>{b}</li>" for b in bullets)
            lis += (f'<li><span class="no">{i:02d}</span><div><h4>{n}</h4>'
                    f'<p class="who"><b>{t["for_who"]}:</b> {who}</p><p>{d}</p>'
                    f'<ul class="incl" aria-label="{t["incl"]}">{bl}</ul></div>'
                    f'<div class="price">{p}<small>{sm}</small></div></li>')
        services += (f'<div class="svc-group"><h3>{gname}</h3><p class="svc-lead">{glead}</p>'
                     f'<ul class="services">{lis}</ul></div>')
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
    {services}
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
      <div class="lead" style="color:var(--c-text)">{about}</div>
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
          <li><span class="mono">{t['c_phone']}</span><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li><span class="mono">{t['c_email']}</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><span class="mono">Facebook</span><a href="{FACEBOOK}" rel="noopener">Kornel-IT</a></li>
          <li><span class="mono">KvK</span><span>{KVK}</span></li>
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
{CF_BEACON}
</body>
</html>
"""


def footer(l, t):
    return f"""<footer class="site-footer">
  <div class="wrap">
    <p class="mono">© <span id="year">2026</span> Kornel IT · KvK {KVK} · {t['c_hours_v']}</p>
    <p><a href="{PRIV[l]}">{t['foot_priv']}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{FACEBOOK}" rel="noopener">Facebook</a></p>
  </div>
</footer>
"""


PRIVACY = {
"nl": ("Privacyverklaring", "Hoe Kornel IT omgaat met je persoonsgegevens.", """
<p class="mono">Laatst bijgewerkt: 23 december 2026</p>
<p>Kornel IT, gevestigd in de gemeente Tilburg en ingeschreven bij de KvK onder nummer {kvk}, is verantwoordelijk voor de verwerking van persoonsgegevens zoals beschreven in deze verklaring. Contact: <a href="mailto:{e}">{e}</a>.</p>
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
<p>Deze website gebruikt geen cookies. Voor anonieme bezoekersstatistieken gebruik ik Cloudflare Web Analytics: dat telt paginabezoeken zonder cookies en zonder je als persoon te volgen. Lettertypen worden vanaf deze website zelf geladen.</p>
<h2>Jouw rechten</h2>
<p>Je mag je gegevens inzien, laten corrigeren of laten verwijderen, en bezwaar maken tegen de verwerking. Stuur daarvoor een mail naar <a href="mailto:{e}">{e}</a>. Je kunt ook een klacht indienen bij de <a href="https://autoriteitpersoonsgegevens.nl">Autoriteit Persoonsgegevens</a>.</p>
<p><a href="/">← Terug naar de homepage</a></p>"""),
"pl": ("Polityka prywatności", "Jak Kornel IT przetwarza Twoje dane osobowe.", """
<p class="mono">Ostatnia aktualizacja: 23 grudnia 2026</p>
<p>Kornel IT z siedzibą w gminie Tilburg (Holandia), wpisany do rejestru KvK pod numerem {kvk}, odpowiada za przetwarzanie danych osobowych opisane w tej polityce. Kontakt: <a href="mailto:{e}">{e}</a>.</p>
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
<p>Ta strona nie używa cookies. Do anonimowych statystyk odwiedzin używam Cloudflare Web Analytics: liczy wyświetlenia stron bez cookies i bez śledzenia Ciebie jako osoby. Czcionki są ładowane z tej strony.</p>
<h2>Twoje prawa</h2>
<p>Masz prawo wglądu do swoich danych, ich poprawienia lub usunięcia oraz sprzeciwu wobec przetwarzania. Napisz na <a href="mailto:{e}">{e}</a>. Możesz też złożyć skargę do holenderskiego urzędu ochrony danych (<a href="https://autoriteitpersoonsgegevens.nl">Autoriteit Persoonsgegevens</a>).</p>
<p><a href="/pl/">← Wróć na stronę główną</a></p>"""),
"en": ("Privacy statement", "How Kornel IT handles your personal data.", """
<p class="mono">Last updated: 23 December 2026</p>
<p>Kornel IT, based in the municipality of Tilburg, the Netherlands, and registered with the Dutch Chamber of Commerce (KvK) under number {kvk}, is responsible for processing personal data as described in this statement. Contact: <a href="mailto:{e}">{e}</a>.</p>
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
<p>This website uses no cookies. For anonymous visitor statistics I use Cloudflare Web Analytics, which counts page views without cookies and without tracking you as a person. Fonts are served from this website itself.</p>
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
{body.format(e=EMAIL, kvk=KVK)}
</div></section></main>
{footer(l, t)}<script src="/main.js" defer></script>
{CF_BEACON}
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
