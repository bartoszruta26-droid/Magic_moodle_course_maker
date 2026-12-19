# 5.4. Najmniejsza próbka a czarne lub białe pole

**Cel:** rozróżnić wartość zapisaną w obrazie DICOM od tego, jaki odcień przewiduje jego interpretacja fotometryczna.

## Teoria

Obraz monochromatyczny zawiera liczby. Atrybut DICOM `Photometric Interpretation` mówi, jak rozumieć prezentację tych liczb. Dla `MONOCHROME1` niski kraniec ma być prezentowany jako biały, dla `MONOCHROME2` jako czarny, z uwzględnieniem przekształcenia zakresu jasności (VOI). Oglądany wygląd może zależeć również od dodatkowego stanu prezentacji lub ustawień aplikacji. Nie ustalamy wyjściowych liczb na podstawie samego zrzutu ekranu.

W zadaniu używamy wyłącznie papierowej skali liniowej bez dodatkowych przekształceń. Jasność przedstawienia nie jest pomiarem anatomii.

## Przykład rozwiązany

Dwie plansze mają te same próbki skrajne, 0 i 100. Plansza A jest opisana jako `MONOCHROME1`, więc próbka 0 jest biała. Plansza B ma `MONOCHROME2`, więc próbka 0 jest czarna. W obu planszach zapisano **0**. Różny odcień wynika z reguły prezentacji, a nie z zamiany 0 na 100 w danych.

## Samodzielna praktyka

W czterech fikcyjnych kartach podano minimalną próbkę na prostym pasku jasności. Przypisz jej „białe”, „czarne” albo „nie można rozstrzygnąć”.

| Karta | Minimum | Interpretacja lub dostępna informacja |
|---|---:|---|
| C | 10 | `MONOCHROME1`, bez dodatkowych ustawień |
| D | 10 | `MONOCHROME2`, bez dodatkowych ustawień |
| E | 40 | `MONOCHROME1`, bez dodatkowych ustawień |
| F | nieznane | dostępny jest tylko biały prostokąt ze zrzutu ekranu |

Następnie odpowiedz: czy biały kraniec C i E dowodzi, że zapisano tę samą liczbę? Czy zestawienie C i D pozwala wnioskować o zmianie między badaniami?

## Odpowiedź i uzasadnienie

- **C: białe. D: czarne. E: białe.** W C i D identyczne minimum 10 otrzymuje inny odcień. W C i E biel przypada na minimum danej planszy, choć minima to odpowiednio 10 i 40.
- **F: nie można rozstrzygnąć znaczenia białego prostokąta.** Kolor jest widoczny, ale brak oryginalnego atrybutu i wartości. Nie wiadomo, czy to niski kraniec.
- C i D są fikcyjnymi obrazami z inną prezentacją; różnica odcienia nie pozwala wnioskować o zmianie badanej struktury.

**Źródło:** [DICOM PS3.3, C.7.6.3.1.2 — interpretacja fotometryczna](https://dicom.nema.org/medical/DICOM/current/output/chtml/part03/sect_C.7.6.3.html#sect_C.7.6.3.1.2).
