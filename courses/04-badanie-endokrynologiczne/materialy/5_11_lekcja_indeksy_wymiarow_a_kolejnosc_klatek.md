# 5.11. Indeksy wymiarów a kolejność zapisania klatek

**Cel:** w fikcyjnej tablicy obrazów wieloklatkowych uporządkować klatki według wymiarów logicznych, nie myląc indeksów z parametrami fizycznymi.

## Teoria

W obiekcie DICOM wieloklatkowym kolejność zapisu klatek nie musi być kolejnością ich prezentacji. W module wymiarów sekwencja `Dimension Index Sequence` podaje, co oznacza kolejne miejsce w krotce `Dimension Index Values`. Pierwszy wymiar zmienia się najwolniej, czyli w prostym uporządkowanym widoku najpierw tworzy grupy. Same indeksy są liczbami porządkowymi, a nie odczytami wskazanych atrybutów: drugi indeks czasu echa nie znaczy 2 ms.

Jeśli dwie klatki mają identyczny zestaw indeksów, ten zestaw sam nie ustala ich kolejności względem siebie. Nie stanowi też samodzielnego dowodu, że klatki są identyczne.

## Przykład rozwiązany

Fikcyjna sekwencja podaje najpierw **pozycję**, potem **czas echa**. W tym modelu indeksy echa 1 i 2 odpowiadają wartościom zapisanym w odrębnym polu: 7 i 19 ms.

| Numer zapisu | Indeksy (pozycja, echo) |
|---|---|
| 1 | (2, 1) |
| 2 | (1, 2) |
| 3 | (1, 1) |
| 4 | (2, 2) |

Przy grupowaniu według pozycji i porządku echa w grupie otrzymujemy **3, 2, 1, 4**, a nie 1, 2, 3, 4. Klatka nr 2 ma echo 19 ms z odrębnego pola, nie 2 ms z indeksu.

## Praktyka samodzielna

W drugim fikcyjnym obiekcie kolejność wymiarów to **echo, pozycja**. Czasy zapisane w polu echa to 8 ms dla indeksu 1 i 22 ms dla indeksu 2. Klatki występują w zapisie w kolejności A, B, C, D, E:

| Klatka | Indeksy (echo, pozycja) |
|---|---|
| A | (2, 1) |
| B | (1, 2) |
| C | (1, 1) |
| D | (2, 2) |
| E | (1, 2) |

1. Uporządkuj grupy z użyciem krotek. Zaznacz, gdzie porządek jest nierozstrzygnięty.
2. Jaki czas echa odczytasz dla klatki A, a co mówi jej drugi indeks?
3. Czy identyczna krotka pozwala usunąć jedną z klatek B i E jako duplikat?

## Odpowiedź i uzasadnienie

1. **C, {B, E}, A, D**. Najpierw echo 1, później echo 2; w każdej grupie rośnie indeks pozycji. B i E mają tę samą krotkę, więc ta informacja nie ustala kolejności wewnątrz nawiasu.
2. **22 ms**, z odrębnego pola przypisanego do echa 2 w tym fikcyjnym zestawie. Drugi indeks A to pozycja porządkowa 1, nie odległość 1 mm.
3. **Nie.** Wspólna krotka może oznaczać, że w indeksie nie uwzględniono cechy odróżniającej klatki. Do ustalenia duplikatu potrzeba niezależnego dowodu, nie samej krotki.

Ćwiczenie dotyczy metadanych i nie wymaga obrazów ani wnioskowania klinicznego.

**Źródło:** [DICOM PS3.3, C.7.6.17 i C.7.6.17.1, Multi-frame Dimension Module](https://dicom.nema.org/medical/DICOM/current/output/chtml/part03/sect_C.7.6.17.html).
