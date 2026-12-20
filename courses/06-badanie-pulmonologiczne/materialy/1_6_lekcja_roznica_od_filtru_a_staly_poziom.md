# 1.6. Odjęcie wygładzonego sygnału może ukryć stałą zmianę

[Wróć do programu](../course.md) · [Dwa filtry a jedna mniejsza waga](1_6_lekcja_dwa_filtry_a_jedna_mniejsza_waga.md)

**Cel:** Obliczysz różnicę między surową próbką a wygładzoną wartością i odróżnisz zanik tej różnicy od powrotu sygnału do dawnego poziomu.

## Teoria

Niech x oznacza surową próbkę, a y wynik wygładzania: **nowe y = 0,5 × x + 0,5 × poprzednie y**. Jeżeli drugi wykres pokazuje **r = x − nowe y**, jest to odchylenie od bieżącego wygładzonego poziomu. Po dłuższym utrzymaniu stałego wejścia y zbliża się do x, a r do zera. Zero na tym wykresie nie mówi, że surowy poziom wynosi zero.

## Rozwiązany przykład

Symulator przez długi czas pokazywał 0, więc początkowe y = 0. Potem trzy kolejne surowe odczyty to 8, 8, 8.

| Próbka | Surowe x | Wygładzone y | Różnica r |
|---|---:|---:|---:|
| 1 | 8 | 4 | 4 |
| 2 | 8 | 6 | 2 |
| 3 | 8 | 7 | 1 |

Różnica spada 4 → 2 → 1 mimo stałego surowego poziomu 8. Wygładzony poziom stopniowo dogania wejście.

## Ćwiczenie samodzielne

Początkowe y = 0. Porównaj dwa przebiegi surowych próbek: A: **6, 6, 6**; B: **6, 0, 0**. Oblicz r po każdej próbce. Czy taki sam pierwszy punkt oznacza, że później sygnały też są takie same?

## Odpowiedź i uzasadnienie

A: wygładzone **3; 4,5; 5,25**, różnice **3; 1,5; 0,75**. B: wygładzone **3; 1,5; 0,75**, różnice **3; −1,5; −0,75**. Pierwsze wartości są jednakowe, bo obie serie wtedy mają tę samą próbkę i ten sam stan wejściowy filtru. W serii B surowy sygnał wraca do zera wcześniej niż poziom wygładzony, więc różnica jest ujemna. Żeby odróżnić powrót do dawnego poziomu od zaniku różnicy przy nowym poziomie, porównaj wykres różnicy z surowym zapisem.

**Źródło:** [Steven W. Smith, rozdział 7: filtry dolno- i górnoprzepustowe](https://cmp.felk.cvut.cz/cmp/courses/dzo/resources/book_dsp_smith/ch7.pdf#page=7). Fikcyjny przebieg, nie nastawa sprzętu ani interpretacja kliniczna.
