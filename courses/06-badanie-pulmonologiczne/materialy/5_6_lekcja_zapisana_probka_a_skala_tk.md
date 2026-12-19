# 5.6 · Liczba zapisana w pikselu a liczba na skali TK

**Cel:** przelicz zapisaną wartość próbki, używając współczynników odpowiednich dla jej klatki.

## Teoria

W obiekcie TK zapisane wartości pikseli mogą wymagać przeliczenia przed interpretacją na skali obrazowania i przed zastosowaniem okna. W makrze DICOM CT Pixel Value Transformation wynik to `m × SV + b`, gdzie `SV` oznacza liczbę zapisaną w pikselu, `m` to `Rescale Slope`, a `b` to `Rescale Intercept`. Jednostkę wyniku określa opis typu przeliczenia; nie należy przypisywać jej z samej surowej liczby. Gdy współczynniki podano osobno dla klatek, trzeba użyć tych odnoszących się do danej próbki. To co innego niż ustawienie jasności na ekranie.

## Rozwiązany przykład

Dwie fikcyjne próbki mają zapisane `SV = 200`. Dla pierwszej karty `m = 1` i `b = −100`, więc wynik to **100** na zadanej skali. Dla drugiej `m = 0,5` i `b = −40`, więc wynik to **60**. Równa liczba zapisana nie gwarantuje równego wyniku po przeliczeniu.

## Zadanie

Karty szkoleniowe dają trzy próbki z taką samą jednostką wynikową:

| Klatka | SV | m | b |
| --- | ---: | ---: | ---: |
| A | 300 | 1 | −100 |
| B | 150 | 2 | −100 |
| C | 150 | 1 | −100 |

Oblicz trzy wyniki. Wskaż parę o takich samych wartościach **po przeliczeniu** i parę o tej samej wartości **zapisanej**. Co stałoby się przy błędnym zastosowaniu współczynnika B do klatki C?

## Odpowiedź i uzasadnienie

A daje **200**, B **200**, a C **50**. A i B dają równe wartości po przeliczeniu mimo innego zapisu. B i C mają tę samą zapisaną liczbę 150, ale inne wyniki. Jeśli zamiast współczynnika C użyjemy `m = 2` z B, błędnie dostaniemy 200, czyli o 150 jednostek za dużo. To błąd powiązania próbki z metadanymi, a nie zmiana obrazu źródłowego.

Źródło: [DICOM PS3.3, C.8.15.3.10: CT Pixel Value Transformation Macro](https://dicom.nema.org/medical/dicom/2025e/output/chtml/part03/sect_C.8.15.3.10.html). Liczby są fikcyjne i nie służą do interpretacji tkanek.
