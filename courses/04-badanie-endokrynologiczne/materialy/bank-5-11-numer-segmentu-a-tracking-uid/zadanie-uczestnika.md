# Moduł 5.11. Numer segmentu a identyfikator śledzenia DICOM

**Cel:** rozróżnić numer używany w jednej instancji DICOM SEG od identyfikatora służącego do śledzenia cechy między instancjami. Zadanie: 8 punktów.

## Teoria

`Segment Number` identyfikuje segment w obrębie jednej instancji SEG: dwie instancje mogą niezależnie używać tego samego numeru. `Tracking UID` identyfikuje śledzoną cechę, także między obiektami. `Tracking ID` to tekstowa etykieta śledzenia; nie należy mylić jej z `Segment Label`, zwykłą etykietą segmentu. W tym makrze obecność któregokolwiek z pary `Tracking ID` i `Tracking UID` wymaga obecności drugiego; oba mogą być niepodane.

## Rozwiązany przykład

W instancji K segment 1 ma parę „Znacznik A” / U-A. W instancji L segment 3 ma tę samą parę. Numery 1 i 3 to odwołania lokalne, a zgodny U-A pozwala powiązać zapis śledzenia. Nie dowodzi to, że dwa obrysy mają tę samą geometrię. Wszystkie wartości U-… są umownymi skrótami, nie dosłownymi wartościami pola DICOM.

## Zadanie

Porównujesz cztery wiersze z fikcyjnego eksportu fantomu. Tabela zawiera tylko potrzebne wycinki dwóch instancji.

| Instancja | Numer segmentu | Segment Label | Tracking ID | Tracking UID |
| --- | ---: | --- | --- | --- |
| M | 2 | Obszar | Region P | U-P |
| N | 2 | Obszar | Region Q | U-Q |
| N | 4 | Obrys P | Region P | U-P |
| N | 5 | Inny obrys | Region R | nie podano |

1. Który segment w N odpowiada zapisowi śledzenia segmentu 2 z M? Podaj pole i wartość.
2. Dlaczego segment 2 w N nie jest tym dopasowaniem, mimo zgodnego numeru i napisu „Obszar”?
3. Czego brakuje w wierszu segmentu 5? Czym ten wiersz różni się od sytuacji, w której nie zapisano obu pól?
4. Czy z poprawnego dopasowania można wywnioskować, że obrysy są identyczne? Podaj jeden rodzaj informacji potrzebnej do sprawdzenia tego twierdzenia.

Materiał uczy czytania metadanych. Nie zawiera danych osoby ani przesłanek do rozpoznania.
