# Moduł 5.6. Kilka okien DICOM: łącz środki i szerokości parami

**Cel:** odtworzyć zapisane warianty wyświetlania, nie tworząc nowych kombinacji z niezależnie posortowanych list.

## Teoria

`Window Center` to środek okna, a `Window Width` to jego szerokość. Kiedy oba pola DICOM zawierają wiele wartości, liczby łączy się według miejsc: pierwszy środek z pierwszą szerokością, drugi z drugą itd. Listy muszą mieć tyle samo wartości. Opcjonalne opisy identyfikują warianty; nie stanowią osobnych ustawień. Jeżeli obok zapisano też tablicę VOI LUT, tablica i para są alternatywnymi sposobami prezentacji, a nie dwoma kolejnymi krokami jednego ustawienia.

## Rozwiązany przykład

W fikcyjnym obrazie podano środki `100, 200` i szerokości `200, 100`. Zapisane są **(100, 200)** i **(200, 100)**; nie zapisano **(100, 100)**. Przy funkcji `LINEAR_EXACT` i znormalizowanej skali od 0 do 1 wartość wejściowa 150 daje w pierwszym wariancie **0,75**, a w drugim **0** na dolnym krańcu okna. Niedozwolone skrzyżowanie zapisanych list dałoby **1**. To różnice prezentacji, nie zmiany zapisanej wartości piksela.

## Zadanie samodzielne

W dwóch ćwiczeniowych kartach widzisz:

- **A:** środki `30, 60, 90`, szerokości `40, 100, 20`, dodatkowo jedną tablicę VOI.
- **B:** środki `30, 60, 90`, szerokości `40, 100`; brak innej informacji o ostatniej szerokości.

Wypisz wszystkie zapisane pary A. Czy dla jednego wariantu A trzeba użyć jednocześnie pary i tablicy? Czy w B wolno dopisać 100 jako trzecią szerokość, żeby uzyskać komplet?

## Odpowiedź i uzasadnienie

A zawiera **(30, 40), (60, 100), (90, 20)**. Alternatywny widok może użyć tablicy zamiast pary, nie po niej w tym samym kroku VOI. W B liczności list nie są zgodne; nie dublujemy 100, nie dopisujemy zera i nie przedstawiamy zgadywanej trzeciej pary jako danych źródłowych. W protokole ćwiczenia odnotowujemy rozbieżność i prosimy o sprawdzenie pełnego zapisu.

Źródło: [DICOM PS3.3, C.11.2, VOI LUT Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.2.html). Wartości są syntetyczne. Nie są nastawami zalecanymi do interpretacji obrazów pacjenta.
