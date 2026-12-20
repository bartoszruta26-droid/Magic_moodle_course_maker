# 5.6. Iloczyn dawki i pola: dlaczego nie sumujemy klatek

## Cel
Po lekcji potrafisz rozpoznać, kiedy jedna wartość metadanych ekspozycji została powtórzona przy kilku klatkach, i uniknąć jej podwójnego liczenia.

## Teoria
W Enhanced CT atrybut `Image and Fluoroscopy Area Dose Product` (0018,115E) opisuje wartość dla **całego zdarzenia napromienienia**. Ma jednostkę dGy·cm². Jeśli z jednego zdarzenia odtworzono wiele klatek, to samo pole może powtarzać się w każdej z nich. Liczba klatek nie wyznacza liczby zdarzeń. Sama równość wartości też nie rozstrzyga, czy dwie klatki pochodzą z jednego zdarzenia: dwa różne zdarzenia mogą mieć tę samą wartość. W ćwiczeniu przynależność do zdarzeń jest podana jako wiarygodna informacja, a wartości obejmują tylko te zdarzenia.

## Przykład rozwiązany
Zdarzenie E1 daje trzy klatki z wartością 18 dGy·cm² każda. Zdarzenie E2 daje dwie klatki z wartością 12 dGy·cm² każda. Suma **dla tych dwóch opisanych zdarzeń** to 18 + 12 = **30 dGy·cm²**, a nie 3 × 18 + 2 × 12 = 78. Drugie działanie sumuje kopie tego samego wskaźnika. Pierwsze nie potwierdza jeszcze całkowitej ekspozycji w całej procedurze.

## Ćwiczenie samodzielne
Fikcyjne zdarzenia A i B dały, odpowiednio, cztery i jedną klatkę. Przy każdej zapisano 9 dGy·cm² w polu (0018,115E). Ile wynosi suma wartości dla tych dwóch zdarzeń? Co można policzyć, jeśli masz tylko pięć takich samych wartości i nie wiesz, do ilu zdarzeń należą?

## Odpowiedź i uzasadnienie
Przy znanej przynależności wynik to **18 dGy·cm²**, po 9 dla każdego z dwóch zdarzeń. Nie należy przyjąć 45 (po jednej wartości na klatkę) ani 9 (po jednej wartości liczbowej). Bez wiarygodnej informacji o zdarzeniach dokładnej sumy nie da się ustalić z tych pięciu wierszy. Należy odnotować brak i odszukać dokumentację zdarzeń lub raport dawki zamiast zgadywać.

Źródło: [DICOM PS3.3, C.8.15.3.8, CT Exposure Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.8.html), uwagi do (0018,115E). Dane są fikcyjne. Wskaźnik nie jest dawką narządową ani podstawą indywidualnej oceny ryzyka.
