# 95.1 — Praktyka formująca: napisy zsynchronizowane z informacją

> 🧩 Samodzielny materiał do nauki, nie podlega ocenie. Temat 95.1 dotyczy między innymi narządów zmysłów i potrzeb komunikacyjnych. Tu ćwiczymy wyłącznie dostępność informacji w fikcyjnej wystawie kartonowych makiet. Nie badamy słuchu, nie stosujemy aparatury, nie rozpoznajemy zaburzeń, nie wyznaczamy klinicznych parametrów ani nie prowadzimy rehabilitacji. Wszystkie wypowiedzi, znaczniki czasu i zdarzenia są wymyślone. Nie ma ścieżki audio ani nagrań innych osób. 

## 🎯 Cel

Uczestnik rozróżnia zapis wypowiedzi od informacji przekazanej dźwiękiem, łączy tekst z właściwym zdarzeniem i chwilą, poprawia błędne przypisanie wypowiedzi, ustala czytelne następstwo oraz tworzy samodzielny odpowiednik tekstowy krótkiego fikcyjnego materiału. Rozpoznaje także, że napisy nie rozwiązują wszystkich potrzeb komunikacyjnych. Ćwiczenie ma pomóc przyszłemu autorowi materiałów edukacyjnych zrozumieć trzy niezależne własności: zgodność znaczenia, kompletność informacji i synchronizację czasową.

Przygotuj kartkę i tabelę z pięcioma kolumnami: identyfikator, źródło, przedział czasu, treść, uzasadnienie. Możesz wykonać pracę bez rysowania, bez słuchania i bez odtwarzacza. Sekundy poniżej są umownymi znacznikami scenariusza, nie pomiarami zdolności uczestnika, nie normami szybkości czytania. Przedziały zapisujemy jako od początku włącznie do końca wyłącznie. Dwa sąsiednie przedziały 0–3 i 3–6 stykają się, lecz nie mają wspólnego czasu trwania.

## 🔎 Trzy warstwy informacji

W scenariuszu papierowego filmu rozróżniamy:
- **M** — wypowiedzi. Mogą mieć przypisanego mówcę, gdy bez tego nie wiadomo, kto mówi.
- **D** — znaczące zdarzenia dźwiękowe opisane słowami. Na przykład w fikcyjnym filmie odgłos kartonowego dzwonka sygnalizuje przejście do innej ekspozycji. Uczestnik nie ma niczego słuchać; opis zdarzenia już znajduje się na papierze.
- **W** — zdarzenia widoczne. Gdy ważna informacja pochodzi wyłącznie z obrazu, napisy opisujące warstwę dźwiękową mogą jej nie przenosić. Samodzielny opis tekstowy powinien natomiast uwzględnić ważne informacje wizualne, jeżeli są konieczne do zrozumienia przekazu.

Zapis tekstowy może przechować wszystkie potrzebne zdania, a mimo to przypisać je do innej chwili. Napisy mogą być idealnie zsynchronizowane, ale pomijać ważny sygnał. Mogą również przedstawiać dźwięki poprawnie, lecz błędnie oznaczać osobę mówiącą. Żaden z tych problemów nie jest tym samym. Dlatego poprawności napisów nie należy oceniać wyłącznie przez liczbę znaków. W ćwiczeniach jawnie odróżniamy materiał źródłowy, proponowaną reprezentację i jej przegląd.

W3C opisuje napisy dla materiałów audiowizualnych jako tekstowy odpowiednik potrzebnych informacji dźwiękowych związany czasowo z nagraniem. Podstawowe zrozumienie tej zależności wystarcza do naszych modeli. To nie jest pełna ocena zgodności ze standardem dostępności. Napisy, transkrypcja i tłumaczenie migowe pełnią różne funkcje; wybór dostępnego kanału pozostaje związany z potrzebami odbiorcy. Nie zakładamy, że każdy człowiek komunikujący się w inny sposób będzie korzystać z jednej formy.

