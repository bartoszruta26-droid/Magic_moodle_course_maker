# 5.7. Praktyka formująca — stała różnica, stały iloraz i tło

> Materiał dodatkowy do samodzielnej pracy, nieoceniany. Związany z rozumieniem opisów liczbowych w temacie rezonansu magnetycznego i medycyny nuklearnej. Wszystkie wartości są wymyślonym zapisem symboli w tabelach papierowych. Nie odpowiadają żadnej substancji, promieniowaniu, radioizotopowi, aktywności, dawce, wartości obrazowej ani wynikowi osoby. Nie należy przeprowadzać pomiaru, odtwarzać doświadczenia, ustawiać aparatury, wyznaczać czasu rzeczywistej czynności lub dokonywać obliczeń klinicznych. Ćwiczenie dotyczy matematycznych własności ciągów znaków, a nie fizycznego modelu konkretnego badania.

## 🎯 Odróżnij dwie reguły zmiany liczby

W opisie zjawisk zmieniających się wraz z czasem można spotkać różne modele. Podręczniki OpenStax [1,2] omawiają funkcje wykładnicze i rozróżnienie między zmianą o stałą wartość a zmianą proporcjonalną do aktualnej wielkości. W tym ćwiczeniu posługujemy się jedynie czysto umownym ciągiem liczby znaków w każdej kolejnej wersji obrazka. Wersje ponumerowano całkowitymi indeksami 0,1,2,3. Numery nie oznaczają minut, sekund ani okien rzeczywistej akwizycji. Umowny współczynnik jest zadany wprost i nie stanowi właściwości biologicznej, działania urządzenia ani parametru radiologicznego.

Uczymy się rozpoznawać:
- spadek o stałą liczbę znaków i spadek o stały ułamek aktualnej liczby;
- tę samą względną zmianę różnych wartości początkowych;
- sumę zmiennej części i stałego tła na kartce;
- różnicę między założoną regułą a końcowymi liczbami, które mogą być zgodne z więcej niż jedną regułą;
- związek między hipotetyczną częścią modelu a całkowitym widocznym zapisem.

Nie będziemy wnioskować o czasie rozpadu rzeczywistego materiału, nastawach urządzeń, stanie pacjenta ani o skuteczności czegokolwiek. Wykresy są służącą nauce reprezentacją liczbową. Matematyczna możliwość odtworzenia ciągu nie potwierdza, że odpowiada on rzeczywistemu procesowi.

![Autorska infografika: stała różnica kontra stały iloraz, fikcyjne liczby znaków](5_7_praktyka_roznica_iloraz_tlo.svg)

```mermaid
flowchart TD
A["Liczba symboli w wersji n"] --> B["Odejmij stałą liczbę"]
A --> C["Pomnóż przez stały ułamek"]
B --> D["Porównaj różnice kolejnych wierszy"]
C --> E["Porównaj ilorazy kolejnych wierszy"]
A --> F["Oddziel dodany stały składnik"]
F --> E
```

Alternatywa: obie reguły mogą zaczynać się od tej samej liczby. Pierwsza zachowuje stałą różnicę, druga stały iloraz, gdy mianowniki są niezerowe. Stały dodatek do każdej liczby nie wpływa na różnice kolejnych wartości, lecz może zmienić ich ilorazy. Każde obliczenie dotyczy zdefiniowanej kartki, nie rzeczywistego pomiaru.

## Rozwiązany przykład — ta sama pierwsza zmiana

Ciąg L zaczyna się od 64 znaków i w każdej kolejnej wersji odejmuje 32. Ciąg G również zaczyna się od 64, lecz w każdej wersji pozostaje połowa poprzedniej liczby. Reguła L opisana jest tylko do wersji 2, w której liczba wynosi zero. Nie zakładamy ujemnej liczby znaków; dalszych wersji L nie podano.

| Wersja | L, stała różnica | G, stały iloraz |
|---|---:|---:|
| 0 | 64 | 64 |
| 1 | 32 | 32 |
| 2 | 0 | 16 |
| 3 | nie zdefiniowano | 8 |

Pierwsze dwa wiersze mają te same liczby, jednak reguły są różne. L: różnica −32 w każdym z dwóch zdefiniowanych przejść. G: iloraz 1/2 w każdym przejściu, różnice −32, −16 i −8. W G kolejne bezwzględne ubytki maleją. Nie odejmujemy wciąż połowy początkowych 64, lecz połowę aktualnej wartości. 

