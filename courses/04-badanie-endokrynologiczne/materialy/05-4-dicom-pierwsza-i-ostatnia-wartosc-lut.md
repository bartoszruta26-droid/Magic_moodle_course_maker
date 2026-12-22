# 5.4. Tabela mapowania DICOM: nie zaczynaj od indeksu równego wartości piksela

**Cel:** przypiszesz fikcyjne wartości zapisane do właściwych pozycji tabeli i zauważysz wartości poza zakresem pojedynczego mapowania.

## Teoria

W wariancie Real World Value Mapping z tablicą LUT pierwsza wartość zapisana określa pierwszy element tablicy, a ostatnia wskazuje jej końcowy element. Granice są włączone: liczba elementów to ostatnia minus pierwsza plus jeden. Dla indeksowania od zera odejmujemy pierwszą wartość zapisaną od wartości, którą odczytujemy. Każdy element mapowania ma własny zakres i oznaczenie jednostek. Nie zgadujemy wyniku ani jednostki dla piksela spoza zakresu tego elementu.

## Rozwiązany przykład

W fikcyjnym wpisie pierwsza wartość zapisana to 20, ostatnia 22, a tablica to [1,2; 1,5; 1,9] w umownej jednostce. Wartość 21 ma indeks 21 − 20 = 1, więc odpowiada jej **1,5**. Wartość 23 nie jest objęta tym wpisem; nie przypisujemy jej ostatniej pozycji tablicy. Jeśli dostępne są inne mapowania, ich zastosowanie wymaga osobnego sprawdzenia.

## Zadanie

Karta ma pierwszą wartość 100, ostatnią 103 i tablicę [7; 8; 11; 15]. Podaj oczekiwaną długość tablicy oraz wyniki dla wartości zapisanych 100, 103 i 99. Czy z samej tablicy można nazwać jednostkę wyniku?

## Odpowiedź i uzasadnienie

Oczekujemy **103 − 100 + 1 = 4** elementów. Wartość 100 to indeks 0, więc wynik to **7**. Wartość 103 to indeks 3, więc wynik to **15**. Wartość 99 jest poniżej zakresu: ten wpis nie daje wyniku. Jednostki szukamy w `Measurement Units Code Sequence`, nie w samych liczbach. Nie są to dane medyczne ani interpretacja obrazu.

Źródło: [DICOM PS3.3, C.7.6.16.2.11.1.1: Real World Value Mapping Sequence](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html).
