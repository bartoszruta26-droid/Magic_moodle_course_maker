# 5.11. Adnotacja obrazu może dotyczyć tylko jednej klatki

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Wspólne badanie a wspólny układ](5_11_lekcja_wspolne_badanie_a_wspolny_uklad.md).

## Cel

Z fikcyjnego spisu odczytasz, do których obrazów albo klatek odnosi się strzałka zapisana w stanie prezentacji.

## Teoria

Stan prezentacji w DICOM może wskazywać obrazy i klatki, do których odnoszą się ustawienia wyświetlania. W jego module adnotacji graficznej można zawęzić zakres konkretnej adnotacji do części tej listy. Gdy adnotacja dotyczy tylko podzbioru, zapis powinien wskazywać go w **Referenced Image Sequence** danego wpisu. W poprawnym wpisie bez zawężenia adnotacja odnosi się do zakresu nadrzędnego stanu prezentacji, a nie automatycznie do wszystkich plików w badaniu.

Pojawienie się strzałki to informacja o wyświetlaniu oznaczenia, nie nowy pomiar obrazu. Brak strzałki w innej klatce nie dowodzi braku oznaczanej cechy.

## Rozwiązany przykład

W fikcyjnym stanie prezentacji lista nadrzędna obejmuje **A: klatki 1 i 2 oraz B: klatkę 1**. Drugi stan nie jest potrzebny: w tej samej prezentacji dwa wpisy mogą mieć różne zakresy.

- Strzałka „P” ma w swoim wpisie **A, klatka 2**. Nie dotyczy A1 ani B1.
- Tekst „Orientacja modelu” nie ma zawężenia. W poprawnym zapisie dotyczy **A1, A2 i B1**, ale nie C1, którego nie ma na liście nadrzędnej.

## Zadanie do samodzielnego wykonania

Nowa fikcyjna lista nadrzędna obejmuje **K2, K3 i L1**. Wpis X wskazuje **K3**, wpis Y nie zawęża zakresu, a wpis Z wskazuje **L2**.

1. Wskaż klatki dla X i Y.
2. Czy Z jest prawidłowym zawężeniem? Uzasadnij.
3. Na ekranie K2 nie widać strzałki X. Czy można z tego wywnioskować, że opisanej przez X cechy nie ma w K2?

## Odpowiedź i uzasadnienie

1. **X: K3. Y: K2, K3 i L1**, pod warunkiem poprawności stanu prezentacji.
2. Nie. **L2 nie jest na liście nadrzędnej**. Zawężenie wybiera podzbiór, a nie dodaje nowej klatki. Należy zweryfikować wskazanie w metadanych.
3. Nie. Znamy zakres **adnotacji**, a nie zawartość ani interpretację K2.

To ćwiczenie z fikcyjnymi identyfikatorami, bez obrazów klinicznych.

Źródło: [DICOM PS3.3, C.10.5 Graphic Annotation Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.10.5.html).
