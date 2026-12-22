# 5.5. Numer pozycji czasowej nie jest czasem w sekundach

**Cel:** rozróżnić kolejność obrazów, zaplanowaną liczbę pozycji czasowych i odstęp między obrazami w klasycznym module MR DICOM.

## Teoria
`Temporal Position Identifier (0020,0100)` opisuje kolejność w zestawie dynamicznym lub funkcjonalnym. `Number of Temporal Positions (0020,0105)` opisuje liczbę pozycji zaplanowanych, nie potwierdza kompletu w przekazanym wyciągu. `Temporal Resolution (0020,0110)` mówi o odstępie czasowym między obrazami, nie jest numerem pozycji ani godziną rozpoczęcia badania. Wszystkie trzy pola są opcjonalne w omawianym module; brak wartości nie oznacza zera.

## Przykład rozwiązany
W papierowym modelu A i B są po cztery pozycje, z pełnym zapisem. Pokazano obraz z pozycji 3 w każdej serii. Niezależnie udokumentowany stały odstęp w A wynosi 5 s, a w B 8 s. Od środka pierwszej pozycji do środka trzeciej mijają dwa odstępy: 10 s w A i 16 s w B. Ta sama etykieta „3” nie daje tego samego czasu od początku. Rachunek jest dozwolony, bo w tym przykładzie znamy wspólny sposób liczenia pozycji i stały odstęp.

## Zadanie
Fikcyjny wyciąg C pokazuje pozycje 1, 2 i 4. Pole liczby zaplanowanych pozycji zawiera 4, ale nie podano odstępu ani znaczników czasu. Czy masz dowód, że przekazano wszystkie pozycje? Czy możesz wpisać, że między pozycją 1 i 4 minęły 3 sekundy? Co sprawdzisz przed porównaniem serii?

## Odpowiedź i uzasadnienie
W wyciągu brakuje pozycji 3; zapis planowanej liczby nie wyjaśnia, czy nie została pozyskana, czy pominięto ją w przekazaniu. Bez odstępu lub wiarygodnych czasów nie wpisuję liczby sekund. Sprawdzam pełny zestaw, przypisanie pozycji do obrazów oraz dane o czasie, zamiast uzupełniać brak numerem z kolejności. Nie wnioskuję też o czasie trwania całego badania z różnicy pomiędzy pozycjami.

Ćwiczenie na fikcyjnych danych, bez oceny obrazu lub ustawiania aparatu. [DICOM PS3.3, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
