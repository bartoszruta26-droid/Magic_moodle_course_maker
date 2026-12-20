# 5.11. Lekcja: odnośnik do obrazu a zachowanie położenia pikseli

**Cel:** sprawdzić, czy znacznik z obrazu źródłowego można przenieść pod te same współrzędne w obrazie po przetworzeniu.

## Teoria

W makrze DICOM *Derivation Image* wpis *Source Image Sequence* może wskazywać obraz użyty do utworzenia klatki pochodnej. To informacja o pochodzeniu, nie o geometrii. Osobne pole *Spatial Locations Preserved* opisuje, czy zachowano położenia pikseli źródłowych. W przykładach standardu korekta kontrastu bez przesunięcia pikseli może dać **YES**, a geometryczne odkształcenie projekcji **NO**. Dla projekcji obróconej o wielokrotność 90° lub odbitej, gdy przekształcenie da się ustalić z informacji o orientacji, przewidziano **REORIENTED_ONLY**. Pustego pola nie traktujemy jako **YES**.

## Przykład rozwiązany

Na papierowej siatce o szerokości 5 kolumn znacznik leży w wierszu 2, kolumnie 1. Karta A powtarza siatkę i tylko zmienia jasność pól, więc znacznik pozostaje w (2, 1). Karta B pochodzi z tej samej siatki, ale jest jej odbiciem lewo–prawo. W konkretnej, znanej transformacji kolumna zmienia się według reguły `6 − numer kolumny`: punkt przechodzi do **(2, 5)**. Ten sam odnośnik do źródła nie uzasadnia przeniesienia punktu bez przeliczenia.

## Ćwiczenie samodzielne

Punkt źródłowy to (3, 2), szerokość papierowej siatki to 5 kolumn. Wszystkie trzy karty wskazują to samo źródło.

| Karta | Deklaracja w metadanych | Dodatkowe dane |
| --- | --- | --- |
| C | YES | zmiana kontrastu bez zmiany położenia |
| D | REORIENTED_ONLY | podano odbicie lewo–prawo |
| E | brak wpisu | brak opisu przekształcenia |

1. Podaj położenie znacznika na C i D w tym modelu.
2. Czy można przypisać mu położenie na E tylko na podstawie wspólnego źródła? Napisz, jakiej informacji potrzebujesz.

## Odpowiedź i uzasadnienie

1. **C: (3, 2)**, bo współrzędne się nie zmieniły. **D: (3, 4)**, bo wiersz pozostaje ten sam, a nowa kolumna to `6 − 2 = 4`.
2. **Nie.** Odnośnik nie opisuje transformacji. Potrzebna jest potwierdzona informacja o zachowaniu geometrii albo dane wystarczające do przeliczenia położenia.

Używamy wyłącznie papierowych siatek. To ćwiczenie o metadanych, nie ocena obrazu klinicznego.

[Program kursu](../course.md) · [DICOM PS3.3, C.7.6.16.2.6: Derivation Image Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.6).
