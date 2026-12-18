# 5.4. Liczba zapisana w obrazie TK a wartość w jednostkach Hounsfielda

**Cel:** przeliczyć podaną wartość zapisaną na jednostkę wynikową i wskazać, kiedy brakuje metadanych do porównania. Materiał do [tomografii komputerowej](../5_4_tomografia_komputerowa_tk_w_endokrynologii.md). Używamy kart z liczbami, nie obrazów pacjentów.

## Teoria

Liczba zapisana w pikselu pliku nie zawsze jest bezpośrednio wartością w jednostkach Hounsfielda (HU). W omawianym module DICOM przeliczenie ma postać **wartość wynikowa = m × liczba zapisana + b**. Współczynnik m skaluje wartość, a b ją przesuwa. W zadaniu jednostkę wynikową oznaczono jawnie jako HU. W rzeczywistym pliku trzeba sprawdzić właściwości przeliczenia i jednostkę; nie wolno zakładać ich na podstawie wyglądu obrazu.

## Rozwiązany przykład

Karta podaje: liczba zapisana 1024, m = 1, b = −1024, wynik w HU. Po przeliczeniu uzyskujemy 1 × 1024 − 1024 = **0 HU**. Zero na tej skali nie oznacza braku sygnału: jest liczbą z odniesieniem, wyznaczonym dla wody. Nie używamy jej tutaj do określenia rodzaju tkanki.

## Ćwiczenie samodzielne

| Karta | Liczba zapisana | m | b | Jednostka wynikowa |
| --- | ---: | ---: | ---: | --- |
| A | 1050 | 1 | −1000 | HU |
| B | 525 | 2 | −1000 | HU |
| C | 1050 | 1 | −1024 | HU |
| D | 1050 | brak informacji | brak informacji | niepodana |

1. Oblicz wartości w A, B i C.
2. Wskaż parę z różnymi liczbami zapisanymi, ale tym samym wynikiem. Wskaż też parę z taką samą liczbą zapisaną, ale różnymi wynikami.
3. Czy można dopisać D do porównania HU? Napisz, o co trzeba poprosić.

## Odpowiedź i uzasadnienie

1. **A: 50 HU**, bo 1050 − 1000 = 50. **B: 50 HU**, bo 2 × 525 − 1000 = 50. **C: 26 HU**, bo 1050 − 1024 = 26.
2. A i B dają tę samą wartość mimo różnych liczb w pliku. A i C mają tę samą liczbę zapisaną, ale inny wyraz przesunięcia.
3. Nie. Potrzeba właściwych parametrów mapowania (w tym modelu m i b) oraz potwierdzenia jednostki wynikowej. Nie podstawiamy parametrów z sąsiedniej karty.

**Źródła:** [DICOM PS3.3, C.8.2: CT Modules](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.8.2.html) i [IAEA, Quality Assurance Programme for Computed Tomography](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1557_web.pdf#page=29). Fikcyjne liczby służą wyłącznie do nauki przeliczenia, nie do diagnostyki.