Wnioskujemy wyłącznie na podstawie reguł umownych wpisanych do zadania. Gdyby widoczne były tylko wersje 0 i 1, nie dałoby się odróżnić tych dwóch reguł. Rysowanie dalszych wartości wymaga dodatkowego założenia; nie jest to obserwacja kolejnych wersji. Na wykresie warto zapisać osobno znane punkty i modelowe uzupełnienia. W tym przykładzie wersje są papierowymi kartkami, nie punktami rzeczywistego badania.

## 🧩 Sześć stacji papierowych

Przy każdej stacji przygotuj tabelę wersji, liczby symboli, różnicy względem poprzedniej wersji i ilorazu względem poprzedniej wersji. Iloraz oznaczaj tylko wtedy, gdy poprzednia liczba jest znana i nie jest zerem. Nie wprowadzaj jednostek fizycznych, rzeczywistych danych, materiałów lub wydarzeń klinicznych. Własne liczby w dodatkowych wariantach mają być jawnie oznaczone jako hipotetyczne.

### A — stały ubytek i stały ułamek

Dwie serie papierowe A1 i A2 rozpoczynają się od 80 znaków. W A1 odejmujemy 20 w każdym z trzech kolejnych przejść. W A2 zachowujemy 3/4 poprzedniej wartości w każdym przejściu. Liczby ułamkowe oznaczają umowne punkty w tabeli, a nie fizyczne części rzeczywistego obiektu.

1. Wylicz wersje 0–3 obu serii, podaj różnice i ilorazy.
2. Porównaj pierwsze przejście. Wskaż, kiedy serie zaczynają się różnić.
3. Dla każdej serii policz, jaka część początkowej wartości pozostała w wersji 3.
4. Wytłumacz, dlaczego identyczna początkowa różnica bezwzględna nie oznacza tego samego modelu. Zapisz opis obu serii bez wskazywania, jak powstawałyby w rzeczywistym świecie.

### B — różne początki, wspólne udziały

Seria B1 zaczyna się od 48 punktów, B2 od 96. W obu każda kolejna wersja zachowuje połowę poprzedniej wartości. Wersje ponumerowano od 0 do 3. Jeden autor zapisuje, że serie są różne, ponieważ pierwsza traci 24, druga 48. Drugi uważa, że są identyczne, ponieważ obie mają ubytek połowy.

1. Oblicz wszystkie liczby i różnice.
2. W każdym wierszu wyznacz udział aktualnej wartości w początkowej wartości tej samej serii.
3. Porównaj udziały, a następnie bezwzględne wartości i różnice.
4. Opracuj precyzyjny podpis do dwóch wykresów: jeden przedstawia liczby, drugi udziały. Wskaż, które zdanie autora można utrzymać po doprecyzowaniu wielkości.

### C — stały dodatek zmienia ilorazy

Fikcyjna karta C ma serię zmienną 32,16,8,4. Do każdej jej wartości redaktor dodaje umownie 8 punktów z osobnego, stałego wiersza. W nowej tabeli widzimy wyłącznie sumę obu części.

1. Wylicz widoczne sumy w czterech wersjach.
2. Oblicz kolejne różnice dla części zmiennej i dla sumy.
3. Oblicz kolejne ilorazy dla części zmiennej i dla sumy. Wskaż, czy dodanie stałego wiersza pozostawiło ilorazy niezmienione.
4. Przywróć część zmienną z widocznej sumy przy założeniu, że znasz dodatek 8. Wyjaśnij, dlaczego to działanie jest uzasadnione w kartce C, a nie na podstawie dowolnych rzeczywistych danych.

### D — łańcuch dwóch mnożników

Na papierze mamy serię D1 z wartością początkową 80. Pierwsze przejście zachowuje 1/2 liczby, drugie 1/4. W serii D2 kolejność tych dwóch zadanych mnożników jest odwrotna. Na obu arkuszach widnieją pełne trzy wartości.

1. Wylicz wersje 0–2 i porównaj wartości po pierwszym przejściu oraz końcowe.
2. Dla obu sekwencji wylicz udział końcowy w początkowym i iloczyn dwóch mnożników.
3. Wymyśl jeszcze jeden umowny ciąg zachowujący te same dwie wartości krańcowe, lecz inną wartość pośrednią. Nie zakładaj teoretycznej reguły, która nie wynika z opisu.
4. Napisz, dlaczego ten sam początek i koniec nie oznaczają takiej samej historii zmian. Nie nazywaj mnożników parametrami procesów biologicznych.

### E — ta sama suma, inny rozkład na składowe

