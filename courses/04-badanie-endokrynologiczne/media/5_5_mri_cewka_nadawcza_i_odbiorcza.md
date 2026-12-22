# 5.5 · Cewka nadaje czy odbiera? Dwie role w opisie MRI

**Cel:** porównasz pola cewki nadawczej i odbiorczej w trzech fikcyjnych rekordach MRI i nazwiesz granicę wniosku. Nie są to dane ani obrazy pacjenta.

## Teoria

W uproszczeniu tor nadawczy wytwarza impuls radiowy, a tor odbiorczy rejestruje sygnał z badanego obszaru. Opis tych ról w klasycznym module DICOM MR Image ma dwa osobne pola: `Transmit Coil Name (0018,1251)` dla cewki nadawczej i `Receive Coil Name (0018,1250)` dla odbiorczej. Oba są tu opcjonalne (typ 3). Puste pole mówi, że z tego opisu nie odczytasz nazwy danej cewki, nie że cewki nie użyto. Wartości są nazwami, nie oceną jakości obrazu.

## Przykład rozwiązany

Rekord A ma `Transmit = T-A`, `Receive = R-A`. Rekord B ma `Transmit = T-A`, `Receive = R-B`. W metadanych zgadza się nazwa cewki nadawczej, ale różni się nazwa odbiorczej. Nie możesz zamienić tych dwóch porównań ani założyć, że wszystkie pozostałe warunki były równe. Nazwy są fikcyjne.

## Ćwiczenie samodzielne

| Rekord | Transmit Coil Name | Receive Coil Name |
|---|---|---|
| K | T-2 | R-3 |
| L | T-4 | R-3 |
| M | brak pola | R-3 |

1. Co w opisach K i L jest wspólne, a co się różni?
2. Czy możesz z tabeli ustalić, czy M ma ten sam opis cewki nadawczej co K?
3. Czy z tabeli wynika, że obrazy K, L i M mają tę samą jakość?

## Odpowiedź i uzasadnienie

1. K i L podają tę samą nazwę odbiorczą, R-3, lecz różne nazwy nadawcze, T-2 i T-4. Nie zamieniaj ról.
2. Nie. W M nie ma nazwy nadawczej. Oznacz ją jako nieustaloną na podstawie tego rekordu; nie kopiuj wartości z K i nie zamieniaj braku na „nie użyto”.
3. Nie. Tabela nie zawiera obrazów ani weryfikacji warunków ich wykonania. Podobieństwo metadanych w jednym polu nie daje oceny obrazu ani rozpoznania. Jeśli potrzebna jest porównywalność, sprawdzenie pełnej dokumentacji i obrazów należy do zespołu oceniającego badanie.

Źródło: [DICOM PS3.3, C.8.3.1, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
