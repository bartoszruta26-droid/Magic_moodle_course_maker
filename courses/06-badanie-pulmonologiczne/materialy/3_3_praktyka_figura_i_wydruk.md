# 3.3. Praktyka formująca — wielkość widoczna a wielkość figury

> Materiał dodatkowy, nieoceniany, do samodzielnej pracy z tematem oglądania. Wszystkie dane oznaczają prostokąty, znaki i fikcyjne wydruki geometryczne. Nie opisują klatki piersiowej ani żadnej osoby, nie są zdjęciami medycznymi, instrukcją oglądania człowieka, fotografowania, pomiaru, diagnozy lub oceny klinicznej. Pracujemy na kartce, na której wszystkie informacje zostały już podane. Nie używamy aparatu, urządzeń, realnych osób ani danych zdrowotnych.

## 🎯 Dlaczego sam wygląd to nie wielkość?

W rysunku technicznym odróżnia się widok od wymiarów przedstawianego obiektu. Materiały MIT OpenCourseWare dotyczące rysunku technicznego [1] objaśniają, dlaczego na rysunku przedstawiającym obiekt przestrzenny nie każda widoczna linia odpowiada jego pełnemu wymiarowi. Materiał California State University Sacramento [2] wskazuje, że w przedstawieniu perspektywicznym wygląd obiektu zależy od jego położenia wobec obserwatora. Z tych pojęć wybieramy bezpieczną umiejętność dydaktyczną: odróżnianie własności obrazu od własności modelowego obiektu.

W poniższych ćwiczeniach nie odtwarzamy działania kamery ani nie określamy parametrów widzenia. Współczynniki umownego przerysowania są podane wprost na kartach jako proste liczby. Mają tylko pokazać, że z tego samego wymiaru figury mogą powstawać różne wymiary zapisu, oraz że dwa identyczne wydruki nie muszą przedstawiać identycznych oryginałów. 

Po ćwiczeniu potrafisz:
- odróżnić szerokość i wysokość na wydruku od tych samych wielkości na źródłowym rysunku;
- użyć jawnie podanego wspólnego współczynnika przerysowania do objaśnienia zależności między rozmiarami;
- rozpoznać, kiedy skale dwóch figur albo dwóch osi różnią się;
- oddzielić współczynnik długości od współczynnika pola;
- wskazać, których danych nie można odtworzyć po przycięciu albo przy braku skali.

![Autorska infografika: dwa źródłowe prostokąty, dwa różne przerysowania i rozmiar wydruku](3_3_praktyka_figura_i_wydruk.svg)

```mermaid
flowchart TD
A["Figury źródłowe"] --> B["Umowne przerysowanie"]
B --> C["Wymiary wydruku"]
A --> D["Wymiary źródła"]
C --> E["Porównanie widocznych wielkości"]
D --> F["Porównanie źródła"]
B --> G["Sprawdź zakres informacji o skali"]
G --> F
```

Alternatywa tekstowa: figura źródłowa może zostać przerysowana w różnych skalach. Wymiary widoczne na wydruku porównujemy bezpośrednio tylko jako wymiary wydruku. Porównanie źródła wymaga informacji o skali, jej zakresie i o ewentualnym ucięciu fragmentu. Brak takich danych zostawiamy jawnie jako niewiadomą.

## Rozwiązany przykład — większy wydruk mniejszej figury

Na kartce źródłowej istnieją dwa prostokąty: A szerokości 4 i wysokości 2 kratki, B szerokości 6 i wysokości 3 kratki. Pracownia ilustracji stworzyła dwa osobne rysunki: A przerysowała w skali 2 jednostki wydruku na kratkę oryginału, B w skali 1 jednostka na kratkę. Są to umowne zasady przekształcenia znane z opisu, nie wyznaczane za pomocą urządzenia.

| Figura | Wymiary źródłowe | Skala | Wymiary wydruku |
|---|---|---|---|
| A | 4 × 2 | 2 | 8 × 4 |
| B | 6 × 3 | 1 | 6 × 3 |

Na wydruku A jest szersza i wyższa. W źródle oba wymiary A są mniejsze. Różnica nie jest sprzecznością: mówimy o dwóch różnych przestrzeniach i zastosowano dwa różne współczynniki. W źródle A ma pole 8, B 18 kratek kwadratowych. Na wydrukach pola wynoszą odpowiednio 32 i 18 umownych jednostek kwadratowych. Pole A uległo w przerysowaniu czterokrotnemu zwiększeniu, mimo że każdy z dwóch wymiarów zwiększono dwukrotnie. Stosunek szerokości do wysokości pozostaje 2 dla obu figur, zarówno w źródle, jak i na wydrukach, ponieważ w tym przykładzie każdą figurę przerysowano z zachowaniem wspólnej skali jej dwóch osi.

