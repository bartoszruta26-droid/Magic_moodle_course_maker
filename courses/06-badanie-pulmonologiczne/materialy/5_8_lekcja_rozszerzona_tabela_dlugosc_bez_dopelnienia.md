# 5.8. Rozszerzona tabela DICOM: początek klatki to nie jej długość

**Cel:** na schemacie zakodowanej serii odróżnisz przesunięcie nagłówka fragmentu od długości zakodowanych danych klatki i sprawdzisz wpływ bajtu dopełnienia.

## Teoria

W poprzedniej lekcji podstawowa tabela przesunięć wskazywała początki klatek. Rozszerzona tabela (Extended Offset Table, 7FE0,0001) ma odrębne pole długości (7FE0,0002). Rozpatrujemy dozwolony przypadek: otoczkowane dane pikseli, każda klatka w osobnym pojedynczym fragmencie i pusty element podstawowej tabeli. Rozszerzona tabela, jeśli jest obecna, nie jest pusta. Przesunięcie liczy się do znacznika elementu fragmentu od znacznika pierwszego fragmentu. Długość klatki nie liczy ani nagłówka elementu, ani końcowego bajtu dopełnienia. Dlatego nieparzysta długość klatki i parzysta długość wartości fragmentu mogą być poprawne jednocześnie.

## Przykład rozwiązany

Na papierze zapisz trzy fikcyjne klatki długości 19, 12 i 17 bajtów. Przyjmujemy po 8 bajtów na nagłówek elementu i po 1 bajcie dopełnienia po nieparzystej długości. Klatka 1 zajmuje 8 + 19 + 1 = 28 bajtów, klatka 2 zajmuje 8 + 12 = 20, a klatka 3 zajmuje 8 + 17 + 1 = 26. Tabela przesunięć zawiera **0, 28, 48**. Tabela długości zawiera **19, 12, 17**. Przy klatce 2 dane zaczynają się na bajcie 28 + 8 = 36 (licząc od zera); odczyt 12 bajtów kończy się przed bajtem 48, gdzie zaczyna się nagłówek klatki 3.

## Ćwiczenie samodzielne

Zmień długości trzech klatek na 10, 15 i 8 bajtów. Zapisz obie tabele. Gdzie zaczynają się dane klatki 2 i który bajt jest jej dopełnieniem? Czy możesz wpisać tę samą rozszerzoną tabelę, jeśli klatka 2 zostanie rozbita na dwa fragmenty?

## Odpowiedź i uzasadnienie

Przesunięcia to **0, 18, 42**, bo pierwszy fragment zajmuje 8 + 10 = 18, a drugi 8 + 15 + 1 = 24 bajty. Długości to **10, 15, 8**. Dane klatki 2 zaczynają się na bajcie **26** i zajmują bajty 26–40; dopełnienie to bajt **41**. Rozbita klatka 2 narusza warunek jednego fragmentu na klatkę, więc nie użyjemy tej rozszerzonej tabeli. Same liczby nie mówią nic o jakości obrazu ani o znaczeniu klinicznym klatki.

Źródło: [DICOM PS3.3, C.7.6.3, tabela C.7-11a i sekcja C.7.6.3.1.8](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.7.6.3.html).
