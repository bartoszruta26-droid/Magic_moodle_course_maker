# Lekcja 5.11. To samo badanie nie musi oznaczać tego samego układu współrzędnych

**Cel:** Z fikcyjnych oznaczeń serii ustalisz, kiedy wolno porównać położenia bez przeliczania układu, a kiedy danych do porównania brakuje.

## Teoria

Identyfikator badania grupuje serie jako część jednego badania. Nie jest jednak identyfikatorem przestrzennego układu odniesienia. DICOM używa do tego odrębnego pola **Frame of Reference UID**. Dwie serie mogą mieć wspólny układ, ale to nie znaczy jeszcze, że dwa wybrane przekroje leżą w tej samej płaszczyźnie. Do takiego porównania potrzeba także położenia i orientacji obrazu. Gdy układy są różne lub nieznane, sam zapis „12 mm” w obu seriach nie wystarcza: mogą to być odległości od różnych początków. Niezależnie potwierdzone dopasowanie przestrzenne może umożliwić przeliczenie, ale nie odtwarzamy go z nagłówka badania.

## Przykład rozwiązany

W fikcyjnym badaniu X dwie serie mają układ F. Ich papierowe przekroje są równoległe i leżą na 10 mm oraz 14 mm na tej samej osi. Leżą w różnych płaszczyznach, oddalonych o 4 mm. Trzecia seria również należy do X i ma liczbę 10 mm, lecz jej układ to G. Bez informacji o relacji F–G nie stwierdzimy, że jej przekrój pokrywa się z pierwszym.

## Ćwiczenie samodzielne

W tabeli nie ma plików obrazowych. Litery są umownymi etykietami. Dla par we wspólnym układzie orientacja i oś są zgodne; żadnego przeliczenia między różnymi układami nie podano.

| Seria | Badanie | Układ | Położenie na zapisanej osi |
|---|---|---|---:|
| A | X | F | 12 mm |
| B | X | G | 12 mm |
| C | X | F | 16 mm |
| D | X | brak wpisu | 12 mm |
| E | X | F | 12 mm |

1. Która seria na pewno ma ten sam poziom przekroju co A w tej makiecie?
2. O ile i w jakim kierunku na zapisanej osi różnią się A i C?
3. Czy B lub D można dopasować do A na podstawie wspólnego badania i tej samej liczby? Wyjaśnij oddzielnie oba przypadki.

## Odpowiedź i uzasadnienie

1. **E**: wspólny układ F, zgodna orientacja i ten sam poziom 12 mm.
2. **C jest o 4 mm dalej w dodatnim kierunku zapisanej osi** (16 − 12). Wspólny układ pozwala porównać wartości, ale nie czyni ich równymi.
3. **B:** wiadomo, że układ jest inny, brak przeliczenia. **D:** układ jest nieznany. W obu przypadkach wniosek pozostaje nierozstrzygnięty, ale należy zapisać inny powód. Zgodność płaszczyzn w makiecie niczego nie dowodzi o zmianie anatomicznej.

[Program kursu](../course.md) · [DICOM PS3.3: moduł układu odniesienia](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.4.html#sect_C.7.4.1).