| Element | Pytanie do autora | Błąd przykładowy |
|---|---|---|
| Znaczenie | Czy tekst przekazuje to samo? | zamiana „nie otwieramy” na „otwieramy” |
| Źródło | Czy wiadomo kto mówi lub skąd pochodzi sygnał? | przypisanie komentarza do innej osoby |
| Istotność | Czy ważne zdarzenie ma odpowiednik? | pominięcie dzwonka oznaczającego koniec sceny |
| Czas | Czy tekst występuje wraz ze zdarzeniem? | podanie komunikatu dopiero po zmianie planszy |
| Samodzielny tekst | Czy czytelnik orientuje się bez obrazu oraz dźwięku? | użycie „tutaj” bez podania obiektu |

## 🗺️ Infografika

![Cztery fazy: wypowiedź A w 0–3, sygnał w 3–4, wypowiedź B w 4–7, widoczna karta w 7–9.](95_1_praktyka_napisy_i_czas.svg)

```mermaid
flowchart TD
 A["📄 Scenariusz: M, D, W"] --> B["Zaznacz znaczenie i źródło"]
 B --> C["⏱️ Oś czasu"]
 C --> D["Napisy: M i znaczące D"]
 C --> E["Tekst samodzielny: potrzebne M, D, W"]
 D --> F["Porównaj z opisem źródłowym"]
 E --> F
 F --> G["📝 Popraw błędy i opisz ograniczenia"]
```

Alternatywa: najpierw ustalamy jakie informacje przekazuje każde zdarzenie i skąd pochodzi. Umieszczamy je na osi. Z istotnych zdarzeń dźwiękowych oraz wypowiedzi tworzymy napisy. W osobnej wersji samodzielnego tekstu dołączamy również opis koniecznych zdarzeń widocznych. Następnie sprawdzamy kolejność i znaczenie w obu reprezentacjach.

## ✍️ Przykład rozwiązany: wystawa Papierowy Las

Źródło: w czasie 0–3 osoba A mówi „Zaczynamy od mapy”. W 3–4 rozbrzmiewa umowny dzwonek oznaczający zmianę planszy. W 4–7 osoba B spoza kadru informuje „Kolejna mapa jest po prawej”. W 7–9 widać kartę o treści „Sala K”. Karta nie jest czytana na głos. Nie odtwarzamy dźwięków ani wypowiedzi; pracujemy na tym opisie.

Przyjmijmy, że w źródłowym obrazie A jest rozpoznawalna, ale B nie jest widoczna. Dla celów dydaktycznych przypiszemy oboje w tabeli, aby odróżnić ich role.

| Czas | Rodzaj | Napisy |
|---|---|---|
| 0–3 | M | A: Zaczynamy od mapy. |
| 3–4 | D | [Dzwonek oznaczający zmianę planszy] |
| 4–7 | M | B: Kolejna mapa jest po prawej. |
| 7–9 | W | brak dodatkowego napisu dźwiękowego |

Samodzielny tekst: „A zapowiada rozpoczęcie od mapy. Dzwonek oznacza zmianę planszy. B, spoza kadru, podaje, że kolejna mapa znajduje się po prawej. Na końcu pojawia się karta z napisem Sala K”. To opis kolejności, a nie obowiązkowy format dosłownej transkrypcji. Gdyby celem był wierny zapis wypowiedzi, zachowalibyśmy także dokładne słowa w cudzysłowie.

Sprawdzenie: czytelnik otrzymuje nie tylko słowa, ale i znaczenie sygnału oraz nazwę sali. W napisach nie wymyślamy dźwięku w czasie wyświetlania karty. Nie przypisujemy informacji B osobie A. Nie dodajemy do napisu dźwięku, którego nie ma w scenariuszu. Wersja samodzielna explicite wyjaśnia, że karta została pokazana, a nie odczytana. Sposób opisania zdarzeń dźwiękowych jest kwestią redakcyjną, pod warunkiem zachowania ich informacji. 

## 🛠️ Stacja 1. Napisy, które trafiają we właściwą chwilę

Źródłowy scenariusz Wystawy Kształtów: A mówi od 0 do 4 „Proszę spojrzeć na kwadrat”; w 4–5 pojawia się krótki dźwięk oznaczający zmianę sceny; B mówi od 5 do 8 „Teraz trójkąt”; od 8 do 10 widać tablicę „Model nr 2”, bez komentarza głosowego. W projekcie napisów mamy trzy wpisy: N1 w 0–4 „A: Proszę spojrzeć na kwadrat”; N2 w 4–5 „B: Teraz trójkąt”; N3 w 5–8 „[Sygnał zmiany sceny]”. Na końcu nie ma tekstu dodatkowego.

