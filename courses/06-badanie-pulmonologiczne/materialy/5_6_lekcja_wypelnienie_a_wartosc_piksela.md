# 5.6. Piksel wypełnienia a wartość obrazu TK

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Okno TK zmienia widok, nie dane przekroju](5_6_lekcja_okno_tk_a_dane.md).

## Cel

Na fikcyjnej tablicy pikseli odróżnisz wypełnienie od danych obrazu i sprawdzisz właściwe wartości przed przeliczeniem skali.

## Teoria

Wyobraź sobie okrągły przekrój wpisany w prostokątną siatkę. Narożniki siatki mogą zawierać liczby tylko po to, żeby plik miał prostokątny kształt. Taka liczba nie jest pomiarem w tym miejscu. Ciemny punkt na ekranie sam nie oznacza jednak wypełnienia: odcień zależy także od wyświetlania danych obrazu.

W tym ćwiczeniu używamy całkowitych pikseli obrazu w skali szarości. DICOM określa wypełnienie w oryginalnej skali zapisu, przed przeliczeniem. Pole **Pixel Padding Value** (0028,0120) samo wskazuje jedną wartość. Jeżeli występuje także **Pixel Padding Range Limit** (0028,0121), wypełnieniem jest cały zakres łącznie z obiema granicami. Przy braku tych pól nie zgaduj na podstawie zera, barwy ani miejsca w tabeli.

## Rozwiązany przykład

W fikcyjnym obrazie MONOCHROME2 pola wypełnienia mają wartości 0 i 2. Dla danych obrazu zadano wzór: wartość po przeliczeniu = wartość zapisana − 1024.

| Pozycja | Wartość zapisana | Wynik |
|---|---:|---|
| A | 0 | Wypełnienie: dolna granica |
| B | 1 | Wypełnienie: wewnątrz zakresu |
| C | 2 | Wypełnienie: górna granica |
| D | 3 | Dane: −1021 |
| E | 1024 | Dane: 0 |
| F | 1064 | Dane: 40 |

Zostają trzy odczyty: −1021, 0 i 40. Wynik **0 po przeliczeniu** w E jest daną obrazu. Usunięcie go dlatego, że pole wypełnienia zawiera **0 przed przeliczeniem**, pomyliłoby dwie skale.

## Zadanie do samodzielnego wykonania

Nowa siatka MONOCHROME2 ma zapisane wartości: **10, 11, 12, 13, 40**. Dane obrazu przelicza się według wzoru: **2 × wartość zapisana − 40**.

1. Wskaż wypełnienie i przelicz pozostałe wartości, gdy oba pola są obecne i zawierają 10 oraz 12.
2. Ile wartości zostaje, gdy zapisano tylko Pixel Padding Value = 10?
3. Czy przy braku obu pól można uznać pierwszy ciemny piksel za wypełnienie? Napisz jedno zdanie, które uczciwie oddaje granicę wniosku.

## Odpowiedź i uzasadnienie

1. Wypełnienie: 10, 11 i 12, bo zakres obejmuje oba końce. Pozostają 13 i 40, czyli po przeliczeniu **−14 i 40**.
2. Zostają cztery wartości: 11, 12, 13 i 40. Bez drugiego pola metadane wskazują tylko pojedynczą wartość 10.
3. Nie. „Te metadane nie wyznaczają wypełnienia; ciemny odcień sam nie pozwala go rozpoznać”.

Wszystkie liczby są fikcyjne. Lekcja uczy czytania danych technicznych, nie interpretacji klinicznej ani obsługi aparatu.

Źródło: [DICOM PS3.3, C.7.5.1.1.2: Pixel Padding Value i Pixel Padding Range Limit](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.5.html#sect_C.7.5.1.1.2).
