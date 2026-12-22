# 5.5 · Enhanced MR: odczyt dla całego pobudzenia a odczyt dla jednej klatki

**Cel:** rozpoznasz, który licznik obejmuje wszystkie linie z jednego pobudzenia, a który dotyczy ech użytych w bieżącej klatce.

## Teoria

W Enhanced MR Image te trzy pola grupy **MR Timing and Related Parameters** mają różny zakres:

| Pole | Tag | Co opisuje |
|---|---|---|
| Echo Train Length | (0018,0091) | Liczbę zebranych linii przestrzeni k na pobudzenie tej samej objętości, niezależnie od liczby korzystających z nich klatek. |
| RF Echo Train Length | (0018,9240) | Liczbę ech RF przypadających na pobudzenie dla bieżącej klatki. Wartość 0 oznacza klatkę z samych ech gradientowych. |
| Gradient Echo Train Length | (0018,9241) | Liczbę ech gradientowych na echo RF, w zakresie bieżącej klatki i pobudzenia. Wartość 0 oznacza klatkę z samych ech RF. |

To liczniki, nie czasy w milisekundach. Nie sumuj dwóch pól klatki, żeby odtworzyć pole całego pobudzenia. Dla klatki oznaczonej jako `ORIGINAL` wszystkie trzy pola są wymagane. Brak pola w wyciągu danych nie oznacza zera: najpierw sprawdź pełny zapis.

## Rozwiązany przykład

W modelu A jedno pobudzenie daje cztery echa spinowe, po jednej linii dla każdej z czterech klatek. Rozpatrywana klatka ma wartości `4 / 1 / 0` w kolejności z tabeli. W modelu B takie samo łączne cztery linie trafiają do jednej klatki, dając `4 / 4 / 0`. Zgodne pierwsze pole nie oznacza, że klatki użyły tej samej liczby ech. W A dodanie pól klatki daje 1, nie 4.

## Zadanie

Porównaj trzy fikcyjne wyciągi pól z klatek `ORIGINAL`: X = `6 / 2 / 0`, Y = `6 / 0 / 2`, Z = `6 / brak pola / 2`.

1. Czy X i Y mają tyle samo linii na pobudzenie? Czy są tego samego rodzaju?
2. Czy można zastąpić brakujące pole Z zerem i zaliczyć Z do tego samego rodzaju co Y?
3. Czy z wartości 6 odczytasz czas echa?

## Odpowiedź i uzasadnienie

1. Tak, oba mają zapis 6 linii na pobudzenie. Nie są tego samego rodzaju: w X zerowy licznik gradientowy oznacza klatkę RF, w Y zerowy licznik RF oznacza klatkę gradientową.
2. Nie. Sprawdź pełną grupę atrybutów klatki. Jeżeli pola rzeczywiście nie ma, zapis nie spełnia tego wymagania dla `ORIGINAL`; nie ustalaj typu przez wpisanie zera.
3. Nie. 6 jest liczbą linii, nie wartością czasu. Do odczytu czasu potrzebne jest właściwe pole czasowe, np. Effective Echo Time w grupie MR Echo.

Źródła: [DICOM PS3.3, C.8.13.5.2 i C.8.13.5.2.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.2.html) oraz [C.8.13.5.4, MR Echo Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.4.html). Materiał dotyczy interpretacji metadanych, nie wyboru protokołu, rozpoznania ani leczenia.