1. Zbuduj tabelę czterech zdarzeń źródłowych z oznaczeniami M/D/W. Podkreśl fragmenty, które nie są wypowiedziami.
2. Porównaj N1, N2 i N3 z osią czasu. Wskaż dokładnie, które treści występują w złej chwili mimo poprawnego brzmienia.
3. Zapisz poprawione trzy napisy wraz z czasami. Nie dopisuj nazwy modelu do czyjejś wypowiedzi.
4. Przygotuj samodzielny opis tekstowy, w którym uwzględnisz tablicę z numerem modelu. Powiedz, dlaczego sam tekst dialogów nie wystarcza do jego odtworzenia.

## 🧭 Stacja 2. Kto mówi, a kto jest widoczny?

Papierowy mini-scenariusz: w 0–3 osoba K pokazana z przodu mówi „Tu jest wejście”; w 3–6 osoba L poza kadrem mówi „Nie, to wyjście”; w 6–9 kamera pokazuje wyłącznie znak strzałki, a K mówi „Dziękuję za poprawkę”. W pliku napisów każda wypowiedź ma oznaczenie K. Czasy są prawidłowe, słowa są zachowane.

1. Wyjaśnij dlaczego poprawna synchronizacja i poprawne słowa nie rozwiązują tu kwestii źródła wypowiedzi.
2. Przygotuj trzy napisy z właściwymi identyfikatorami, zachowując dokładnie słowo „Nie”.
3. W osobnym wariancie identyfikator L nie znajduje się w scenariuszu, wiadomo tylko, że mówi inna osoba poza kadrem. Zapisz dopuszczalny neutralny odpowiednik, bez zgadywania nazwiska i roli.
4. Napisz dwa zdania o ryzyku utraty znaczenia, gdy pomijamy negację lub przypisujemy sprostowanie osobie, która wypowiedziała wcześniejszy komunikat.

## 🧾 Stacja 3. Istotny sygnał a przypadkowe tło

Źródło A: uczestnicy fikcyjnej wystawy stoją przy kartonie. W 0–2 osoba A mówi „Poczekajmy na znak”. W 2–3 słychać przesunięcie kartki niezwiązane z przekazem. W 3–4 scenariusz opisuje pojedynczy sygnał oznaczający otwarcie kolejnej ekspozycji. W 4–6 B mówi „Możemy przejść dalej”. W 6–7 w tle słychać przypadkowe przesunięcie krzesła. Zadanie nie polega na generowaniu, odtwarzaniu lub badaniu dźwięku.

1. Oznacz każde zdarzenie i zaproponuj, które z opisanych dźwięków musi mieć odpowiednik dla zrozumienia treści. Uzasadnij wybór na podstawie fabuły.
2. Ułóż napisy w poprawnej kolejności wraz z czasem i źródłem. Dla sygnału opisz jego znaczenie jedynie w granicach tego, co zapisano.
3. Rozważ drugi wariant: w świadectwie brakuje informacji, czy sygnał oznacza otwarcie czy zamknięcie ekspozycji, wiadomo jedynie, że go wpisano. Zapisz neutralny odpowiednik i wskaż niepewne znaczenie redaktorowi.
4. Wyjaśnij, dlaczego jeden rodzaj dźwięku może być istotny w jednym scenariuszu, a w innym nie. Podaj wymyślony przykład związany z wystawą, nie z sytuacją medyczną.

## 🔄 Stacja 4. Montaż zmienia oś, nie automatycznie znaczenie

Projekt ma trzy zdarzenia: A w 0–3, D w 3–4, B w 4–7. Redaktor wstawił przed D nową, dwusekundową kartę wizualną „Plansza B”, bez zmiany wypowiedzi. Na końcu dodał kartę 9–11 „Dziękujemy”. Napisy pozostały z poprzedniej wersji.

