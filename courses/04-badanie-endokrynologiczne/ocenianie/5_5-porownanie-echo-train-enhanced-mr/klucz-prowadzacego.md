# 5.5 · Klucz: zakres liczników Enhanced MR

| Klatka | Linie na pobudzenie (0018,0091) | Echa RF dla klatki (0018,9240) | Pole gradientowe (0018,9241) |
|---|---:|---:|---:|
| A, jedna z trzech | 6 | 2 | 0 |
| B, jedna | 6 | 6 | 0 |

W A sześć linii rozdzielono po dwie między trzy klatki. W B wszystkie należą do jednej. Zgodna kolumna 6 zachowuje liczbę linii na pobudzenie, ale nie wskazuje liczby ech dla klatki, rodzaju ech ani sposobu przypisania linii do klatek. Nie można z niej odtworzyć dwóch pominiętych pól.

Tabela opisuje wartości oczekiwane z opisu fikcyjnych przebiegów. W sprawdzanym rekordzie B brak pola należy odnotować jako brak wymaganego elementu w pełnym zapisie klatki `ORIGINAL`, a nie jako odczytane zero. Jawne zero w tym tagu wskazywałoby klatkę z samych ech RF. Opis ćwiczenia pozwala przewidzieć oczekiwaną wartość, lecz nie naprawia eksportu ani zapisu źródłowego.

## Kryteria (8 pkt)

- 1 pkt: 6 linii na pobudzenie w A i B.
- 2 pkt: po 1 pkt za RF = 2 dla A oraz RF = 6 dla B.
- 1 pkt: jawne gradientowe 0 w obu oczekiwanych wpisach.
- 2 pkt: odrzucenie wniosku o tej samej liczbie ech (1 pkt) i wyjaśnienie utraty zakresu klatki lub rodzaju ech (1 pkt).
- 2 pkt: brak nie zastępuje odczytanego 0 (1 pkt) i wskazano wymaganie dla `ORIGINAL` w protokole (1 pkt).

Źródło: [DICOM PS3.3, C.8.13.5.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.2.html).
