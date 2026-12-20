# 1.6. Średnia i mediana krocząca: co dzieje się z krótkim pikiem?

**Cel:** oblicz średnią i medianę z trzech kolejnych próbek oraz wyjaśnij, dlaczego zniknięcie piku po filtracji nie dowodzi artefaktu.

## Teoria

Obie metody biorą to samo okno próbek, ale zadają inne pytania. Średnia dzieli sumę przez liczbę próbek. Mediana dla trzech próbek bierze po sortowaniu środkową wartość. Wysoka pojedyncza próbka może podnieść średnią, a nie zmienić mediany, jeśli pozostałe dwie są na tym samym poziomie. Krótki, rzeczywisty skok może zniknąć tak samo jak zakłócenie.

## Rozwiązany przykład

W fikcyjnym przebiegu czujnika szkoleniowego otrzymano próbki **2, 2, 14, 14**. Do każdego wyniku używamy ostatnich trzech próbek, łącznie z bieżącą.

| Wynik dopisany przy próbce | Okno | Średnia | Mediana |
| --- | --- | ---: | ---: |
| 3 | 2, 2, 14 | 6 | 2 |
| 4 | 2, 14, 14 | 10 | 14 |

Przy próbce 4 mediana zmienia się skokowo: w oknie są już dwie próbki o wartości 14. Średnia daje wartość pośrednią 10, której nie ma w tym oknie jako surowego odczytu.

## Zadanie samodzielne

Dla próbek **2, 14, 2, 2** oblicz oba wyniki przy trzeciej i czwartej próbce. Czy mediana musi pokazać wartość 14? Co należałoby porównać, zanim nazwiesz ten pik artefaktem?

## Odpowiedź i uzasadnienie

Oba okna, (2, 14, 2) i (14, 2, 2), mają średnią **6** i medianę **2**. Wartość 14 nie jest medianą żadnego z tych okien. To cecha filtru, nie dowód błędu czujnika. Porównaj przebieg surowy z przefiltrowanym i sprawdź niezależną informację o chwili zdarzenia lub jakości sygnału, zamiast usuwać pik tylko dlatego, że jest krótki.

## Źródło i granice

[Generalized Hampel Filters, §2: standardowy filtr medianowy](https://link.springer.com/article/10.1186/s13634-016-0383-6), opisuje odporność na pojedyncze odstające próbki i możliwe zniekształcenia sygnału. Ćwiczenie stosuje okno kończące się na bieżącej próbce. Liczby są fikcyjne; nie stanowią progów ani zaleceń do przetwarzania danych klinicznych.
