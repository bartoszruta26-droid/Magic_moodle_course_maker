# 6.1. Zadanie oceniane: zgodność metod a trafność diagnostyczna

**Moduł 6 — diagnostyka różnicowa.** Powiązanie z lekcją 6.1, punkty 9.2–9.4 (miary oceny badań), 12.2 (ograniczenia analityczne), 18 (dokumentacja). Czas orientacyjny 50–65 minut. Oddaj obliczenia z uzasadnieniem i krótką notatkę, nie sam komplet liczb.

## 🎯 Cele i zakres

Uczestnik odróżnia porównanie wyniku testu z odpowiednim standardem odniesienia od porównania dwóch metod bez ustalenia stanu badanego. Rozpoznaje liczniki i mianowniki miar, wyjaśnia wpływ odwrócenia ról metod, identyfikuje nieuprawnione twierdzenie o rozpoznaniu i dokumentuje zakres niepewności.

Materiał jest fikcyjny. H oznacza abstrakcyjny stan hormonalny umownych kart. Znaki plus i minus wyrażają kategorie w symulacji, bez stężenia, jednostki klinicznej ani progu stosowanego u ludzi. Nie używamy rzeczywistych próbek, zdjęć, historii chorób, sprzętu ani testów dynamicznych. Nie dobieramy pacjentom badań i nie ustalamy rozpoznania ani leczenia. Analiza służy wyłącznie nauce oceny publikacji i jakości informacji.

## 🧠 Wprowadzenie teoretyczne

Przy ocenie doniesienia o nowej metodzie oznaczania hormonów najpierw ustal, jakie pytanie postawiono. Czy metoda T odtwarza klasyfikację odpowiedniego standardu odniesienia R? Czy raczej T daje podobne wyniki jak wcześniej używana metoda K? Te pytania mogą prowadzić do identycznej tabeli liczbowej, lecz nie mają identycznego znaczenia.

Standard odniesienia nie musi być metodą doskonałą; jego rola wymaga uzasadnienia uwzględniającego docelowy stan, populację, sposób klasyfikacji i ograniczenia. Druga metoda może mierzyć ten sam parametr, korzystać z podobnego sygnału albo podlegać wspólnemu błędowi. Sam fakt, że istniała wcześniej lub jest często stosowana, nie ustanawia jej standardem rozpoznania. Zgodność z komparatorem bywa przydatna przy porównaniu metod, ale bez ustalenia rzeczywistego stanu nie reprezentuje czułości i swoistości diagnostycznej.

Dla tabeli o czterech komórkach oznacz wiersze jako wynik metody T, kolumny jako klasyfikację R lub K. Komórka a oznacza T+ i R/K+, b oznacza T+ i R/K−, c oznacza T− i R/K+, d oznacza T− i R/K−. W przypadku uzasadnionego R, czułość to a/(a+c), swoistość to d/(b+d). Dodatnia i ujemna wartość predykcyjna mają inne mianowniki: a/(a+b) oraz d/(c+d). Nie mieszaj ich nawet jeśli liczby wydają się bliskie.

W wariancie bez standardu R można policzyć zgodność dodatnią T względem K: a/(a+c), oraz zgodność ujemną: d/(b+d). Nazwy są tu opisowe i kierunkowe. Nie oznaczają ustalonego udziału prawdziwych stanów H. Po zmianie ról metod mianowniki stają się a+b i c+d. Zgodność ogólna wynosi (a+d)/n i pozostaje taka sama po zmianie ról. Może wyglądać imponująco pomimo słabej zgodności dodatniej, jeśli większość kart ma kategorię ujemną. Z tego powodu sama zgodność ogólna nie jest dostatecznym opisem.

```mermaid
flowchart TD
A["Zdefiniuj cel porównania"] --> B{"Czy druga metoda jest uzasadnionym standardem odniesienia?"}
B -->|Tak| C["Tabela test kontra stan według standardu"]
B -->|Nie| D["Tabela zgodności dwóch metod"]
C --> E["Czułość i swoistość z właściwym mianownikiem"]
D --> F["Zgodność dodatnia i ujemna względem komparatora"]
E --> G["Zapisz zakres, braki i ograniczenia"]
F --> G
```

