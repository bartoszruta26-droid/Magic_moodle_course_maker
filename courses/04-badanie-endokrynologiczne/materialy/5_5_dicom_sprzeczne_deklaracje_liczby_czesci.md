# 5.5. Sprzeczne deklaracje liczby części w jednej konkatenacji

**Cel:** rozpoznać, kiedy różne nagłówki nie pozwalają potwierdzić kompletności podzielonego obrazu.

## Teoria

`In-concatenation Total Number` podaje liczbę instancji należących do danej konkatenacji, jeśli wartość jest zapisana. W bazowym module DICOM jest to pole opcjonalne. Jeżeli dwa nagłówki tego samego podziału podają różne liczby całkowite, nie wybieramy największej jako prawdziwej ani nie liczymy ich średniej. To sprzeczność do wyjaśnienia. Brak wartości w trzecim nagłówku nie jest dodatkową deklaracją zera ani potwierdzeniem jednej z poprzednich wartości.

## Rozwiązany przykład

Dwie części fikcyjnej grupy G mają numery 1 i 2, przesunięcia 0 i 2 oraz po dwie klatki. Część 1 deklaruje dwie części łącznie, część 2 deklaruje trzy. Otrzymano pozycje 1–4, ale jeden nagłówek sugeruje komplet dwóch części, drugi brak trzeciej. Zapisz ciągłość odebranego fragmentu oraz konflikt dwóch deklaracji. Nie można potwierdzić kompletności wyłącznie na podstawie tych nagłówków.

## Ćwiczenie samodzielne

Trzy odrębne instancje tej samej fikcyjnej grupy mają numery 1, 2 i 3. Zawierają:

| Część | Przesunięcie | Liczba klatek | Deklarowana liczba części |
|---|---:|---:|---|
| A | 0 | 2 | 3 |
| B | 2 | 2 | 4 |
| C | 4 | 1 | brak |

1. Ustal otrzymane pozycje klatek.
2. Oceń, czy można na podstawie nagłówków potwierdzić komplet części. Czy brak pola w C rozstrzyga konflikt?
3. Co można potwierdzić, jeśli później niezależny manifest kompletności wskaże dokładnie te trzy odebrane instancje?

## Odpowiedź i uzasadnienie

Otrzymano pozycje 1–2, 3–4 i 5. Według A liczba trzech części sugeruje komplet, według B oczekiwano czterech. Brak pola w C nie rozstrzyga sprzeczności. Niezależny wiarygodny wykaz trzech instancji pozwala potwierdzić kompletność względem wykazu; nie usuwa błędnej deklaracji w B. Raport powinien zachować informację o rozbieżności metadanych. Żadna z tych kontroli nie potwierdza jakości wyświetlenia ani przydatności obrazu klinicznie.

Źródło: [DICOM PS3.3, tabela C.7.6.16-1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Litery zastępują rzeczywiste identyfikatory; nie używano obrazów medycznych.
