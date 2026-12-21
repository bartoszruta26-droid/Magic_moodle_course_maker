# 5.6. DICOM: te same parametry okna, różna funkcja VOI

**Cel:** Rozpoznasz, dlaczego identyczny środek i szerokość okna w dwóch widokach mogą dać różną wartość wyjściową.

## Teoria

W DICOM środek okna C i szerokość W nie są całą instrukcją odwzorowania. Znaczenie ma też `VOI LUT Function`. Dla domyślnej funkcji `LINEAR` i W > 1 środek odcinka liniowego leży w C − 0,5, a jego szerokość to W − 1. Dla `LINEAR_EXACT` środek leży w C, a szerokość wynosi W. Obie funkcje zwracają wartości skrajne poza swoim odcinkiem. W ćwiczeniu skala wyjścia to 0–1, jeszcze przed dalszymi etapami prezentacji.

## Rozwiązany przykład

Dla C = 10 i W = 4 domyślna funkcja przechodzi od 0 do 1 między wartościami 8 i 11. Funkcja dokładna przechodzi od 0 do 1 między 8 i 12. Dla wejścia 11 pierwsza więc daje **1**, a druga **(11 − 8)/(12 − 8) = 0,75**. To zmiana odwzorowania, nie zmiana odczytu wejściowego.

## Zadanie samodzielne

Przyjmij C = 0, W = 2 i wejścia −0,5 oraz 0. Ustal końce odcinka liniowego dla każdej funkcji, a potem oblicz wyjścia. Czy różnica w wyjściu jest dowodem, że zmienił się pomiar wejściowy?

### Odpowiedź i uzasadnienie

Dla `LINEAR` odcinek biegnie od −1 do 0, więc wyjścia to **0,50 i 1,00**. Dla `LINEAR_EXACT` biegnie od −1 do +1, więc wyjścia to **0,25 i 0,50**. Wejścia pozostały takie same. Porównując dwa widoki, trzeba ustalić funkcję okna, a nie interpretować samą zmianę wartości wyświetlania jako zmianę pomiaru.

Źródło: [DICOM PS3.3, C.11.2: VOI LUT Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.2.html), sekcje C.11.2.1.2.1 i C.11.2.1.3.2. Przykład jest syntetyczny i nie dotyczy rozpoznania.
