# 1.7. Zadanie oceniane: „Najczęstsze” — stan, okres i pierwsze wejście

**Kurs:** Badanie endokrynologiczne, moduł 1, rozdział 1.7: „Najczęstsze zaburzenia endokrynologiczne – przegląd”. To odrębne zadanie sprawdzające rozumienie używanych w rejestrach miar częstości, nie kolejna lekcja kliniczna. Nie obliczamy żadnych rzeczywistych częstości chorób, nie klasyfikujemy osób i nie ustalamy rozpoznań, progów, badań, profilaktyki czy leczenia. Wszystkie karty mają wymyślone identyfikatory, a symbole A i B nie oznaczają chorób ani stanów zdrowia. Są to obiekty papierowej gry: kartoniki, na których w określonym momencie pojawia się lub znika znak.

**Czas:** 75 minut. Materiały: ten arkusz, ołówek, kalkulator lub arkusz pustej tabeli. Oddajesz jeden opatrzony nagłówkami dokument. Nie korzystamy z baz pacjentów, danych uczestników ani pomiarów. Wyniki arytmetyczne są punktowane łącznie z interpretacją, a nie zamiast niej. Rozwiązanie i rubrykę otrzymasz po wykonaniu zadania.

## 📚 Podstawa pojęciowa i cel

Słowo „najczęstsze” w tytule przekroju tematycznego nie wskazuje samo, czy autor mówi o zdarzeniach nowych, o obiektach z daną etykietą w określonym momencie, o wszystkich obiektach z etykietą w przedziale czasu, czy o częstości wpisów dokumentacyjnych. W epidemiologii takie rozróżnienia mają znaczenie naukowe. W dydaktyce można przećwiczyć ich logiczną strukturę bez jakichkolwiek danych zdrowotnych. CDC odróżnia miary stanu od miar nowych przypadków w ramach określonej populacji i czasu [1,2], a podręcznik WHO rozwija pojęcia czasu i populacji odniesienia [3]. W naszej papierowej grze skład puli i znaczenie znaku są jawne i nie imitują procesów biologicznych.

1. **Stan punktowy:** ile różnych kart ma znak A w konkretnym momencie spośród wszystkich kart obecnych wówczas.
2. **Stan okresowy:** ile różnych kart miało znak A przynajmniej raz w zadanym przedziale, w zamkniętym zbiorze, którego początek, koniec i skład znamy.
3. **Pierwsze wejście:** ile kart, które nie miały znaku na początku, otrzymało go po raz pierwszy w przedziale; w kompletnie obserwowanej zamkniętej puli można to odnieść do liczby kart początkowo bez znaku.
4. **Strumień względem czasu:** liczba pierwszych wejść podzielona przez sumę okresów, w których karty były jeszcze bez znaku i pozostawały w obserwacji. Jednostką jest pierwsze wejście na kartookres, nie procent.
5. **Wpisy:** liczba wierszy w pliku. Jeden obiekt może mieć więcej niż jeden wiersz; liczba wpisów nie zawsze odzwierciedla liczbę obiektów czy zdarzeń.

W prawdziwych badaniach sposób wyznaczania populacji i obserwacji bywa znacznie bardziej złożony. Tu reguły gry podajemy przed każdym obliczeniem, aby odpowiedź można było uzasadnić bez dodatkowych informacji. Nie przenosimy liczb z kartoników na populacje ludzi. W szczególności nie interpretujemy 50% kart jako prawdopodobieństwa konkretnej choroby. Uczymy się argumentacji metodologicznej.

## 🔎 Rozwiązany przykład rozgrzewkowy

Osiem kart istnieje od początku T0 do końca T2, obserwacja jest kompletna. Pomiędzy kolejnymi momentami upływa jedna jednostka czasu. Gdy stan w T0 to 0, a po raz pierwszy pojawia się 1 w T1, wejście nastąpiło na końcu pierwszego kartookresu. Jeżeli po tym znaku karta wraca do zera, nie liczymy jej kolejnego wejścia w tym przedziale jako pierwszego. W tym tabelarycznym przykładzie to proces administracyjny, nie model choroby.

