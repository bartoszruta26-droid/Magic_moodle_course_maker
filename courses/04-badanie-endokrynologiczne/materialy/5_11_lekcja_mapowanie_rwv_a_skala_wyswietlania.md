# Moduł 5.11. DICOM: mapowanie ilościowe a przekształcenie do wyświetlania

**Cel:** wybrać właściwą wartość wejściową dla mapowania Real World Value i zaznaczyć wartości leżące poza jego zakresem.

## Teoria

Jedna liczba zapisana w pikselu może zasilać dwa niezależne przekształcenia. W torze wyświetlania przekształcenie modalności przygotowuje wartości dla kolejnych etapów obrazu. Mapowanie ilościowe Real World Value Mapping (RWV) bierze na wejściu liczbę **zapisaną**, a nie wynik przekształcenia modalności, ustawień okna czy odcień z ekranu.

Każda pozycja RWV określa zakres wejściowy z wliczonym pierwszym i ostatnim krańcem oraz jednostkę wyjściową. Poza zakresem ta pozycja nie przypisuje wartości. Nie należy podstawiać zera ani przedłużać wzoru. Inna pozycja może mieć inny zakres lub jednostkę; najpierw ustal, której pozycji dotyczy porównanie.

## Rozwiązany przykład

W fikcyjnym obrazie fantomu zapisany piksel ma wartość 120. Przekształcenie modalności daje `2 × 120 − 100 = 140`. Oddzielna pozycja RWV dla wejść 100–150 definiuje prędkość znacznika w mm/s jako `0,5 × wartość zapisana − 50`. Wynik ilościowy to **10 mm/s**. Podstawienie 140 dałoby 20 mm/s, lecz 140 jest tu wartością z innego toru, nie liczbą zapisaną w pikselu.

## Zadanie samodzielne

Dla tej samej pozycji RWV przepisz wyniki dla zapisanych wartości **99, 100, 150 i 151**. Zaznacz, gdzie wyniku nie ma. Czy przesunięcie środka okna podglądu zmieni te cztery odpowiedzi?

## Odpowiedź i uzasadnienie

- **99:** brak wyniku z tej pozycji.
- **100:** 0 mm/s; dolna granica należy do zakresu.
- **150:** 25 mm/s; górna granica należy do zakresu.
- **151:** brak wyniku z tej pozycji.

Zmiana okna nie zmieni tych odpowiedzi: obliczenia korzystają z danych zapisanych i parametrów pozycji RWV. Wartość zmierzona jako zero w tym ćwiczeniu nie jest tym samym co brak przypisanej wartości. Przykład nie służy do interpretacji badania osoby.

Źródło: [DICOM PS3.3, C.7.6.16.2.11, Real World Value Mapping Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.11).