**Alternatywa tekstowa:** najpierw ustal przedmiot porównania. Jeżeli istnieje uzasadniony standard odniesienia, odczytaj klasyfikację stanu względem niego. Jeżeli drugi test jest jedynie komparatorem, opisz zgodność obu metod. W obu wariantach podaj mianowniki, sposób selekcji i ograniczenia; nie nazywaj zgodności trafnością.

## 🧮 Przykład rozwiązany krok po kroku

W symulacji P jest 100 kart. T i K wydają kategorie dodatnie lub ujemne dla każdej karty. Nie ma informacji o stanie H.

| | K+ | K− | Razem |
|---|---:|---:|---:|
| T+ | 18 | 12 | 30 |
| T− | 2 | 68 | 70 |
| Razem | 20 | 80 | 100 |

1. Sprawdź marginesy: 18+12+2+68 daje 100. Ustal kierunek: T oceniasz względem K.
2. Zgodność dodatnia: 18/20 = 90%. Zgodność ujemna: 68/80 = 85%. Są to udziały zgodnych kart w dwóch odmiennych grupach określonych przez K.
3. Zgodność ogólna: (18+68)/100 = 86%. To inne pytanie niż dwa poprzednie.
4. Odwróć kierunek. Dla K względem T zgodność dodatnia wynosi 18/30 = 60%, ujemna 68/70 ≈ 97,1%. Ogólna pozostaje 86%.
5. Przeczytaj wniosek: T i K wydają podobne kategorie w 86% kart; bez niezależnej klasyfikacji stanu H nie znamy trafności rozpoznawania H przez którąkolwiek metodę.

W wyimaginowanej wersji P-R te same liczby opisują T wobec prawidłowo uzasadnionego R. Wówczas 90% i 85% nazywamy oszacowaniami czułości i swoistości względem R, a 60% i 97,1% wartościami predykcyjnymi w konkretnej próbie. Tabela nie zmieniła się; zmieniła się podstawa poznawcza klasyfikacji. W żadnym z wariantów nie przedstawiamy liczb jako parametrów rzeczywistych testów hormonalnych.

## ✍️ Część oceniana

### A. Odczyt raportu metod porównawczych (2 pkt)

Na 200 kompletnych, sparowanych kartach modelu Q metoda T i metoda K, której statusu referencyjnego nie uzasadniono, wydały poniższe kategorie. Każda karta pojawia się dokładnie raz. Nie ma niezależnej klasyfikacji H.

| | K+ | K− | Razem |
|---|---:|---:|---:|
| T+ | 36 | 4 | 40 |
| T− | 24 | 136 | 160 |
| Razem | 60 | 140 | 200 |

Oblicz zgodność dodatnią i ujemną T względem K oraz zgodność ogólną. Zapisz oddzielnie każdy licznik i mianownik. Następnie przeczytaj zdanie autora fikcyjnego raportu: „T rozpoznaje 60% stanów H”. Wyjaśnij dokładnie, dlaczego na podstawie tych danych zdanie jest nieuprawnione, i zastąp je poprawnym zdaniem.

### B. Zmień perspektywę i opisz mianownik (2 pkt)

Oblicz dodatnią i ujemną zgodność K względem T na tej samej tabeli. Czy zmiana kierunku oznacza, że metoda K zmieniła swoje działanie między pomiarami? Wyjaśnij na podstawie kart. Porównaj zgodność ogólną przed zmianą kierunku i po niej, uwzględniając liczbę zgodnych par.

### C. Dwie zgodne metody, odmienna trafność (2 pkt)

W modelu S istnieje 40 kart. Metody U i V są ze sobą całkowicie zgodne: na czterech kartach obie są dodatnie, na 36 obie ujemne. Wyłącznie dla potrzeb symulacji prowadzący udostępnia dwa hipotetyczne zestawy referencyjne o rozłącznych założeniach:

- S1: H obecny na czterech kartach dodatnich U/V, nieobecny na pozostałych 36;
- S2: H obecny na ośmiu kartach ujemnych U/V, nieobecny na pozostałych 32, w tym wszystkich czterech dodatnich.