1. Sporządź oś z nowymi przedziałami A, karty, D, B i karty końcowej. Pokaż, które zdarzenia nie zmieniły położenia czasowego.
2. Zapisz trzy nowe znaczniki napisów dźwiękowych. Oblicz przesunięcie początku i końca obu zdarzeń po wstawionej planszy.
3. Opracuj samodzielny tekst, który uwzględnia obie karty wizualne i opisuje miejsce sygnału oraz wypowiedzi. Jeśli nie znasz słów A i B, nie wymyślaj ich, lecz oznacz „treść nieudostępniona”.
4. Napisz uwagę archiwisty: dlaczego plik napisów z wersji poprzedniej nie może być automatycznie uznany za prawidłowy dla nowego montażu, choć nie modyfikowano dialogów.

## 📋 Stacja 5. Projekt własnej miniatury

Opracuj scenariusz edukacyjny do papierowej wystawy modeli geometrycznych. Użyj dwóch krótkich wymyślonych wypowiedzi, jednego znaczącego zdarzenia dźwiękowego opisanego w tekście oraz jednej karty wizualnej. Nie twórz rzeczywistego nagrania i nie korzystaj z danych osób.

1. Ustal cztery następujące po sobie niepokrywające się przedziały. Wpisz źródła, rodzaj i treść. Słowa referencyjne zachowaj na oddzielnej karcie.
2. Zapisz napisy dźwiękowe oraz samodzielny opis tekstowy. Wskaż, które informacje zachowasz dodatkowo w opisie ze względu na brak obrazu.
3. Celowo przesuń początek jednego napisu i usuń jeden znacznik mówcy. W oddzielnej kolumnie przedstaw korektę. Porównaj obie usterki oraz przywróć wersję poprawną.
4. Zredaguj krótką notatkę o ograniczeniach: nie sprawdzono renderu, odbioru przez użytkowników ani indywidualnych potrzeb. Wskaż, czego jeszcze należałoby się dowiedzieć od odbiorcy materiału, aby wybrać odpowiednią formę dostępu. Nie zgaduj preferencji na podstawie kategorii osób.

## 🎮 H5P i źródła

[Interaktywna oś czasu](../h5p/95_1_praktyka_napisy_i_czas.h5p) zawiera cztery punkty odkrywania, cztery fazy, oryginalną animację bez dźwięku i trzy pytania. Odpowiednik statyczny: 0–3 A, 3–4 sygnał, 4–7 B, 7–9 karta wizualna. Każdy punkt ma opis tekstowy. Pakiet sprawdzony statycznie, nie zaimportowano go i nie testowano renderu w Moodle.

- [W3C WAI, Captions/Subtitles](https://www.w3.org/WAI/media/av/captions/) — EN, instrukcja redakcyjna dotycząca napisów; nie kopiujemy jej tekstu.
- [W3C, WCAG 2.2, Understanding 1.2.2](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded) — EN, objaśnienie kryterium, źródło rozróżnienia informacji głosowych i pozagłosowych. Nie składamy deklaracji zgodności.
- [Portal gov.pl, Multimedia](https://www.gov.pl/web/dostepnosc-cyfrowa/multimedia) — PL, publiczne objaśnienie napisów rozszerzonych, transkrypcji i audiodeskrypcji.
- [W3C WAI — Video Captions](https://www.youtube.com/watch?v=iWO5N3n1DXU) — EN, około 2016, edukacyjne wideo o napisach; opis wskazuje warunki korzystania z materiałów WAI, nie potwierdzono ponownego użycia nagrania.
- [Monika Szczygielska, Fundacja Widzialni — Jak zorganizować dostępne wydarzenie? cz. 1](https://www.youtube.com/watch?v=1PUguxiSAiI) — PL, około 2019, wykład z napisami i PJM, organizator Biuro Programu Niepodległa. Zastosowanie: różnorodne rozwiązania dostępności, licencja niepotwierdzona.
- [DVTV — titulky pro neslyšící](https://www.youtube.com/watch?v=z9zQdnWUeBg) — CZ, około 2020, przykład inicjatywy medialnej, nie jest dowodem skuteczności ani standardem; licencja niepotwierdzona.

Zweryfikowano dostępne metadane 27.12.2026, nagrań nie odtwarzano. Publiczny link nie jest otwartą licencją; nie kopiujemy wideo, audio ani cudzych ilustracji. Oryginalna grafika i GIF są bez dźwięku. Innych języków nie dodawano kosztem trafności. 

[Klucz](95_1_praktyka_napisy_i_czas_klucz.md) · [Samosprawdzenie](95_1_praktyka_napisy_i_czas_samosprawdzenie.md)
