# 7.1. Techniczny podział zapisu a ciągłość stanu

**Cel:** w fikcyjnym modelu sygnału odróżnisz liczbę zapisanych wierszy W od liczby ciągłych stanów W i podasz wpływ luki na tę liczność.

## Teoria

Techniczny podział danych na wiersze lub pliki nie musi oznaczać zmiany stanu. Dwa przylegające, potwierdzone odcinki W bez przerwy należą do jednego ciągłego stanu W w obrębie modelu. Odcinek N rozdziela dwa W. Luka, w której stan jest nieznany, nie może automatycznie rozdzielać ani łączyć. Możliwe granice liczności zależą od rozdzielczości modelu. W tym ćwiczeniu jedna komórka sekundowa ma jeden stan; nie stosujemy takiego założenia do rzeczywistego sygnału oddechowego.

## Rozwiązany przykład

W modelu A zapisano kolejno W 2 s, W 3 s, N 1 s, W 2 s. Występują trzy zapisane wiersze W, ale tylko dwa ciągłe stany W: 5 s i 2 s. Udział czasu W = 7/8. Połączenie pierwszych dwóch wierszy zmienia liczbę wierszy, nie czas ani liczbę ciągłych stanów.

## Ćwiczenie samodzielne

Narysuj paski po 10 pól sekundowych. W = spełnia umowny warunek, N = nie spełnia, ? = brak wiedzy. W każdym znanym wierszu stan obejmuje wszystkie wskazane sekundy.

| Model | Kolejne wiersze z czasem |
|---|---|
| B | W 1; W 2; N 2; W 2; W 1; N 2 |
| C | W 3; N 2; W 3; N 2 |
| D | N 2; W 1; ? 4; W 1; N 2 |

1. Dla B i C policz wiersze W, ciągłe odcinki W i udział czasu W.
2. Dla D znajdź najmniejszą i największą możliwą liczbę ciągłych stanów W w modelu sekundowym. Narysuj po jednym przykładzie uzupełnienia czterech nieznanych pól.
3. Podaj dolną i górną granicę czasu W w modelu D. Czy te dwie granice czasu muszą wystąpić w tych samych uzupełnieniach, które dają skrajne liczby stanów?

## Odpowiedź i uzasadnienie

B: cztery wiersze W, dwa ciągłe stany W po 3 s, czas 6/10. C: dwa wiersze W, dwa ciągłe stany po 3 s, czas 6/10. Techniczny podział nie zmienia stanu.

D: przy czterech polach W w luce mamy jeden ciągły stan W przez 6 s. Przy uzupełnieniu N,W,N,N mamy trzy odrębne stany W (lewy, środkowy i prawy). Cztery pola między znanymi W nie pozwalają utworzyć więcej niż dwóch rozdzielających przerw N w siatce sekundowej, zatem granice 1–3. Czas W może wynosić od 2 do 6 s (20–60%); minimum czasu przy samych N w luce daje dwa stany, nie trzy. Nie utożsamiamy więc granic liczby stanów z granicami czasu.

Źródło dla częstości względnej: [OpenStax Introductory Statistics 2e, §1.3](https://openstax.org/books/introductory-statistics-2e/pages/1-3-frequency-frequency-tables-and-levels-of-measurement). To fikcyjne ćwiczenie logiczne, nie klasyfikacja zdarzeń oddechowych ani próg kliniczny.