Oblicz czułość i swoistość U wobec R w S1 i S2. Porównaj zgodność U z V. Wyjaśnij, dlaczego nie wolno wnioskować, że S1 jest prawdziwszy wyłącznie na podstawie zgodności U z V. Nie próbuj oszacować prawdopodobieństwa obu zestawów, gdy nie przekazano takich danych.

### D. Notatka do oceny publikacji (2 pkt)

Fikcyjny abstrakt informuje o 95% zgodności metod oznaczania sygnału hormonalnego w 100 kompletach, ale nie opisuje rozkładu czterech komórek, standardu odniesienia ani wykluczonych kart. Napisz notatkę 90–140 słów:

- co można powiedzieć o zgodności i czego nie ustalono;
- jakie trzy informacje o projekcie lub mianownikach potrzebne są do dalszej oceny;
- jak wyjaśnisz koledze różnicę między dodatnim wynikiem oznaczenia, zgodnością metod oraz rozpoznaniem;
- zastrzeżenie, że nie wydajesz rekomendacji wykonywania badań ani decyzji dotyczącej leczenia.

## 📋 Forma i samoocena

Oddaj obliczenia bez nadmiarowego zaokrąglania, wartości procentowe do jednego miejsca, kiedy to konieczne. Dla modułu D tekst ma być zrozumiały bez tabeli. Dopuszczalna jest odpowiedź zapisana liniowo, bez kolorów. Przed przekazaniem pracy sprawdź, czy każda miara ma wskazany kierunek porównania i czy każde twierdzenie o stanie H powołuje się na odpowiednią podstawę. Raz jeszcze oddziel brak informacji od informacji negatywnej. Rubryka i rozwiązania pozostają w oddzielnym pliku dla prowadzącego. Bank 12 pytań służy utrwaleniu, nie zastępuje otwartego rozumowania.

## 🔎 Źródła i materiały uzupełniające

- [FDA, Statistical Guidance on Reporting Results from Studies Evaluating Diagnostic Tests](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda), USA, angielski, 2007. Dokument metodyczny rozdziela porównania ze standardem i bez standardu; nie jest polską instrukcją kliniczną.
- [Bossuyt i wsp., STARD 2015](https://www.bmj.com/content/351/bmj.h5527), publikacja międzynarodowa, angielski, 2015. Uzasadnia sprawdzanie transparentności raportu i doboru standardu. [EQUATOR — lista kontrolna](https://equator-network.org/reporting-guidelines/stard/stard-checklist.html) pomocna w części D.
- [Cochrane Deutschland, Lunch & Learn: Systematic Reviews of Diagnostic Test Accuracy](https://www.cochrane.de/lunch-learn-systematic-reviews-diagnostic-test-accuracy-handouts), niemiecka instytucja, strona i materiały po angielsku; seminarium z materiałami i linkiem do nagrania.
- [Cochrane — Comparing test accuracy, webinar kwiecień 2021](https://www.cochrane.org/pl/events/comparing-test-accuracy-pairwise-network-meta-analysis-tests), polska wersja serwisu z anglojęzycznym opisem, slajdy i nagrania; porównywanie testów wymaga zdefiniowanego celu i projektu.
- [Cochrane — What is a diagnostic test accuracy review?](https://www.youtube.com/watch?v=a0x2h6o3fxc), kanał edukacyjny, angielski, około 2020, animacja przybliżająca pojęcie przeglądu trafności diagnostycznej.
- [Cochrane, zasoby DTA w chińskiej wersji serwisu](https://www.cochrane.org/zh-hans/learn/courses-and-resources/cochrane-methodology/diagnostic-test-accuracy-dta-reviews), materiały anglojęzyczne (serwis oznacza brak tłumaczenia); slajdy i wykłady o metodologii, nie zalecenia kliniczne.

Linki i opisy zweryfikowano 25.12.2026 w dostępnych wynikach i dokumentacji; nagrań nie odtwarzano. Materiały multimedialne stanowią uzupełnienie, a nie dowód kliniczny. Nie potwierdzono tematycznie równoważnych materiałów rosyjskojęzycznych, czeskich i słowackich w tym przebiegu, dlatego nie wpisano niepewnych adresów.
