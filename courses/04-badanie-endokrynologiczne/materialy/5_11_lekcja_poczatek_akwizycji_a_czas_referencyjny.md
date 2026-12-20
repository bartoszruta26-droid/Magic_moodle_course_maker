# 5.11. Lekcja: początek akwizycji a czas reprezentujący klatkę

**Cel:** porównać dwa znaczniki czasu klatki DICOM i nie traktować ich zamiennie.

## Teoria

`Frame Acquisition DateTime` opisuje chwilę rozpoczęcia zbierania danych do danej klatki. `Frame Reference DateTime` opisuje chwilę uznaną za najbardziej reprezentatywną dla danych tej klatki. Drugi znacznik nie musi być początkiem, końcem ani połową akwizycji. Różnica tych znaczników nie mówi, ile trwała akwizycja. Jeśli potrzebny jest czas trwania, to odrębna informacja, na przykład `Frame Acquisition Duration`, o ile została podana i jej znaczenie odpowiada danemu typowi zapisu.

## Przykład rozwiązany

Na papierowej karcie początek przypada o **10:00:02**, a chwila referencyjna o **10:00:07**. Drugi znacznik leży **5 s po początku**. To nie znaczy, że zbieranie danych trwało 5 s ani że 10:00:07 to koniec. Na karcie nie ma informacji o czasie trwania.

## Zadanie do samodzielnego wykonania

Porównaj trzy fikcyjne klatki z tego samego dnia, strefy i modelowego zegara:

| Klatka | Początek akwizycji | Czas referencyjny |
|---|---|---|
| A | 10:00:04 | 10:00:09 |
| B | 10:00:06 | 10:00:08 |
| C | 10:00:07 | brak |

1. Uporządkuj A i B według początku, a potem według czasu referencyjnego.
2. Oblicz dla A i B odstęp od początku do czasu referencyjnego. Czy wiesz, która akwizycja trwała dłużej?
3. Czy można przypisać C czas referencyjny 10:00:07 tylko dlatego, że znamy początek?

## Odpowiedź i uzasadnienie

1. Według początku **A → B**, według chwili referencyjnej **B → A**. Obie kolejności odpowiadają na różne pytania.
2. **A: 5 s; B: 2 s.** Są to odstępy do znacznika referencyjnego, nie czasy trwania. Bez osobnej informacji o czasie trwania nie porównamy długości akwizycji.
3. **Nie.** Zanotuj brak czasu referencyjnego. Znany początek nie zastępuje wartości innego pola.

Nie używamy obrazów medycznych. Karta ćwiczy czytanie metadanych, nie ocenę kliniczną.

**Źródło:** DICOM PS3.3, [C.7.6.16.2.2: parametry i czas odniesienia klatki](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.2).
