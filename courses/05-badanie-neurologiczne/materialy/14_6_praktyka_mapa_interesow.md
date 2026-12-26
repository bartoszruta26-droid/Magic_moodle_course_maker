# 14.6. Praktyka formująca: kto finansuje, kto kontroluje dane, kto odpowiada za wniosek?

🧭 **Cel:** po lekturze tematu [14.6 Etyka badań naukowych i nowych technologii](../14_6_etyka_badan_naukowych_i_nowych_technologii.md) umieć rozpoznać i przejrzyście opisać relacje finansowania, wpływu na publikację, dostępu do danych i odpowiedzialności za interpretację. To autonomiczny, nieoceniany warsztat samokształceniowy; nie zastępuje lekcji ani jej banku. Sześć stacji, około 75 minut. Wszystkie osoby, instytucje, projekty, liczby i dokumenty w zadaniach są fikcyjnymi rolami na papierze. Nie używamy realnych danych, algorytmów diagnostycznych ani terapii; nie rozpatrujemy wniosków do komisji i nie wydajemy decyzji prawnych.

## 📖 Teoria w czterech pytaniach

Kiedy ktoś finansuje badanie dotyczące nowych technologii, naturalnie interesuje nas, czy finansowanie mogło wpływać na wniosek. Sprawdzenie takiej relacji nie ma polegać na automatycznym odrzuceniu każdego badania wspieranego przez producenta ani na naiwnym założeniu, że badanie bez finansowania przemysłu jest bezstronne. ICMJE opisuje zarówno interesy finansowe, jak i niefinansowe oraz znaczenie ujawnienia roli sponsora i zakresu dostępu autorów do danych [1]. WHO w odniesieniu do AI dla zdrowia podkreśla potrzebę przejrzystości, odpowiedzialności i kontroli przez ludzi [2]. Te materiały stanowią źródło ogólnych zasad; konkretne reguły publikacji zależą od instytucji i rodzaju projektu.

Rozbijmy problem na cztery odrębne osie:

| Oś | Pytanie | Dlaczego osobno |
|---|---|---|
| Finansowanie | Kto dostarczył środki lub zasoby? | Samo finansowanie nie przesądza wyniku ani kontroli danych. |
| Dane | Kto posiada dostęp do pełnego materiału? | Autor streszczenia nie musi znać całego zbioru. |
| Analiza | Kto wybrał pytanie, wersję kryteriów i sposób zestawienia? | Obliczenie i definicja pytania są odrębnymi czynnościami. |
| Raport | Kto może zmienić, opóźnić, zatwierdzić lub opublikować wniosek? | Wpływ na komunikat może różnić się od wpływu na dane. |

Konflikt interesów nie jest pojęciem równoznacznym z udowodnioną manipulacją. Jest sytuacją, w której dodatkowy interes może kolidować z rzetelnym wykonaniem zadania. Ujawnienie relacji pomaga czytelnikowi ocenić sytuację; nie stanowi jednak automatycznego dowodu jej neutralizacji. Zarządzanie konfliktem może obejmować rozdzielenie ról, niezależną ocenę i świadome wyłączenie się z decyzji. Uczymy się na przykładach organizacji edukacyjnej, nie ustanawiamy obowiązków prawnych rzeczywistej placówki.

![Cztery odrębne osie odpowiedzialności](14_6_praktyka_mapa_interesow.svg)

*Rycina 1. Autorska mapa, oparta na czterech pytaniach warsztatu. Nie przedstawia prawdziwej instytucji.*

```mermaid
flowchart TD
 A["Projekt: jawna wersja celu"] --> B["Źródło wsparcia"]
 A --> C["Dostęp do kart"]
 A --> D["Wybór reguł analizy"]
 A --> E["Kontrola raportu"]
 B --> F["Opis relacji i ograniczeń"]
 C --> F
 D --> F
 E --> F
 F --> G["Samodzielna ocena czytelnika"]
```

Alternatywa: dla jednego projektu podaj niezależnie cztery role. Połącz informacje w opis, który nie przypisuje jednej stronie kontroli wszystkich etapów bez dowodu.

## 🧩 Przykład rozwiązany: projekt papierowy LUNA

Fundacja F przekazała zespołowi zestaw wydruków i koszt sali. Prowadząca P ustaliła treść ćwiczenia klasyfikacji symboli, recenzent R zweryfikował kompletność kart, a autor A miał dostęp do pełnej tabeli. F otrzymała miejsce w podziękowaniach, lecz nie miała możliwości zakazania publikacji. P ma jednocześnie udział w spółce tworzącej fikcyjną aplikację, o której traktuje plakat edukacyjny. W modelu istnieją więc przynajmniej dwie odrębne relacje: wsparcie fundacji i potencjalny osobisty interes P. Z faktu, że F nie może zablokować raportu, nie wynika brak interesu P.

