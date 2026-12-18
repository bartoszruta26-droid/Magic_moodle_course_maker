# 5.4. Zadanie oceniane: liczba w pliku a wartość HU

**Cel:** przeliczyć zakodowane liczby na wspólną skalę i wskazać, kiedy porównania nie da się wykonać. [Rozdział 5.4](../../5_4_tomografia_komputerowa_tk_w_endokrynologii.md). Kartki są fikcyjne; nie używamy obrazów ani progów klinicznych.

## Teoria

Zapisana wartość piksela (SV) nie musi być wartością w jednostkach Hounsfielda (HU). W modelu DICOM przeliczenie liniowe ma postać `U = m × SV + b`, gdzie `m` to mnożnik (Rescale Slope), a `b` to przesunięcie (Rescale Intercept). Jednostkę wyniku określa dokumentacja danej transformacji; w kompletnych wierszach ćwiczenia podano HU. [DICOM PS3.3: CT Pixel Value Transformation Macro](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.15.3.10.html).

## Przykład rozwiązany

Jeśli `SV=520`, `m=2`, `b=−1000`, wynik wynosi **40 HU**: 1040 − 1000. Dla innego pliku `SV=1040`, `m=1`, `b=−1000` też otrzymujemy **40 HU**. Liczby zapisane w plikach są różne, lecz przeliczone wartości zgodne.

## Zadanie (8 pkt)

| Wiersz | SV | Mnożnik m | Przesunięcie b | Jednostka docelowa |
|---|---:|---:|---:|---|
| A | 530 | 2 | −1000 | HU |
| B | 530 | 1 | −500 | HU |
| C | 1060 | 1 | −1000 | HU |
| D | 1060 | brak w notatce | −1000 | HU |

1. Przelicz A, B i C.
2. Wskaż parę z jednakowym SV, lecz różnymi wynikami oraz parę z różnym SV, lecz tym samym wynikiem. Wyjaśnij.
3. Czy można obliczyć wynik D na podstawie tej tabeli? Podaj brakującą informację i napisz, czy wolno przepisać mnożnik z C.
4. Zdanie „A i C są tym samym obrazem, bo mają to samo HU” zawiera nieuprawniony wniosek. Napisz poprawną wersję.
