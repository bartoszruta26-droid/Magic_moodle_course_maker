# 5.6. Grubość rekonstrukcji TK i uśrednianie objętości częściowej

**Cel (25 minut):** uczestnik wyjaśnia, dlaczego mała struktura może mieć inny kontrast w grubszej warstwie mimo niezmienionej budowy, oraz rozpoznaje ograniczenie porównań obrazów.

## Teoria
W obrazie TK poszczególne elementy reprezentują pewną objętość tkanki. Jeżeli obejmuje ona więcej niż jeden rodzaj tkanki, wartość może odzwierciedlać ich wspólny wkład. To efekt objętości częściowej (partial volume). Grubość rekonstruowanej warstwy jest jednym z czynników wpływających na ten efekt, obok rozmiaru elementów obrazu, geometrii, algorytmu rekonstrukcji i szumu. Cienka warstwa może ułatwiać rozróżnienie drobnych struktur, ale jakość obrazu ma także inne ograniczenia.

Zmiana widoczności granicy między seriami nie jest sama w sobie dowodem zmiany rozmiaru ani zaniku struktury.

## Rozwiązany przykład
Narysuj cztery równe pola leżące jedno za drugim w kierunku grubości. Trzy mają wartość 0, jedno 8. W uproszczonym modelu warstwy obejmującej wszystkie pola, przy równej wadze, średnia to (0+0+8+0)/4=2. W oddzielnym cienkim polu wartość wynosi 8. Obiekt w modelu pozostał taki sam; zmieniła się objętość uśredniania. Liczby są umownymi jednostkami, nie HU ani rekonstrukcją rzeczywistej TK.

## Warsztat samodzielny
Na kartce odwzoruj poniższe fikcyjne kolumny. Zapisz średnią dla grupy czterech pól oraz największą wartość widoczną przy odczytaniu osobnych pól.

| Karta | Cztery pola |
|---|---|
| A | 0, 0, 12, 0 |
| B | 0, 6, 6, 0 |
| C | 3, 3, 3, 3 |
| D | 0, 0, brak, 0 |

1. Oblicz średnią i maksimum dla A–C.
2. Jeśli masz tylko średnią 3, czy możesz odróżnić A od B albo C?
3. Dwa fikcyjne widoki tej samej nieruchomej struktury: w jednym odczytano A jako oddzielne pola, w drugim jako grupę. Co zmieniło się w opisie, a co pozostało takie samo?
4. Dlaczego karta D nie pozwala obliczyć pełnej średniej? Jak opisać porównanie obrazów, jeśli brakuje informacji o grubości i algorytmie?

## Odpowiedzi
- A: średnia 3, maksimum 12; B: średnia 3, maksimum 6; C: średnia 3, maksimum 3.
- Sama średnia nie odróżnia tych rozkładów. Uśrednianie może ukryć granice.
- Zmieniło się grupowanie oraz widoczna wartość maksymalna (12 vs 3 w modelu); rzeczywisty papierowy rozkład A jest identyczny.
- Brakujące pole nie jest zerem. Niepełna dokumentacja pozwala opisać różnicę widoku, lecz nie potwierdzić zmiany struktury. Porównanie klinicznego obrazu wymaga uwzględnienia parametrów i oceny radiologa.

## Źródła i granice
- [RSNA QIBA, Lung Nodule Assessment in CT Screening Profile (2017), część dotycząca rekonstrukcji](https://qibawiki.rsna.org/images/f/fb/QIBA_CT_Vol_LungNoduleAssessmentInCTScreening_2017.07.rev15.pdf#page=21).
- [ACR–SPR–STR, Practice Parameter for HRCT of the Lungs](https://gravitas.acr.org/PPTS/DownloadPreviewDocument?DocId=83&ReleaseId=2).
Sprawdzono 23.12.2026. Średnia arytmetyczna to celowo uproszczony model efektu, nie algorytm rekonstrukcji rzeczywistego aparatu. Lekcja nie obejmuje ustawiania aparatu, ekspozycji, interpretacji obrazów pacjentów ani doboru badań.