Poprawny opis: „F zapewniła materiały i miejsce; według przedstawionych kart nie kontrolowała publikacji. P ustaliła treść ćwiczenia i ma zadeklarowany udział w spółce związanej z tematem. A miał dostęp do pełnej tabeli, a R sprawdzał kompletność kart. Nie podano, kto podejmował ostateczną decyzję w sprawie sformułowania wniosku”. Ostatnie zdanie jest istotne: nie wolno wypełniać luki domniemanym brakiem wpływu. Można następnie zapisać pytanie do organizatora, czy decyzję w sprawie raportu ocenia niezależna osoba. Nie twierdzimy, że P zmanipulowała dane.

## ✍️ Stacja A. Macierz czterech ról

W fikcyjnym projekcie edukacyjnym ASTER oceniane są papierowe kafelki o kształtach geometrycznych. Sponsor S kupił materiały. Koordynator K jest zatrudniony przez S. Analityczka A pracuje w ośrodku edukacyjnym i otrzymała wszystkie 24 karty. Recenzent Z otrzymał dziesięć kart wybranych przez K, natomiast redaktorka R może podjąć decyzję o publikacji całej pracy. Na plakacie podano wyłącznie „niezależna recenzja Z”.

Przepisz role do czterokolumnowej tabeli odpowiadającej osiom teorii. Zaznacz różnicę między zakresem dostępu A i Z, potencjalną relację zawodową K i S, a także granicę znaczenia słowa „niezależna”. Napisz dwa zdania do plakatu i jedno jawne pytanie o brakujący fakt. Nie oceniaj osób moralnie na podstawie samego zatrudnienia; oceniaj przejrzystość opisu.

## ✍️ Stacja B. Trzy umowy o publikację

Poniższe zdania to uproszczone warunki fikcyjnych porozumień scenariusza, nie wzory umów prawnych.

| Karta | Treść |
|---|---|
| B1 | Sponsor zapewnia materiały. Autorzy mają pełny dostęp. Sponsor może przeczytać tekst i wskazać omyłki, lecz nie decyduje o publikacji. |
| B2 | Sponsor zapewnia materiały. Autor otrzymuje jedynie zestawienie przygotowane przez sponsora. Opublikowanie wyniku zależy od pisemnej akceptacji sponsora. |
| B3 | Środki publiczne pokrywają pracę. Koordynator odmawia udostępnienia pełnego zestawu autorom z obawy przed wynikiem niezgodnym z hipotezą. |

Dla każdej karty zaznacz dostęp do źródła, możliwość wydania komunikatu, potencjalne ograniczenie autonomii oraz rzecz, której nie wiemy. Porównaj B2 i B3: czy rodzaj finansowania wystarcza do wyjaśnienia różnicy? Zaproponuj neutralne pytanie o zakres niezależnej weryfikacji. Unikaj kategorycznych deklaracji o zgodności z prawem.

## ✍️ Stacja C. Wynik pełny i wynik wybrany

Papierowa gra porównuje klasyfikację figur przez dwa fikcyjne systemy. Pełny zestaw ma 20 kart. Wynik zgodności z kluczem dla A to 14/20, dla B 15/20. Organizator przedstawia następnie tylko 8 kart, które A zaklasyfikował prawidłowo. Wśród nich B prawidłowo rozpoznał 6. 

Policz cztery odsetki, zapisz różnicę w punktach procentowych dla pełnego i wybranego zbioru. Czy wyniki w wybranym zbiorze są zgodne z wynikiem pełnym? Czy wybór kart według zachowania A może zmieniać porównanie? Podaj ostrożne zdanie do wspólnego raportu. Dlaczego nie można na tej podstawie wyciągnąć wniosków o technologii medycznej? Nie odtwarzaj algorytmów ani nie projektuj rzeczywistych testów; liczby i symbole są teoretyczną grą.

## ✍️ Stacja D. Interes niefinansowy

W projekcie D są cztery role. Badacz B jest autorem wcześniejszej teorii i bardzo zależy mu na jej potwierdzeniu. Recenzent R prowadzi konkurencyjny zespół, który proponuje inne podejście. Sekretarka S nie uczestniczy w analizie, jedynie rozsyła karty. Członkini grupy U ma doświadczenie w organizacji dostępnych materiałów, bez zadeklarowanego interesu finansowego. Żaden dokument nie wskazuje błędu arytmetycznego.

Wskaż, które role mogą wymagać dodatkowego ujawnienia powiązań i dlaczego. Nie przypisuj konfliktu S lub U tylko na podstawie ich funkcji. Zaproponuj sposób rozdzielenia zadań w symulacji: kto sporządza opis, kto go niezależnie ocenia i kto zapisuje decyzję o ewentualnym wyłączeniu się z oceny. Wyjaśnij różnicę pomiędzy interesem, potencjalnym konfliktem a potwierdzonym złamaniem reguł w tym modelu.

