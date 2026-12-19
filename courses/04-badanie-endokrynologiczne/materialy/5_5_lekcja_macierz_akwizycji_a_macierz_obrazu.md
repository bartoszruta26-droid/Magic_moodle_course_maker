# Lekcja 5.5: macierz akwizycji a macierz gotowego obrazu MRI

**Cel:** rozróżnić liczbę niezależnie zebranych danych od liczby pikseli po rekonstrukcji i nie wyciągać wniosku o rozdzielczości wyłącznie z rozmiaru gotowego obrazu.

## Teoria

Macierz akwizycji opisuje rozmiar danych zebranych przed rekonstrukcją. Macierz obrazu opisuje liczbę pikseli po rekonstrukcji. Obraz można zapisać na gęstszej siatce bez zebrania nowych danych. Przy tym samym polu widzenia więcej pikseli oznacza wtedy mniejszy odstęp na siatce obrazu, lecz nie gwarantuje rozróżnienia mniejszych detali. Rzeczywista rozdzielczość zależy też od sposobu zebrania i przetworzenia sygnału.

## Przykład rozwiązany

Fikcyjny obraz obejmuje 200 mm w jednej osi. Rozmiar zebranych danych w tej osi to 100. Z tych samych danych zapisano obraz na siatce o 100 i 200 kolumnach. Umowny odstęp pikseli wynosi 200/100 = 2 mm i 200/200 = 1 mm. Drugi obraz ma drobniejszą siatkę, ale w obu użyto tej samej akwizycji. Nie ma podstaw do twierdzenia, że rzeczywista rozdzielczość podwoiła się.

## Zrób samodzielnie

Wszystkie wartości są wymyślone. Rozpatruj tylko tę samą oś, a pola widzenia na rysunkach odnoszą się do tego samego obszaru.

| Karta | Pole widzenia | Rozmiar macierzy akwizycji w osi | Kolumny obrazu w osi |
| --- | ---: | ---: | ---: |
| A | 240 mm | 120 | 120 |
| B | 240 mm | 120, te same dane co A | 240 |
| C | 240 mm | nie podano | 240 |

1. Oblicz odstęp pikseli na gotowym obrazie w każdej karcie.
2. Czy w B zebrano dwa razy więcej danych niż w A? Co rzeczywiście podwojono?
3. Czy z identycznego odstępu pikseli można stwierdzić, że B i C miały tę samą akwizycję i rozróżniają równie drobne elementy? Jakiej informacji brakuje?

## Odpowiedź i uzasadnienie

A: 2 mm; B i C: po 1 mm na siatce gotowego obrazu. W B podwojono liczbę kolumn, nie liczbę zebranych danych. C nie ujawnia macierzy akwizycji, a nawet zgodna macierz nie przesądzałaby o rzeczywistej zdolności rozróżniania szczegółów. W porównaniu trzeba uwzględnić warunki zapisu i rekonstrukcji, zamiast kierować się samą liczbą pikseli.

**Źródła:** [DICOM PS3.3, moduł MR i pole Acquisition Matrix](https://dicom.nema.org/medical/dicom/2020c/output/chtml/part03/sect_C.8.3.html) oraz [ACR, Glossary of MRI Terms](https://cs.acr.org/-/media/ACR/Files/Radiology-Safety/MR-Safety/MRGlossary.pdf#page=1). To zadanie o odczycie metadanych fikcyjnego obrazu, nie o ustawianiu aparatu ani diagnozowaniu.
