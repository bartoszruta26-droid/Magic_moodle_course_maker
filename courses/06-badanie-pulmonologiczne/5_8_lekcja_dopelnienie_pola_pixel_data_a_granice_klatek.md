# 5.8. Parzysta długość pola Pixel Data to nie dodatkowe piksele każdej klatki

**Cel:** rozpiszesz granice klatek w przykładowym nieskompresowanym zapisie i odróżnisz dane obrazu od bajtu dopełnienia całego pola.

## Teoria

W DICOM pole wartości `Pixel Data` ma parzystą długość w bajtach. W natywnym zapisie wieloklatkowym najpierw łączy się dane kolejnych klatek, a ewentualne dopełnienie trafia dopiero na koniec całego pola. Dopełnienie nie jest próbką obrazu. W tym ćwiczeniu każdy piksel ma dokładnie jedną 8-bitową próbkę, czyli jeden bajt; nie stosujemy kompresji, zapisu podpróbkowanego ani próbek pakowanych po jednym bicie.

## Przykład rozwiązany

Dwie klatki po 1 × 3 piksele zawierają dane: A = **10, 11, 12** i B = **20, 21, 22**. Pole obrazu to **10, 11, 12, 20, 21, 22**, łącznie 6 bajtów. Klatka B zaczyna się na pozycji 4, licząc od 1. Za pierwszą klatką nie ma żadnego dopełnienia, mimo że ma nieparzystą długość. Wstawienie bajtu po A przesunęłoby początek B.

## Zadanie samodzielne

Trzy klatki po 1 × 3 piksele mają wartości **1, 2, 3**, **4, 5, 6** i **7, 8, 9**.

1. Ile bajtów stanowią dane obrazu, a ile ma całe pole po niezbędnym dopełnieniu?
2. Od której pozycji (licząc od 1) zaczynają się druga i trzecia klatka?
3. Czy bajt znajdujący się na końcu pola należy do trzeciej klatki? Co stałoby się z długością, gdyby dopisać po jednym bajcie do każdej klatki?

## Odpowiedź i uzasadnienie

Dane obrazu zajmują **9 bajtów**, pole wartości **10 bajtów**. Klatki zaczynają się na pozycjach **1, 4 i 7**. Pozycja 10 to dopełnienie całego pola, nie dziesiąta próbka obrazu. Dopełnianie każdej klatki dałoby 12 bajtów i niewłaściwe granice. To ćwiczenie z odczytu metadanych i danych syntetycznych, nie ocena obrazu klinicznego.

Źródło: [DICOM PS3.5, rozdział 8 — kodowanie danych pikselowych](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/chapter_8.html).