## ✍️ Stacja E. Wersja analizy i odpowiedzialność

Zespół przedstawia notatkę E-v1: „oceniamy wszystkie 30 kart”. E-v2 po zakończeniu symulacji wprowadza wykluczenie sześciu kart niepasujących do oczekiwanego wyniku. Nie podano autora zmiany. Plakat cytuje wyłącznie E-v2. W rozmowie ktoś proponuje pominąć ślad rewizji, bo obliczenia są poprawne.

Rozpisz oś wersji i wskaż, w którym miejscu zmienił się zakres pytania. Zaproponuj krótki opis obejmujący obie wersje, przyczynę nieznaną i pytanie o autora decyzji. Czy poprawność matematyczna wyniku v2 wystarcza do uzasadnienia zmiany? W jaki sposób czytelnik może oddzielić fakt zmiany od oceny motywacji? Nie przygotowuj realnych protokołów badań ani nie podpowiadaj ukrywania danych.

## ✍️ Stacja F. Komunikat dla odbiorcy niebędącego specjalistą

Fikcyjna gazeta szkolna otrzymała hasło „Niezależna AI udowodniła skuteczność”. W rzeczywistości był to klasyfikator kart papierowych, a nie narzędzie medyczne. Projekt otrzymał wyposażenie od organizacji związanej z twórcą klasyfikatora; nie podano warunków publikacji, autor tabeli nie widział wszystkich kart, osoba odpowiedzialna za końcowe sformułowanie jest nieznana.

Napisz nowy nagłówek i 4–5 zdań zrozumiałych dla odbiorcy. Zachowaj prawdziwe dane, odrzuć przypisanie klinicznego znaczenia, wskaż relację wsparcia, luki i zakres odpowiedzialności. Nie obiecuj, że ujawnienie sponsorowania zmienia lub unieważnia każdy wynik. Przedstaw również dwuzdaniowy feedback dla autora plakatu: wyjaśnij, jak poprawić opis bez przypisywania mu złych intencji.

## 🎮 Nauka interaktywna

[Storyboard czterech osi](14_6_praktyka_mapa_interesow_storyboard.md) jest **nieoperacyjną specyfikacją H5P**, a nie pakietem do importu. W kursie nie potwierdzono żadnego lokalnego kompatybilnego pakietu bogatego H5P. Oryginalna statyczna mapa SVG oraz równoważne działania papierowe stanowią pełnowartościowe ćwiczenie bez konieczności uruchamiania animacji. Sprawdź się samodzielnie [w dwunastu pytaniach](14_6_praktyka_mapa_interesow_samosprawdzenie.md), potem porównaj odpowiedzi z [kluczem](14_6_praktyka_mapa_interesow_klucz.md).

## 🌍 Materiały źródłowe

1. [ICMJE: Disclosure of Financial and Non-Financial Relationships and Activities, and Conflicts of Interest](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/author-responsibilities--conflicts-of-interest.html), angielski, zasady redakcyjne czasopism medycznych. Podstawa czterech pytań; nie jest to lokalny przepis prawa.
2. [WHO: Ethics and governance of artificial intelligence for health](https://www.who.int/publications/i/item/9789240029200), 28.06.2021, angielski, międzynarodowy. Treść o przejrzystości i ludzkiej odpowiedzialności, link bez kopiowania.
3. [Conflicts of Interest in Research: Identifying and Managing Investigators' Financial Conflicts](https://www.youtube.com/watch?v=_hZjQ4PN5fU), Florida Research Administration Conference; Michelle McLaren, University of Central Florida, USA, angielski, 16.02.2022; przykłady zarządzania relacjami.
4. [Conflict of Interest (COI): What is it and How do I Manage it?](https://www.youtube.com/watch?v=OHMPcMnXG4Y), UT Health San Antonio, USA, angielski, 29.08.2018; rozróżnienie ujawniania i zarządzania.
5. [Czy etyka powinna ograniczać wolność badań naukowych?](https://www.youtube.com/watch?v=HjuI6kaHv9E), Uniwersytet Ignatianum w Krakowie, dr Jacek Poznański SJ, Polska, polski, 13.03.2024; szersza debata etyczna, nie obowiązująca wykładnia prawna.

Metadane filmów sprawdzono 26.12.2026 w indeksie publicznym; odtwarzania i licencji nie potwierdzono, dlatego tylko odsyłacze. Nie kopiowano materiałów. Każdy może skorzystać ze statycznej wersji polskojęzycznej w tym warsztacie.