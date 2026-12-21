# 5.5. MR: pasmo na piksel a czas próbkowania odczytu

**Cel:** przeliczysz pasmo na piksel na całkowity czas próbkowania odczytu i odróżnisz go od czasu echa (TE).

## Teoria

W klasycznym module obrazu MR DICOM pole `Pixel Bandwidth (0018,0095)` opisuje odwrotność całkowitego okresu próbkowania odczytu, w Hz na piksel. Przy dodatniej wartości tego pola przelicznik ma postać: **czas próbkowania [ms] = 1000 / pasmo [Hz/piksel]**. Większe pasmo na piksel oznacza więc krótszy czas próbkowania w tym ujęciu. Nie jest to odstęp między dwiema sąsiednimi próbkami.

TE opisuje inny odcinek czasu: od środka impulsu wzbudzającego do maksimum echa (w odpowiednim wariancie sekwencji do echa użytego dla środka przestrzeni k). Samo TE nie zastępuje wartości pasma, a czas próbkowania odczytu nie jest czasem całego badania. Pole pasma jest opcjonalne (typ 3), więc jego brak nie oznacza zera.

## Rozwiązany przykład

W dwóch wymyślonych plikach MR zapisano TE = 12 ms. Plik A ma pasmo 250 Hz/piksel, a B 500 Hz/piksel. Dla A: 1000/250 = **4 ms** próbkowania; dla B: 1000/500 = **2 ms**. Czas echa pozostaje taki sam, choć czas próbkowania jest dwukrotnie krótszy w B.

## Zadanie samodzielne

Eksport C pokazuje 125 Hz/piksel i TE = 16 ms. Eksport D pokazuje to samo TE, ale nie zawiera pola pasma. Oblicz czas próbkowania dla C. Czy możesz na tej podstawie wpisać tę samą wartość dla D?

## Odpowiedź i uzasadnienie

Dla C: 1000/125 = **8 ms**. D oznacz jako **brak danych do obliczenia**: zgodność TE nie dowodzi zgodności pasma ani czasu próbkowania. Dane są fikcyjne. Ćwiczenie dotyczy odczytu metadanych, nie wyboru ustawień skanera ani rozpoznania.

Źródło: [DICOM PS3.3, tabela C.8-4, MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
