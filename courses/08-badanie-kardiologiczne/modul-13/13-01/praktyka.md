# 13.1. Pracownia porównywania opisów ryzyka sercowo-naczyniowego

> Uzupełnienie praktyczne do [oryginalnego rozdziału](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/035e53a0dceb464fac603d6e01993c985048ba9e/courses/08-badanie-kardiologiczne/modul-13/13-01/rozdzial.md) (wersja odczytana; plik oryginalny zachowano). Materiał do recenzji kardiologicznej i dydaktycznej. Ćwiczenia dotyczą wyłącznie fikcyjnych kart, nie obliczania ryzyka pacjentów, dobierania badań lub leków.

## Cel i przygotowanie

Publikacja źródłowa modeli SCORE2 [1] opisuje szacowanie dziesięcioletniego ryzyka pierwszego zdarzenia sercowo-naczyniowego w określonych populacjach europejskich. Model opracowano i oceniano w danych wielu kohort, a następnie dostosowano do regionów ryzyka. Wytyczne ESC z 2021 r. [2] opisują zakres zastosowania i ograniczenia modeli prewencyjnych, w tym odrębne podejście do osób z udokumentowaną chorobą sercowo-naczyniową. Przed rzeczywistym zastosowaniem należy sprawdzić aktualną wersję wytycznych i właściwy model; ćwiczenie nie dotyczy kwalifikacji klinicznej.

![Cztery pola metryki ryzyka](cztery_pola.svg)

| Pole | Pytanie do raportu | Przykład fikcyjny |
|---|---|---|
| Populacja | Kogo dotyczy walidacja? | Zbiór A, zakres wieku i historii choroby opisany osobno |
| Cel | Jaki punkt końcowy przewiduje model? | Pierwsze zdarzenie, nie bieżący objaw |
| Horyzont | W jakim czasie? | Dziesięć lat, nie ryzyko w bieżącym dniu |
| Granica | Jakie dane, warunki i ograniczenia pozostają istotne? | Brak informacji o wersji modelu |

## Stanowisko A. Odróżnienie ryzyka zdarzenia i diagnozy

Dwie fikcyjne metryki zawierają napis „ryzyko”. Pierwsza opisuje przewidywanie zdarzenia w danym okresie, druga dotyczy modelowej klasyfikacji obecnego stanu. Zwykła zgodność jednostki procentowej nie czyni ich porównywalnymi. Uczestnik w czterech polach wskazuje, jakie pytanie chciano rozstrzygnąć, czego nie wiadomo i czy zapis pozwala na wniosek o celu danego modelu. Nie wpisuje realnych danych do kalkulatorów ani nie interpretuje wyników osób.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| OR1 | Wynik dziesięcioletni nazwano ryzykiem jutrzejszego zdarzenia. | Zachowaj horyzont. |
| OR2 | Model prewencyjny nazwano diagnostyką aktualnych objawów. | Rozdziel pytania. |
| OR3 | Region kalibracji pominięto w metryce. | Wskaż niewiadomą. |
| OR4 | Grupy z różną historią choroby uznano za wymienne. | Zachowaj populację odniesienia. |
| OR5 | Zmianę wersji programu opisano jako zmianę zdrowia osoby. | Rozdziel wersję i dane. |
| OR6 | Nagły niepokojący objaw ma czekać na obliczenie. | Nie opóźniaj właściwej pomocy. |

## Stanowisko B. Arytmetyka bez tworzenia prognozy klinicznej

W neutralnym modelu organizacyjnym 100 zdarzeń przypada na 1000 obserwowanych kart, a po zmianie warunków odnotowano 80 na 1000. Różnica to 20 zdarzeń na 1000 kart, czyli 2 punkty procentowe. Względna różnica wynosi (100−80)/100 = 20%. Nie są to dane sercowo-naczyniowe ani efekt interwencji. Jeżeli populacje nie są porównywalne lub nie znamy okresów obserwacji, sam rachunek nie pozwala wnioskować o wpływie zmiany. Przygotuj opis obejmujący oba mianowniki, oba okresy i brakujące informacje.

~~~mermaid
flowchart TD
 A["Cel modelu"] --> B["Populacja i horyzont"]
 B --> C["Wersja, region i dane"]
 C --> D["Granice porównania i niepewność"]
~~~

Opis alternatywny: rozpoznaj cel, populację, horyzont i warunki, a dopiero później oceniaj porównywalność raportów. Schemat nie stanowi algorytmu klinicznego.

## Stanowisko C. Przekazanie niepełnej metryki

W 16 fikcyjnych kartach 12 wskazuje horyzont, 10 wersję modelu i osiem oba pola. Oba zawiera 50%, co najmniej jedno 14/16 = 87,5%. To kompletność dokumentacji, nie skuteczność prewencji. Uczestnik formułuje neutralny komunikat: „Podano zakres czasowy; wersja, populacja i ograniczenia wymagają wyjaśnienia”. W rzeczywistym nagłym zagrożeniu zdrowia lub życia nie odraczaj właściwej pomocy (112/999).

[Interaktywny H5P](cztery_pola_opisu.h5p): trzy pytania decyzyjne z objaśnieniami oraz animowana sekwencja czterech pól. Dostępny odpowiednik tekstowy: tabele i karty OR1–OR6. Pakiet content-only wymaga bibliotek z manifestu. Cel 2500–3500 słów, niezależna recenzja i test Moodle pozostają otwarte.

## Źródła

1. SCORE2 working group and ESC Cardiovascular Risk Collaboration. SCORE2 risk prediction algorithms: new models to estimate 10-year risk of cardiovascular disease in Europe. Eur Heart J. 2021;42:2439–2454. [Publikacja](https://academic.oup.com/eurheartj/article-pdf/42/25/2439/40399092/ehab309.pdf), DOI 10.1093/eurheartj/ehab309. EN, odczyt 01.01.2027, odsyłacz bez reprodukcji modelu, tabel i rycin.
2. ESC. [2021 Guidelines on cardiovascular disease prevention in clinical practice](https://academic.oup.com/eurheartj/article/42/34/3227/6358713). EN, odczyt 01.01.2027. Parafraza autorska; scenariusze i grafika autorskie. Aktualność przed zastosowaniem wymaga recenzji klinicznej.
