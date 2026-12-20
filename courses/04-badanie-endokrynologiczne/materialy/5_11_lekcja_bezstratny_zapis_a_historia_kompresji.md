# Lekcja 5.11. Bezstratny zapis maski a historia kompresji

**Cel:** rozpoznać, kiedy znacznik kompresji DICOM opisuje obraz źródłowy, a kiedy mówi o zapisie samej maski.

Uzupełnienie [modułu 5.11](../course.md). Używamy kart z fikcyjnymi zapisami, nie obrazów medycznych.

## Teoria

W DICOM SEG pole `Lossy Image Compression (0028,2110)` nie odpowiada jedynie na pytanie o bieżący sposób kodowania pliku. Jeśli którykolwiek obraz źródłowy ma znacznik `01` (historia kompresji stratnej), maska też musi mieć `01`, nawet gdy zapisano ją bezstratnie. Jeśli samą maskę zapisano w składni z kompresją stratną, również wymagane jest `01`. Zmiana zapisu na bezstratny nie kasuje wcześniejszego `01`.

Samo stworzenie segmentacji, czyli zaznaczenie wybranych obszarów, nie jest kompresją stratną w rozumieniu tego pola. Bez informacji o źródłach znacznik `01` nie mówi, gdzie doszło do kompresji; sam znacznik nie mierzy jakości maski.

## Przykład rozwiązany

Fikcyjna maska wykorzystuje dwa obrazy źródłowe. Pierwszy ma `00`, drugi `01`. Maska nie była nigdy kodowana stratnie. Mimo tego ma `01`, ponieważ drugi obraz ma taką historię. Bezstratny zapis maski nie zmienia historii jej źródeł.

## Zrób samodzielnie

Wpisz właściwy znacznik dla każdej karty:

| Karta | Znaczniki obrazów źródłowych | Zapis samej maski |
|---|---|---|
| A | 00, 00 | od początku bezstratny |
| B | 01, 00 | od początku bezstratny |
| C | 00, 00 | wcześniej stratny, obecna kopia bezstratna |

Czy z samego znacznika `01` można rozróżnić przypadki B i C?

## Odpowiedź i uzasadnienie

- **A: 00.** Ani źródła, ani historia zapisu maski nie wskazują kompresji stratnej. Samo utworzenie maski nie zmienia znacznika.
- **B: 01.** Wystarcza jeden obraz źródłowy z takim znacznikiem.
- **C: 01.** Bezstratna kopia nie zmienia faktu, że maska była wcześniej kodowana stratnie.
- **Nie.** B i C mają ten sam znacznik. Aby odróżnić te historie, potrzeba dodatkowych informacji o źródłach i kodowaniu. Karta C służy wyłącznie do odczytu metadanych, nie jest zaleceniem stratnego kodowania masek.

**Źródła:** DICOM PS3.3, [C.8.20.2: atrybuty segmentacji](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.html) i [C.8.20.2.2: kompresja stratna](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.2.html).
