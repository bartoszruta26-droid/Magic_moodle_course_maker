# 5.11. Odwrócenie skali szarości nie zmienia zapisanych pikseli

**Cel:** przewidzisz względną jasność dwóch syntetycznych pól po zmianie `Presentation LUT Shape`, zachowując rozróżnienie między danymi obrazu i sposobem wyświetlenia.

## Teoria

W module Softcopy Presentation LUT DICOM pole `Presentation LUT Shape (2050,0020)` opisuje etap prezentacji obrazu. Przy `IDENTITY` nie odwracamy relacji jasności wynikającej z wcześniejszego przekształcenia. Przy `INVERSE` znaczenie krańców jasności zamienia się: to, co odpowiadało ciemniejszemu końcowi, odpowiada jaśniejszemu. To etap po wcześniejszym przekształceniu, np. po wyborze okna VOI. W tym ćwiczeniu nie zapisujemy nowego obrazu, tylko zmieniamy sposób wyświetlenia tej samej macierzy.

## Przykład rozwiązany

Po wcześniejszym przekształceniu pole A ma wartość 40, B ma 160, w tym samym zakresie wyjściowym. W wersji `IDENTITY` A jest ciemniejsze od B. W wersji `INVERSE` A jest jaśniejsze od B. Nie pisz „wartość w A wzrosła”: zmieniła się relacja jasności na ekranie, nie dane obrazu.

## Zadanie samodzielne

Z dwóch syntetycznych kart wyświetlasz ten sam obraz. Po wcześniejszym przekształceniu trzy pola X, Y, Z mają odpowiednio **20, 100, 220**. Karta 1 używa `IDENTITY`, karta 2 `INVERSE`. Przyjmij, że ekran rozróżnia wszystkie trzy jasności.

1. Uporządkuj pola od najciemniejszego do najjaśniejszego w obu kartach.
2. Czy zamiana kolejności dowodzi, że zapisano inne wartości pikseli?
3. Co należy sprawdzić, zanim porównasz jasności z dwóch zrzutów?

## Odpowiedź i uzasadnienie

Karta 1: **X, Y, Z**. Karta 2: **Z, Y, X**. Sama zamiana nie dowodzi zmiany danych; w przykładzie zmieniono jedynie etap prezentacji. Sprawdź tożsamość obrazu, regułę prezentacji i wcześniejsze przekształcenia, w tym wybrane okno. Nie wyciągaj wniosków z samej jasności bez tej informacji. To ćwiczenie z metadanych i syntetycznych pól, nie interpretacja obrazu klinicznego.

Źródło: [DICOM PS3.3, C.11.6 — Softcopy Presentation LUT Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.6.html).
