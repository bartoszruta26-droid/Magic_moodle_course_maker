# 5.4. Odstępy wierszy i kolumn: od siatki obrazu TK do milimetrów

**Cel:** przeliczysz odległość między środkami pikseli w jednym fikcyjnym przekroju TK, przypisując właściwy odstęp do każdej osi.

## Teoria

Punkty na obrazie zapisanym jako siatka mają pozycje wiersza i kolumny. DICOM podaje parametr *Pixel Spacing* w kolejności: **odstęp środków sąsiednich wierszy**, potem **odstęp środków sąsiednich kolumn**. Przesunięcie w dół na nieobróconej siatce zmienia indeks wiersza. Przesunięcie w prawo zmienia indeks kolumny. Dwa odstępy mogą być różne.

Mnożymy **różnicę indeksów**, czyli liczbę przerw między środkami, nie liczbę zaznaczonych punktów. Dla przekątnej najpierw obliczamy obie składowe w milimetrach, potem stosujemy twierdzenie Pitagorasa. Dotyczy to jednego przekroju; nie zastępuje znajomości geometrii serii ani nie mierzy kierunku między przekrojami.

## Rozwiązany przykład

W modelu odstęp wierszy to 0,8 mm, a kolumn 0,4 mm. Używamy zapisu (wiersz, kolumna).

| Para środków | Zmiana | Odległość |
| --- | --- | ---: |
| (2, 4) i (5, 4) | trzy odstępy wierszy | 3 × 0,8 = 2,4 mm |
| (2, 4) i (2, 7) | trzy odstępy kolumn | 3 × 0,4 = 1,2 mm |

W obu parach różnica indeksów wynosi trzy, ale rzeczywiste odległości w modelu są różne. Poziomy odcinek przechodzi przez środki czterech kolumn (4, 5, 6, 7), lecz ma tylko trzy odstępy.

## Ćwiczenie

Narysuj siatkę albo zaznacz dwa punkty na kartce. W fikcyjnym przekroju zachowaj odstępy 0,8 i 0,4 mm. Punkty to P = (1, 2) i Q = (4, 10).

1. Oblicz różnice indeksów i obie składowe w milimetrach.
2. Oblicz odległość po przekątnej.
3. Na drugim obrazie masz tylko zrzut ekranu, bez wiarygodnego odstępu DICOM ani innej skali. Co możesz odnotować, a czego nie przeliczysz?

## Odpowiedź i uzasadnienie

1. Różnice indeksów to 3 i 8. Pionowo: 3 × 0,8 = **2,4 mm**. Poziomo: 8 × 0,4 = **3,2 mm**.
2. Odległość wynosi √(2,4² + 3,2²) = √16 = **4 mm**. Obie liczby przed podniesieniem do kwadratu muszą być w milimetrach, nie w pikselach.
3. Na zrzucie można opisać relację położenia widocznych punktów, ale nie podawać fizycznej odległości w milimetrach na podstawie samych pikseli ekranu ani przenosić skali z pierwszego obrazu. Te rachunki dotyczą papierowej siatki, nie rozpoznania ani zmiany wielkości zmiany chorobowej.

**Źródło:** [DICOM PS3.3, sekcja 10.7.1.3: kolejność odstępów](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_10.7.html). Nie użyto rzeczywistych obrazów.

[Rozdział 5.4 kursu](../5_4_tomografia_komputerowa_tk_w_endokrynologii.md).