Przydatny komentarz do katalogu: „A jest większa w dostarczonym wydruku, lecz mniejsza w znanym rysunku źródłowym”. Wyjaśnienie nie wymaga informacji o zachowaniu człowieka ani o przyczynach zmiany rzeczywistej budowy. Jest to zadanie o przejściu między dwiema matematycznymi reprezentacjami.

## 🧩 Sześć stacji papierowych

W każdej stacji przygotuj tabelę zawierającą osobno wymiary źródła, współczynniki przerysowania oraz wymiary widoku. Jeśli którejś wartości nie podano i nie można jej odtworzyć, zapisz to w sposób jawny. Zapisuj obok liczb, czy dotyczą kratki źródła czy jednostki wydruku. Nie wprowadzaj centymetrów, wymiarów człowieka, progów, obrazów medycznych ani urządzeń. Wszystkie działania służą wyłącznie czytaniu zadanych modeli.

### A — wspólna skala i zachowane proporcje

Dwie figury A1 i A2 są prostokątami o wymiarach odpowiednio 3 × 2 i 6 × 4 kratek. Obie przerysowano ze współczynnikiem 3 w każdej osi. Po przerysowaniu ktoś powtarza dwukrotnie, że większa figura „urosła trzykrotnie”. Nie zaznacza jednak, czy mówi o szerokości, wysokości czy polu.

1. Oblicz wymiary i pola figur źródłowych oraz widoków.
2. Porównaj stosunek szerokości A2 do A1 w źródle i na widoku.
3. Porównaj pole A2 do A1 w obu reprezentacjach. Zapisz osobno współczynnik zmiany pola wynikający ze zmiany reprezentacji.
4. Przeformułuj nieprecyzyjne zdanie o trzykrotnym wzroście. Zamiast przypisywać zmianę samemu obiektowi, wskaż wielkość i sposób, w jaki zmienia się zapis.

### B — różne współczynniki, odwrócone uporządkowanie

Na źródłowym rysunku B1 ma szerokość 2 i wysokość 5, B2 szerokość 4 i wysokość 6. B1 przerysowano ze współczynnikiem 3, B2 ze współczynnikiem 1. Oba współczynniki dotyczą jednakowo poziomu i pionu.

1. Wylicz szerokości, wysokości i pola obu widoków.
2. Porównaj, która figura jest większa pod względem szerokości w źródle i na widoku.
3. Sprawdź stosunki szerokości do wysokości wszystkich czterech prostokątów. Czy zmiana uporządkowania szerokości między figurami oznacza zmianę proporcji każdej figury?
4. Rozważ trzeci hipotetyczny wydruk B2 ze współczynnikiem 2. Zapisz, dlaczego zmieniony wygląd nie daje informacji o zmianie pierwotnego rysunku.

### C — podobny wygląd nie daje tej samej tożsamości

Dwa otrzymane widoki C1 i C2 mają wymiary 12 × 6 jednostek wydruku. Z karty C1 wiemy, że jego współczynnik to 2. W C2 współczynnika nie podano. Oba wydruki są kompletne, nieprzycięte i rysowane proporcjonalnie, lecz nie mamy pewności, czy powstały z tego samego oryginału.

1. Odtwórz wymiary źródła C1.
2. Podaj dwa możliwe, całkowitoliczbowe wymiary źródła C2 wraz z różnymi współczynnikami, które dałyby 12 × 6.
3. Zapisz, która własność C2 jest znana mimo braku skali, a której nie można odtworzyć jednoznacznie.
4. Zaproponuj krótką etykietę katalogową. Nie używaj określenia „identyczne obiekty”, jeśli jedyną podstawą jest zgodność wymiarów dwóch wydruków.

### D — skala zależna od osi

Oryginał D ma dwa prostokąty P o wymiarach 6 × 2 i Q o wymiarach 2 × 6. Ich pola są równe. Pierwszy widok przerysowuje wszystkie poziome długości dwukrotnie, pionowe bez zmiany. Drugi widok przerysowuje obie osie dwukrotnie. Pierwotne figury się nie zmieniają.

1. Oblicz rozmiary i pola P oraz Q w obu widokach.
2. Porównaj ich stosunki szerokości do wysokości w źródle i w nowych widokach.
3. Na pierwszym widoku przywróć oddzielnie skalę poziomą i pionową. Co się stanie, jeśli spróbujesz zamiast tego podzielić obie osie przez 2?
4. Uzasadnij, dlaczego wspólny współczynnik dwóch osi należy odróżnić od osobnych współczynników. Nie opisuj sposobu ustawiania prawdziwych urządzeń.

### E — pełna figura czy przycięty widok?

