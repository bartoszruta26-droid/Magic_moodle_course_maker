# Lekcja 5.11. Dwie maski segmentów a pojedyncza etykieta

**Cel:** Na fikcyjnej siatce sprawdzisz, czy maski dwóch segmentów można zapisać jako pojedynczą mapę etykiet bez utraty nakładania.

Uzupełnienie [modułu 5.11](../course.md) i [lekcji o masce i konturze](5_11_lekcja_kontur_a_obszar_maski.md). Używamy czterech papierowych pól, nie obrazów medycznych.

## Teoria

Osobne maski binarne opisują przynależność do segmentów niezależnie. W masce segmentu A „1” może wypaść w tej samej komórce, w której maska B też ma „1”. To zapis przynależności do obu segmentów.

W pojedynczej mapie DICOM typu `LABELMAP` każdemu pikselowi przypisujemy jedną wartość oznaczającą jeden segment. Nie da się tam zapisać tej samej komórki jako A i B jednocześnie, po prostu wpisując jeden z ich numerów. Pole `Segments Overlap` z wartością `NO` oznacza brak nakładania; wartość `UNDEFINED` lub brak pola nie są tym samym co deklaracja `NO`.

## Przykład rozwiązany

Na papierze A zaznacza pola 1 i 2, a B zaznacza pola 2 i 3. W polu 2 należącym do obu masek etykieta „A” zgubiłaby przynależność do B, a etykieta „B” zgubiłaby A. Jedna mapa z etykietami A i B nie zachowa więc wszystkich informacji. Zachowanie osobnych masek nie wymaga rozstrzygania, która przynależność jest „ważniejsza”.

## Zrób samodzielnie

Użyj roboczych nazw `tło`, `A`, `B` jako etykiet modelu.

1. W zestawie P maska A zaznacza pola 1 i 4, a maska B pole 2. Zapisz cztery etykiety po kolei.
2. W zestawie Q maska A zaznacza pola 1 i 4, a maska B pola 2 i 4. Wskaż nakładanie i powiedz, co ginie po wpisaniu A w tym polu.
3. Na osobnej karcie zapisano tylko `Segments Overlap = UNDEFINED`, bez udostępnienia masek. Czy można potwierdzić brak nakładania?

## Odpowiedź i uzasadnienie

1. **A, B, tło, A**. Żadne pole nie jest wspólne obu maskom.
2. Pole **4** należy do obu segmentów. Zapis A zachowa A, ale zgubi B w tym polu. Pojedyncza mapa z tymi dwiema etykietami nie wystarczy do odtworzenia masek.
3. Nie. `UNDEFINED` nie zapewnia braku nakładania. Bez dalszych danych nie można potwierdzić, że zapis w jednej mapie zachowa przynależność do wszystkich segmentów.

**Źródła:** [DICOM PS3.3, C.8.20.2: Segments Overlap](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.html) i [C.8.20.2.3: BINARY i LABELMAP](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.3.html).
