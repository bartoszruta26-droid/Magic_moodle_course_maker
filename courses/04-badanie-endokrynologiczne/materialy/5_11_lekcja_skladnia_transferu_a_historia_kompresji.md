# Moduł 5.11. Bieżące kodowanie DICOM a historia kompresji stratnej

**Cel:** odróżnić sposób zapisania obrazu w obecnym pliku od informacji o tym, czy obraz kiedykolwiek przeszedł kompresję stratną.

## Teoria

Składnia transferu mówi czytnikowi, jak odczytać bieżący zapis. Pole `Lossy Image Compression (0028,2110)` odpowiada na osobne pytanie o historię obrazu: `01` oznacza, że w pewnym momencie obraz przeszedł kompresję stratną; `00` deklaruje jej brak. Po ustawieniu `01` nie zmienia się go z powrotem na `00` tylko dlatego, że dane rozpakowano. Dekoder tworzy nieskompresowany zapis tego, co miał w pliku, ale nie odtwarza informacji utraconej w poprzednim kroku. Brak pola nie stanowi deklaracji `00`.

## Rozwiązany przykład

Syntetyczny obraz fantomu zapisano najpierw bez kompresji. Jego kopia została zakodowana stratnie i otrzymała `01`. Później tę kopię rozpakowano do nieskompresowanej składni transferu. W tym egzemplarzu nadal należy odczytać `01`. Bieżąca składnia może być taka sama jak w pierwszym zapisie fantomu, choć oba pliki nie mają tej samej historii obrazu.

## Zadanie samodzielne

Trzy fikcyjne pliki są obecnie nieskompresowane:

| Plik | Lossy Image Compression |
| --- | --- |
| A | 00 |
| B | 01 |
| C | nie podano |

1. Dla każdego pliku wpisz, co deklaruje metadana o przeszłej kompresji stratnej.
2. Operator chce uznać C za równoważny A, bo oba czyta ten sam dekoder. Wskaż lukę w rozumowaniu.
3. Jakiej dodatkowej informacji szukałbyś przed porównaniem C z pierwotnym obrazem fantomu?

## Odpowiedź i uzasadnienie

A deklaruje brak kompresji stratnej, B deklaruje jej wcześniejsze wystąpienie, a dla C historia nie wynika z tego pola. Wspólny dekoder potwierdza jedynie możliwość odczytu obecnego kodowania. Dla C można szukać pierwotnego egzemplarza lub wiarygodnego zapisu przekształceń i porównać dane pikseli po zdekodowaniu. Samo `00` też nie dowodzi identyczności pikseli z innym plikiem: obraz mógł przejść inne przekształcenia. Nie wnioskujemy z samej flagi o przydatności klinicznej.

Źródło: [DICOM PS3.3, C.7.6.1.1.5, Lossy Image Compression](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.html#sect_C.7.6.1.1.5). Przykłady nie zawierają danych osób ani obrazów klinicznych.