Na dostarczonej planszy E widać prostokąt o szerokości 5 i wysokości 3 jednostki wydruku. Lewa, górna i dolna krawędź są oznaczone jako oryginalny kontur, prawa krawędź styka się z granicą wydruku i nie ma oznaczenia konturu. Umowna skala wynosi 1. Dokument nie mówi, czy oryginalna prawa krawędź znajduje się dokładnie przy granicy, czy poza ramką.

1. Zapisz rozmiar widocznej części. Wskaż, której wielkości pełnego oryginału nie można ustalić.
2. Narysuj dwa hipotetyczne pełne prostokąty zgodne z opisem: jeden o szerokości 5, drugi o szerokości 8.
3. Oblicz pola tych hipotetycznych źródeł i pole widocznej części. Wytłumacz, czemu nie należy na podstawie przyciętej planszy wpisywać jednej pewnej wielkości źródła.
4. Zaproponuj tekstową etykietę, która odróżnia krawędź obiektu od granicy ramki. Nie wnioskuj o faktycznym istnieniu konturu poza widokiem; podaj wyłącznie warunkowe możliwości.

### F — porównanie czterech opisów

W katalogu są cztery rekordy pełnych prostokątów. F0: źródło 4 × 3, wydruk w skali 1. F1: ta sama figura przerysowana ze wspólnym współczynnikiem 2. F2: ta sama figura przerysowana ze współczynnikiem poziomym 2 i pionowym 1. F3: inna figura źródłowa 8 × 3, wydruk w skali 1. 

1. Wylicz widoczne rozmiary, pola i stosunki szerokości do wysokości każdego wydruku.
2. Porównaj F2 i F3: co jest zgodne w widoku, lecz różne w źródle?
3. Przygotuj krótkie podsumowanie, w którym nazwiesz transformację oraz wskażesz osobno, czy źródło jest to samo i czy widok jest taki sam.
4. Zakończ zdaniem o granicach tych danych: katalog prostokątów nie opisuje anatomii, funkcjonowania, zdrowia, zmiany klinicznej lub jakiegokolwiek pomiaru osoby.

## 🔄 Materiały

[Klucz i samoocena](3_3_praktyka_figura_i_wydruk_klucz.md) • [12 pytań samosprawdzenia](3_3_praktyka_figura_i_wydruk_samosprawdzenie.md) • [Animowana mapa H5P](../h5p/3_3_praktyka_figura_i_wydruk.h5p).

Pakiet ma cztery punkty, cztery fazy odsłaniania oraz trzy pytania z feedbackiem. Własne obrazy i GIF bez dźwięku przedstawiają wyłącznie prostokąty geometryczne. Alternatywa tekstowa to przykład A 4 × 2, B 6 × 3, skale 2 i 1, wydruki 8 × 4 i 6 × 3. H5P zweryfikowano strukturalnie, bez importu ani testu renderowania Moodle.

## Źródła i materiały uzupełniające

1. [MIT OpenCourseWare: Design Handbook, Engineering Drawing and Sketching](https://ocw.mit.edu/courses/2-007-design-and-manufacturing-i-spring-2009/pages/related-resources/drawing_and_sketching/) — rozróżnienie widoków i odwzorowanych wielkości, EN.
2. [California State University Sacramento: Perspective Projection](https://athena.ecs.csus.edu/~ysuh/EGTextbook/Ch3-Persepective-Projection.html) — pojęcie zależności widocznej wielkości od reprezentacji, EN.

| Publiczny film | Autor, data, język | Pytanie do pojęć |
|---|---|---|
| [Perspective projection in 5 minutes](https://www.youtube.com/watch?v=F5WA26W4JaM) | Graphics in 5 Minutes, 02.06.2022, EN, region niepotwierdzony | Co oznacza zależność wielkości obrazu od reprezentacji? |
| [Perspective projection in 5 minutes: Part 2 — the math](https://www.youtube.com/watch?v=g7Pb8mrwcJ0) | Graphics in 5 Minutes, 02.06.2022, EN | Czym różnią się liczby opisujące oryginał i widok? |
| [Transformaciones geométricas en el plano cartesiano](https://www.youtube.com/watch?v=AGJQVlmpF68) | Guillermo Quiñones Diaz, ES, 16.09.2020, region niepotwierdzony | Czy każda transformacja zachowuje rozmiary? |

Metadane i opisy sprawdzono 27.12.2026, nie pełne odtworzenie i nie licencje. Materiały są uzupełnieniem pojęciowym, nie instrukcją wykonywania doświadczeń. Nie kopiujemy grafik, filmów, muzyki ani napisów. Własne rysunki wyłącznie geometryczne. Przegląd merytoryczny wymagany przed rzeczywistym wykorzystaniem szkoleniowym.
