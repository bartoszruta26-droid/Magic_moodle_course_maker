# 5.5. Ten sam odstęp pikseli, inna jednostka

**Cel:** określisz, czy poziomy odcinek na fikcyjnym ekranie przedstawia odległość czy czas, korzystając z opisu właściwego panelu.

## Teoria

Jeden obraz USG może zawierać kilka regionów z oddzielną kalibracją. Na poziomej osi obrazu przekroju mogą być centymetry, a na poziomej osi wykresu zmian w czasie mogą być sekundy. Piksel to pozycja w siatce obrazu, nie jednostka żadnej z tych wielkości. Zanim przeliczysz odcinek, ustal jego region i oś. W modelu o stałym kroku różnicę między pozycjami mnożysz przez krok tej osi; jednostka pochodzi z kalibracji, nie z liczby pikseli.

## Rozwiązany przykład

Na fikcyjnej karcie panelu A krok osi X to 0,04 cm na krok piksela, a w panelu B 0,005 s na krok piksela. W obu panelach poziomy odcinek biegnie od x = 20 do x = 40, więc ma 20 kroków. W A opisuje **0,80 cm**, a w B **0,100 s**. Nie da się powiedzieć, że 0,80 cm to większa wartość pomiaru niż 0,100 s: opisują inne wielkości. Te same współrzędne na dwóch panelach nie wystarczają do przypisania jednostki.

## Ćwiczenie samodzielne

Narysuj trzy prostokąty A, B i C. W każdym zaznacz poziomy odcinek od x = 12 do x = 42. A ma krok 0,03 cm, B ma krok 0,004 s, a na karcie C brakuje kroku i jednostki.

1. Oblicz zmianę na poziomej osi A oraz B i zapisz jednostki.
2. Co da się rzetelnie zapisać dla C? Czy można pożyczyć skalę z A tylko dlatego, że oba panele są na tym samym ekranie?
3. Czy z podanych danych można policzyć pionowy odcinek w A? Uzasadnij.

## Odpowiedź i uzasadnienie

1. Różnica pozycji to 42 − 12 = 30 kroków. A: 30 × 0,03 = **0,90 cm**, B: 30 × 0,004 = **0,120 s**.
2. C: da się zapisać **30 kroków siatki**, ale nie wartość fizyczną ani jej jednostkę. Skala A nie obowiązuje automatycznie w C; trzeba odzyskać opis kalibracji C albo zgłosić brak danych.
3. **Nie.** Karta określa krok i jednostkę tylko dla X. Przeliczenie Y wymaga opisu osi Y.

To fikcyjna karta dydaktyczna, nie walidacja obrazu klinicznego i nie podstawa diagnozy. Jeśli pomiar kliniczny zależy od nieznanej kalibracji, wymaga wyjaśnienia w pracowni przez osobę uprawnioną.

**Źródło:** [DICOM PS3.3, C.8.5.5: US Region Calibration Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.5.5.html), tabela C.8-17.