W archiwum E zapisano wartości całkowite 28,16,10. W opisie nie podano rozdzielenia na część zmienną i stałą. Ktoś proponuje, że część zmienna wynosiła 24,12,6, a stały dodatek 4. Inny autor proponuje część 20,8,2 i dodatek 8.

1. Odtwórz sumy w obu hipotetycznych wersjach i sprawdź ich zgodność z E.
2. Wylicz ilorazy w każdej hipotetycznej części zmiennej.
3. Oceń, czy obydwa rozkłady spełniają dodatkowe wymaganie „stały iloraz części zmiennej”. 
4. Wskaż, jakie znaczenie ma dodatkowe wymaganie dla wyboru wariantu. Nie traktuj go jako potwierdzonej właściwości rzeczywistego procesu. Zapisz, dlaczego same sumy nie ustalają składowych.

### F — porównanie czterech opisów katalogu

Model F1: 120,60,30,15. Model F2: 100,70,40,10. Model F3: 120,60, wartość nieznana, 15. Model F4: 120,60,30,15 oraz jawnie osobny składnik stały 10 niewliczony w te liczby. Autor katalogu łączy wszystkie serie na jednym wykresie, bez opisania, które liczby są częścią sumy i które są nieznane.

1. Oblicz różnice i ilorazy F1 i F2. Wskaż, jaki wzorzec każda seria spełnia w podanym zakresie.
2. W F3 podaj dwa warunkowe uzupełnienia brakującego wiersza. Jedno niech daje stały iloraz w całej serii, drugie nie. 
3. Oblicz sumy F4, jeżeli do każdej wartości doliczymy stały składnik. Porównaj ich ilorazy z F1.
4. Napisz cztery osobne podpisy, z informacją o znanym zakresie, założeniach i brakach. Zakończ zdaniem, że żadna z serii nie opisuje rzeczywistego badania, obrazu medycznego ani skutku biologicznego.

## 🔄 Materiały

[Klucz i samoocena](5_7_praktyka_roznica_iloraz_tlo_klucz.md) • [12 pytań samosprawdzenia](5_7_praktyka_roznica_iloraz_tlo_samosprawdzenie.md) • [Animowana mapa H5P](../h5p/5_7_praktyka_roznica_iloraz_tlo.h5p).

Pakiet ma cztery punkty, cztery fazy odsłaniania oraz trzy pytania z feedbackiem. Własna animacja bez dźwięku przedstawia wyłącznie umowne karty. Alternatywa tekstowa: przykład L i G powyżej, wraz z różnicami i ilorazami. H5P sprawdzono statycznie, bez importu ani testu renderowania Moodle.

## Źródła i materiały uzupełniające

1. [OpenStax: Exponential and Logarithmic Models](https://openstax.org/books/precalculus-2e/pages/4-7-exponential-and-logarithmic-models) — matematyczne pojęcie zmian proporcjonalnych, EN.
2. [OpenStax: Exponential Growth and Decay](https://openstax.org/books/calculus-volume-1/pages/6-8-exponential-growth-and-decay) — ogólna charakterystyka funkcji wykładniczych, EN. Nie wykorzystujemy aplikacji fizycznych ani biologicznych.

| Publiczny film | Autor, data, język | Pytanie |
|---|---|---|
| [Half-life, exponential decay](https://www.youtube.com/watch?v=3i0HbexKutc) | Math by Daniel Jung, Niemcy, ok. 2016, język nagrania niepotwierdzony | Czym różni się stały ułamek od stałej różnicy? |
| [Exponential Growth and Decay (Precalculus)](https://www.youtube.com/watch?v=rO-C48LY2KY) | wykład College Algebra 66, EN, ok. 2020, dokładny autor i region niepotwierdzone | Która wielkość jest zachowana w prostej regule wykładniczej? |
| [Matemáticas clase 12 – La función exponencial](https://www.youtube.com/watch?v=czX6-hdhRtk) | Andrés Galvis, Ingenia UdeA, Universidad de Antioquia, Kolumbia, ES, 25.08.2015 | Jak opisywać kształt wykresu? |

Metadane i opisy sprawdzono 27.12.2026, nie pełne odtworzenie i nie licencje. Nie pobieramy ani nie kopiujemy grafik, filmów, muzyki i napisów. Linki dotyczą pojęć matematycznych, a nie wskazówek dotyczących rzeczywistych pomiarów. Autorskie materiały wymagają przeglądu merytorycznego przed wykorzystaniem szkoleniowym.