| Karta | T0 | T1 | T2 | Uwaga |
|---|---:|---:|---:|---|
| A1 | 1 | 1 | 0 | Znacznik istnieje już na początku |
| A2 | 1 | 0 | 0 | Znacznik istnieje już na początku |
| A3 | 0 | 1 | 1 | Pierwsze wejście T1 |
| A4 | 0 | 0 | 1 | Pierwsze wejście T2 |
| A5 | 0 | 1 | 1 | Pierwsze wejście T1 |
| A6 | 0 | 0 | 0 | Bez znacznika |
| A7 | 0 | 0 | 0 | Bez znacznika |
| A8 | 0 | 0 | 0 | Bez znacznika |

W T0 stan punktowy wynosi 2/8, czyli 25%. W T2 widzimy 3/8, czyli 37,5%. Stan okresowy to pięć kart A1–A5, zatem 5/8 = 62,5%. Pierwszych wejść wśród sześciu kart początkowo bez znaku było trzy, zatem 3/6 = 50%. Kart A1 i A2 nie dodajemy do mianownika pierwszych wejść tylko dlatego, że istnieją w pełnej puli. Już miały znak w momencie rozpoczęcia gry. W ich przypadku pierwszy moment nadania znaku mógł nastąpić przed naszym przedziałem i nie jest znany.

Czas bez znacznika w obserwacji wynosi dla A3 i A5 po 1 kartookresie, dla A4 dwa, dla A6–A8 po dwa. Suma to 10 kartookresów. Strumień pierwszych wejść wynosi 3/10, czyli 0,3 wejścia na kartookres. Nie można nazwać go 30% kart, ponieważ jest ilorazem zdarzeń oraz sumy czasu. Po pierwszym wejściu nie naliczamy dalszego czasu do pierwszego wejścia. To specyficzna reguła naszego zadania; inne pytanie o powtarzające się przejścia wymagałoby innego licznika i definicji czasu.

```mermaid
flowchart LR
 A["Stan w T0: 2/8"] --> B["Przedział T0–T2: 3 pierwsze wejścia"]
 B --> C["Stan w T2: 3/8"]
 A --> D["Okres: 5 różnych kart"]
 B --> D
 E["Czas obserwacji bez symbolu"] --> F["Strumień: pierwsze wejścia / kartookresy"]
 C --> G["Opis stanu, nie strumienia"]
 D --> H["Opis okresu, nie liczba wpisów"]
```

**Tekst alternatywny:** w rozgrzewce w T0 znak ma 2 z 8 kart; w T2 znak mają trzy z ośmiu; w całym okresie pięć różnych kart miało znak. Trzy pierwsze wejścia wśród początkowo sześciu kart bez znaku oraz dziesięć kartookresów odpowiadają dwóm odrębnym miarom nowych wejść. Wszystkie liczby odnoszą się wyłącznie do kart w zadaniu.

![Plansza czterech miar: migawka T0, pierwsze wejście w czasie, migawka T2 i zbiór okresowy.](../../materialy/1_7_stan_okres_i_wejscie.svg)

*Autorska rycina do tego zadania, bez danych osobowych i figur z publikacji*. [H5P: cztery widoki papierowego rejestru](../../h5p/1_7_stan_okres_i_wejscie.h5p) pozwala odtworzyć przykład. Cztery ręcznie przełączane plansze i punkty odkrywania, autorska animacja czterech klatek 1,8 s bez zapętlenia, trzy zadania z odpowiedzią zwrotną. Wersją dostępną bez animacji są rycina, tabela i opis. Nie jest wymagany import H5P; obowiązuje papierowy arkusz.

## 🧩 Stanowisko A. Dwie migawki, jeden zbiór okresowy (8 pkt)

Dostajesz 10 kart. Nie ma zmiany składu i wszystkie są obserwowane. Oznaczenie 1 oznacza widoczny znak, 0 jego brak. Nie ma zdarzeń między punktami, których tabela nie pokazuje; każde pierwsze wejście ma miejsce na końcu jednostkowego kartookresu.

| Karta | T0 | T1 | T2 | T3 |
|---|---:|---:|---:|---:|
| K1 | 1 | 1 | 0 | 0 |
| K2 | 1 | 0 | 0 | 0 |
| K3 | 0 | 1 | 0 | 1 |
| K4 | 0 | 0 | 1 | 1 |
| K5 | 0 | 0 | 0 | 1 |
| K6 | 0 | 1 | 1 | 1 |
| K7 | 0 | 0 | 0 | 0 |
| K8 | 0 | 0 | 0 | 0 |
| K9 | 0 | 0 | 0 | 0 |
| K10 | 0 | 0 | 0 | 0 |

