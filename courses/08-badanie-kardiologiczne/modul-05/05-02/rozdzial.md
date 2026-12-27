# 5.2. Synteza kliniczna

[Spis kursu](../../course.md) · [Praktyka](praktyka.md) · [Karta prowadzącego](prowadzacy.md) · [Multimedia](media.md)

> Materiał do niezależnego przeglądu kardiologicznego, wyłącznie fikcyjne przypadki. Uczestnik nie stawia rozpoznania, nie wykonuje testów ani nie kwalifikuje do leczenia. Cel 2500–3500 słów.

## 1. Prawdopodobieństwo wstępne i dowody

Wynik badania nie jest samodzielnym rozpoznaniem. W praktyce klinicznej znaczenie wyniku zależy m.in. od pytania diagnostycznego, okoliczności i jakości pozyskanych danych. Prawdopodobieństwo wstępne to ocena przed poznaniem wyniku danego badania; nie jest to procent stwierdzony na podstawie jednej przypadkowej informacji. Praktyka w tym module polega na porównywaniu kart danych, nie na przypisywaniu wartości ryzyka konkretnemu pacjentowi.

[ESC – ocena bólu w klatce piersiowej](https://dam-assets.escardio.org/download/97c16c6cb32311f094f36eaea97c5913) [1] przedstawia powiązanie objawów, EKG i biomarkerów w ocenie zespołów wieńcowych. [NICE QS68](https://www.nice.org.uk/guidance/qs68/chapter/Quality-statement-1-Diagnosis-of-acute-myocardial-infarction) [2] podkreśla potrzebę stosowania uzgodnionych kryteriów rozpoznania zawału. Nie utożsamiamy wyniku troponiny, bólu czy opisu EKG w izolacji z rozpoznaniem. W przypadku rzeczywistego nagłego ciężkiego bólu w klatce piersiowej, duszności lub utraty przytomności natychmiast wezwać pomoc 112/999; nie odraczać pomocy dla ćwiczenia lub dodatkowego pomiaru.

## 2. Rozbieżność a trend

| Wymiar | Pytanie do danych | Granica wniosku |
|---|---|---|
| Czas | Czy dokumenty odnoszą się do tego samego okresu? | Nie porównywać bez metryki |
| Metoda | Czy zastosowano porównywalną metodę i jednostki? | Nie przeliczać bez podstaw |
| Status | Czy zapis jest wstępny, końcowy, uzupełniony? | Nie nadpisywać wersji domysłem |
| Kontekst | Czy odnotowano nowe objawy i okoliczności? | Brak zapisu nie oznacza braku objawów |

[MedlinePlus – wyniki laboratoryjne](https://www.medlineplus.gov/lab-tests/how-to-understand-your-lab-results/) [3] wyjaśnia, że laboratoria mogą używać różnych metod i zakresów referencyjnych, a wynik trzeba rozpatrywać w kontekście innych informacji. Liczby bez metadanych mogą być nieporównywalne. Rozbieżny wynik sam w sobie nie jest błędem laboratorium. Może wymagać wyjaśnienia czasu, sposobu uzyskania wyniku lub kontekstu klinicznego.

~~~mermaid
flowchart TD
 A[Pytanie kliniczne] --> B[Źródła i metryki]
 B --> C[Zgodność oraz rozbieżności]
 C --> D[Braki i granice wniosku]
 D --> E[Przekazanie do właściwej oceny]
~~~

Alternatywa tekstowa: po określeniu pytania porządkujemy źródła, sprawdzamy porównywalność, wymieniamy brakujące dane i przekazujemy do właściwego zespołu. Schemat nie jest algorytmem diagnostycznym.

## 3. Prawdopodobieństwo wstępne a wartość predykcyjna

W literaturze dotyczącej dokładności diagnostycznej czułość i swoistość odpowiadają na inne pytania niż dodatnia i ujemna wartość predykcyjna. [FDA – Statistical Guidance on Reporting Results from Studies Evaluating Diagnostic Tests](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda) [4] podkreśla znaczenie właściwie zdefiniowanego standardu odniesienia i populacji, w której oceniono test. Wynik dodatni testu nie ma jednego stałego prawdopodobieństwa rozpoznania we wszystkich populacjach; zależy m.in. od częstości badanego stanu i parametrów testu w odpowiednim kontekście. [STARD 2015](https://equator-network.org/reporting-guidelines/stard/) [5] służy transparentnemu raportowaniu badań dokładności diagnostycznej, nie jest klinicznym algorytmem kwalifikacji.

W ćwiczeniu posługujemy się całkowicie abstrakcyjnym testem T dotyczącym umownego stanu Q. Nie przypisujemy liczb do troponin, EKG, obrazowania ani konkretnych chorób. Uczestnik wskazuje właściwy mianownik oraz ograniczenia wyniku. Nie wyprowadza indywidualnego prawdopodobieństwa dla osoby z bólem w klatce piersiowej; przy nagłym ciężkim zagrożeniu właściwa pomoc ma pierwszeństwo.

| Miara w modelu | Mianownik |
|---|---|
| Czułość | Wszystkie osoby modelowe ze stanem Q według standardu odniesienia |
| Swoistość | Wszystkie osoby modelowe bez Q według standardu |
| PPV | Wszystkie dodatnie wyniki T |
| NPV | Wszystkie ujemne wyniki T |

Parametry oszacowane w jednej grupie mogą nie odzwierciedlać działania testu w innej, np. z powodu różnic w spektrum badanych stanów, procedurze, doborze populacji i standardzie odniesienia. Dlatego nie wolno przenosić wartości modelowych na realne wyniki.

## 4. Zgodność dwóch metod nie oznacza poprawności rozpoznania

W badaniach porównawczych metoda używana jako punkt odniesienia nie zawsze jest uznanym standardem ustalania stanu badanego. Właśnie dlatego [wytyczna statystyczna FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda) [4] odróżnia miary zgodności od miar dokładności. Jeżeli porównujemy metodę T ze zwykłą metodą porównawczą R, wynik dodatni R nie stanowi automatycznie dowodu obecności stanu Q. PPA (positive percent agreement) oznacza odsetek dodatnich wyników T wśród dodatnich wyników R, a NPA (negative percent agreement) odsetek ujemnych wyników T wśród ujemnych R. Należy wskazać kierunek porównania. Nie nadajemy tym wartościom nazw czułości i swoistości, gdy brak właściwego standardu odniesienia.

Zgodność ogólna może ukryć istotne różnice w zachowaniu metod dla odmiennych kategorii. Dlatego w analizie publikacji trzeba odczytać wszystkie cztery liczebności, opisać R i sprawdzić niepewność oszacowań. Zgodność nie rozstrzyga, która metoda jest poprawna w konkretnej rozbieżności. W syntetycznej stacji G uczymy się rachunku na fikcyjnych danych, bez kwalifikowania rzeczywistego pacjenta do diagnostyki lub leczenia.

## 5. Wynik nierozstrzygający a brak wyniku

Badanie może dostarczyć wyniku, którego charakter nie pozwala przypisać go do jednej z kategorii określonych w protokole. To odmienna sytuacja od braku wyniku, np. gdy dane nie zostały zapisane albo raportu nie dostarczono. W obu przypadkach nie wolno dowolnie przypisać wyniku ujemnego. W [STARD 2015, punkty 15, 16 i 19](https://equator-network.org/reporting-guidelines/stard/stard-checklist.html) [6] wymaga się od autorów jawnego wyjaśnienia postępowania z nierozstrzygniętymi wynikami, brakami informacji i przepływem uczestników. [Opracowanie objaśniające STARD](https://bmjopen.bmj.com/content/6/11/e012799) [7] pokazuje znaczenie tego opisu dla oceny niepewności i możliwych błędów selekcji.

Jeżeli z analizy usunięto część kart, należy odróżnić populację wszystkich włączonych od populacji, dla której obliczono wskaźnik. W szczególności wynik z podzbioru kompletnych obserwacji nie musi opisywać całego zbioru. Braki mogą dotyczyć testu T, metody odniesienia albo obu. Nie rozstrzygamy przyczyny braku bez informacji o jego powstaniu. Zajęcia mają charakter metodologiczny, nie są instrukcją rozpoznawania choroby ani postępowania z osobą w stanie zagrożenia.

## Źródła

1. European Society of Cardiology. [Initial assessment of patients with acute chest pain](https://dam-assets.escardio.org/download/97c16c6cb32311f094f36eaea97c5913), odniesienie do wytycznych ESC 2023, EN; ilustracja dostępna u wydawcy, bez reprodukcji.
2. NICE. [QS68: Diagnosis of acute myocardial infarction](https://www.nice.org.uk/guidance/qs68/chapter/Quality-statement-1-Diagnosis-of-acute-myocardial-infarction), EN.
3. National Library of Medicine. [How to Understand Your Lab Results](https://www.medlineplus.gov/lab-tests/how-to-understand-your-lab-results/), EN.

4. FDA. [Statistical Guidance on Reporting Results from Studies Evaluating Diagnostic Tests](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda), EN.
5. EQUATOR Network. [STARD 2015](https://equator-network.org/reporting-guidelines/stard/), EN.

6. EQUATOR Network. [STARD 2015 checklist, 15, 16, 19](https://equator-network.org/reporting-guidelines/stard/stard-checklist.html), EN, 2015.
7. Cohen i wsp. [STARD 2015: explanation and elaboration](https://bmjopen.bmj.com/content/6/11/e012799), BMJ Open, 2016, EN; odsyłacz do publikacji, bez reprodukcji.

Odczytano 27.12.2026. Recenzja specjalistyczna i Moodle otwarte.
