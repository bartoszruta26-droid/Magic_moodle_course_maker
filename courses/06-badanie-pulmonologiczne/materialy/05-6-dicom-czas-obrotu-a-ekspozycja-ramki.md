# 5.6. TK: czas obrotu nie jest czasem ekspozycji każdej ramki

**Cel:** sprawdzisz zgodność fikcyjnego wpisu DICOM, uwzględniając typ akwizycji, jednostkę i pitch.

## Teoria

W makrze CT Exposure DICOM pole `Exposure Time in ms` (0018,9328) opisuje czas ekspozycji ramki w milisekundach. `Revolution Time` (0018,9305) podaje czas obrotu w sekundach. Dla typu `SPIRAL` definicja pola podaje czas obrotu podzielony przez `Spiral Pitch Factor`. Żeby porównać go z pierwszym polem, zamień sekundy na milisekundy. Ten wzór dotyczy tej definicji metadanych i nie daje dawki ani czasu całej wizyty.

## Rozwiązany przykład

W fikcyjnym wpisie A typ to SPIRAL, obrót trwa 0,5 s, a pitch wynosi 1,25. Oczekiwany czas według definicji to **0,5 / 1,25 s = 0,4 s = 400 ms**. Raport z wartością 500 ms nie zgadza się z tymi danymi. Nie poprawiamy samodzielnie raportu bez sprawdzenia źródła i typu.

## Zadanie

Karta B: SPIRAL, 0,6 s, pitch 0,75, czas ekspozycji 800 ms. Karta C podaje tylko obrót 0,6 s; brak typu i pitch. Sprawdź spójność B. Czy z C można obliczyć 800 ms lub uznać 600 ms za zmierzony czas ramki?

## Odpowiedź i uzasadnienie

B: **0,6 / 0,75 s = 0,8 s = 800 ms**, więc liczby są zgodne w tym modelu. C: nie można obliczyć 800 ms, bo nie znamy warunków wzoru. 600 ms to tylko przeliczony czas obrotu; nie jest zmierzonym czasem ekspozycji ramki. Odtworzenie jednego pola nie mówi, jak przeprowadzono badanie ani jaki był wynik kliniczny.

Źródło: [DICOM PS3.3, C.8.15.3.8: CT Exposure Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.8.html). Dane są fikcyjne i nie są nastawami urządzenia.