A1. Oblicz i podpisz wszystkie cztery stany punktowe. Zapisz liczebniki, a nie wyłącznie odsetki. A2. Utwórz zbiór różnych kart, które choć raz miały znak w okresie T0–T3. Rozważ, czy K3 występuje w nim jeden czy dwa razy, i dlaczego. Podaj stan okresowy. A3. Wyodrębnij początkowy zbiór kart bez znaku; następnie wymień wszystkie pierwsze wejścia z momentami. Oblicz udział pierwszych wejść w tym zbiorze. A4. Porównaj stan punktowy T3 ze stanem okresowym oraz pierwszymi wejściami. Gdy nagłówek tabeli mówi „4 karty nowe”, czy jest on jednoznaczny bez określenia reguły początku i liczenia? Przygotuj krótką notę do redaktora. Wyraźnie odróżnij kolejne wejście K3 od pierwszego.

## ⏱️ Stanowisko B. Ten sam licznik, inny czas (6 pkt)

W nowym archiwum cztery karty początkowo bez znacznika B obserwowano przez maksymalnie trzy kartookresy. Dwa rejestry zawierają dokładnie po dwa pierwsze wejścia, ale inny sposób gromadzenia czasu. Każdy zapis w tabeli mówi, ile pełnych kartookresów rzeczywiście minęło przed pierwszym wejściem albo zakończeniem obserwacji danej karty. Nie dopisuj dodatkowych okresów po oznaczonym końcu.

| Karta | Rejestr C: czas do pierwszego wejścia/końca | Wejście C? | Rejestr D: czas do pierwszego wejścia/końca | Wejście D? |
|---|---:|---|---:|---|
| B1 | 1 | tak | 2 | tak |
| B2 | 1 | tak | 3 | tak |
| B3 | 2 | nie | 3 | nie |
| B4 | 3 | nie | 3 | nie |

B1. Policz sumy czasu obu rejestrów i odrębnie liczniki. B2. Podaj strumienie pierwszych wejść na kartookres i opisz, czy identyczne liczniki gwarantują równe ilorazy. B3. Redaktor proponuje nagłówek „50% kart otrzymało znak do końca T3” w obu rejestrach. Czy obserwacja wszystkich kart w całym przedziale jest potwierdzona? Czy wolno utożsamić prosty obserwowany udział pierwszych wejść z pełnym udziałem za T0–T3? Zapisz, jakie dodatkowe informacje byłyby potrzebne. Nie stosuj żadnej metody uzupełniania braków na podstawie domysłu.

## 🗂️ Stanowisko C. Jeden obiekt, kilka wpisów (6 pkt)

Archiwista publikuje plik zmian, lecz błędnie nazywa go tablicą liczby kart ze znakiem. Znaczenie kolumny „zdarzenie” zostało zdefiniowane przez reguły gry: NOWE oznacza pierwsze nadanie znaku w całym archiwum, WZNOWIENIE jest następnym nadaniem po przerwie, KOPIA jest dodatkowym zapisem tego samego zdarzenia, USUNIĘCIE oznacza zniknięcie znaku. Klucz zdarzenia nie jest tym samym co identyfikator karty.

| Wiersz | Karta | Moment | Zdarzenie | Klucz zdarzenia |
|---|---|---|---|---|
| w1 | Q1 | T1 | NOWE | e1 |
| w2 | Q1 | T1 | KOPIA | e1 |
| w3 | Q1 | T2 | USUNIĘCIE | e2 |
| w4 | Q1 | T3 | WZNOWIENIE | e3 |
| w5 | Q2 | T2 | NOWE | e4 |
| w6 | Q2 | T2 | KOPIA | e4 |
| w7 | Q3 | T2 | USUNIĘCIE | e5 |
| w8 | Q4 | T3 | NOWE | e6 |

