# 5.8. Numer porządkowy wymiaru nie jest wartością pomiaru

**Cel:** odczytać znaczenie dwóch indeksów w fikcyjnym obrazie wieloklatkowym i odróżnić kolejność prezentacji od położenia klatek w pliku.

## Teoria

W module wymiarów wieloklatkowych DICOM lista Dimension Index Sequence określa, na które atrybuty wskazują kolejne miejsca w Dimension Index Values. Wartości indeksów są porządkowe, zaczynają się od 1 w obrębie organizacji wymiarów. Numer porządkowy 2 nie oznacza 2 ms, 2 mm ani koniecznie drugiej klatki w pliku. Lista indeksów może kierować prezentacją: pierwszy wymiar ma najwyższe pierwszeństwo, drugi porządkuje klatki o tym samym pierwszym indeksie. Gdy komplet indeksów jest identyczny, same indeksy nie rozstrzygają kolejności między tymi klatkami.

Podstawa techniczna: [DICOM PS3.3, C.7.6.17 i C.7.6.17.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.17.html). Ćwiczenie jest przekrojowym przykładem odczytu metadanych, nie stwierdzeniem, że każdy zapis endoskopowy zawiera moduł wymiarów lub pomiar czasu echa.

## Rozwiązany przykład

W szkoleniowym zestawie obrazowym lista wskazuje kolejno: grupę warstw i czas echa. Indeks czasu echa 1 odpowiada 22 ms, a indeks 2 odpowiada 60 ms. Klatka A ma parę (2,1), klatka B ma (1,2). W proponowanej kolejności wymiarów B wyprzedza A, ponieważ porównujemy najpierw 1 i 2 w pierwszym wymiarze. Czas echa B to 60 ms, nie 2 ms. Ta reguła nie dowodzi, że B zapisano przed A.

## Zadanie samodzielne

Zachowaj to samo znaczenie indeksów. Fizyczna kolejność w pliku ćwiczeniowym wygląda tak:

| Numer klatki w pliku | Para indeksów |
|---:|---|
| 1 | (2,2) |
| 2 | (1,2) |
| 3 | (1,1) |
| 4 | (2,2) |

1. Uporządkuj klatki według wymiarów, pozostawiając nierozstrzygnięte remisy.
2. Jaki czas echa przypisano klatce 4? Czy jej pierwsza liczba 2 oznacza drugą klatkę w pliku?
3. Czy z identycznej pary w klatkach 1 i 4 można wywnioskować, że obrazy są takie same lub że powstały w tej kolejności?

## Odpowiedź i uzasadnienie

1. **3 → 2 → {1, 4}**. Najpierw grupa 1, wewnątrz niej indeks 1 przed 2; w grupie 2 oba zestawy indeksów są identyczne. Odbiorca może przyjąć numer klatki jako dodatkową regułę, ale sama para tego nie narzuca.
2. **60 ms.** Pierwsza liczba identyfikuje grupę w organizacji wymiarów; klatka 4 jest czwarta w podanej kolejności pliku.
3. Nie. Para klasyfikuje zapis według wybranych wymiarów. Nie opisuje zawartości obrazu ani nie daje samodzielnej podstawy do odtworzenia kolejności akwizycji.

Dane są fikcyjne. Nie stosuj numerów porządkowych w obliczeniach pomiarowych bez odczytania wskazanych wartości i jednostek.