C1. Oddziel liczbę wierszy od liczby odrębnych kluczy zdarzeń. C2. Policz pierwsze nadania, wszystkie różne nadania (w tym wznowienie), różne karty z nadaniami oraz różne karty występujące w pliku. Wyjaśnij, dlaczego te wartości nie są jedną liczbą. C3. Czy można z tego pliku obliczyć stan punktowy całej populacji w T3 albo stan okresowy? Wskaż jawnie, których danych brakuje: stan wyjściowy pełnego zbioru, liczba kart, kompletność rejestru zmian. Nie dodawaj Q3 do nowych nadań, bo pojawia się w pliku. Nie pomijaj Q3 w opisie tego, co wiemy z usunięcia. Formułuj zdania zgodnie z nazwami zdarzeń i zakresem pliku.

## 📨 Stanowisko D. Trzy nagłówki, trzy pytania (4 pkt)

W archiwum papierowym analizowane są dwa znaki P i Q. Pełny zamknięty zbiór ma 100 kart.

| Właściwość | P | Q |
|---|---:|---:|
| Karty ze znakiem w T0 | 40 | 10 |
| Pierwsze wejścia w przedziale T0–T1 | 8 | 20 |
| Karty ze znakiem w T1 | 42 | 22 |
| Karty ze znakiem przynajmniej raz w całym przedziale | 48 | 30 |

Symbole mogą współwystępować na kartach; nie mamy danych o ich przecięciu. Obserwacja jest pełna dla każdego znaku, a pierwsze wejścia dotyczą kart bez danego znaku w T0. Redaktor zaproponował „P częstsze niż Q”, „Q częstsze niż P” i „70% kart ma jeden z dwóch znaków”. Oceń trzy zdania. Dla pierwszych dwóch wskaż pytanie i liczby, w kontekście których mogą być prawdziwe; dla trzeciego podaj wymagane dane. Napisz uczciwy dwuzdaniowy podpis pod tabelą, bez nadinterpretacji przyczyn czy skutków.

## ✅ Oddanie i ocena

W każdym stanowisku przekaż wyliczenie, krótkie zdanie o zakresie i notę o ograniczeniach, jeżeli są konieczne. Zostaw czytelny ślad liczników, mianowników, okresów i kluczy zdarzeń. Łącznie 24 pkt według kryteriów w oddzielnym kluczu. Podpis „najczęstsze” wymaga ujawnienia pytania. Nie punktujemy jakichkolwiek prób interpretacji danych jako rzeczywistych stanów zdrowotnych.

## 🌍 Źródła i publiczne multimedia

1. CDC, [Principles of Epidemiology, Lesson 3, Section 2](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html), wydanie trzecie. Oficjalne opracowanie odróżniające miary punktowe, okresowe i nowych zdarzeń.
2. CDC, [Describing Epidemiologic Data, Field Epidemiology Manual](https://www.cdc.gov/field-epi-manual/php/chapters/describing-epi-data.html), dostęp 26.12.2026. Znaczenie definicji zdarzenia, populacji i czasu.
3. Bonita, Beaglehole, Kjellström, WHO, [Basic epidemiology, 2nd edition](https://iris.who.int/bitstream/handle/10665/43541/9241547073_eng.pdf#page=31), 2006. Podstawy miar epidemiologicznych.

| Link publiczny | Autor, data, język/region | Cel dydaktyczny i warunki |
|---|---|---|
| [Distribution of Disease in Populations](https://www.youtube.com/watch?v=rMIWD2lz5rU) | Mary McQuilkin, materiał kursu University of Alaska, 15.05.2024, EN/USA | Rozróżnienie stanów i przepływów, tylko link, licencja niepotwierdzona. |
| [Basic statistical methods and their application and the measurement of disease frequency](https://www.youtube.com/watch?v=Nx2HHa3PT1k) | NPTEL-NOC IITM, 11.05.2023, EN/Indie | Różnica udziału i ilorazu czasu; tylko link, licencja niepotwierdzona. |
| [Incidence and Prevalence](https://www.youtube.com/watch?v=Vs_1ltqmsLc) | USMLE pass, 06.02.2021, EN/serwis międzynarodowy | Materiał pomocniczy, nie źródło rozstrzygające; tylko link, licencja niepotwierdzona. |

Zweryfikowano metadane publiczne 26.12.2026, nie odtwarzano materiałów. Dostęp i licencję należy sprawdzić przed ewentualnym użyciem innym niż odsyłacz. Nie kopiujemy filmów, dźwięku, zdjęć ani istniejących rycin. Wszystkie pytania i grafiki są autorskie i odnoszą się do fikcyjnej gry. Materiał do niezależnej recenzji dydaktycznej; bez importu Moodle.
