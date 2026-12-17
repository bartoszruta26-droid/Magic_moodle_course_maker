# 4.10. Powtarzalny odczyt nie musi być zgodny z odniesieniem

**Cel:** w fikcyjnych seriach pomiarów osobno ocenisz rozrzut i różnicę względem wartości zadanej. To ćwiczenie o jakości danych, nie instrukcja kontroli aparatury ani kryterium kliniczne.

## Teoria

Powtarzalność opisuje zgodność kolejnych odczytów uzyskanych w tych samych warunkach. W ćwiczeniu mierzymy rozrzut prostą różnicą: **największy odczyt minus najmniejszy odczyt**. Ten wynik nie mówi, czy odczyty są bliskie wartości zadanej. Aby to sprawdzić, w naszym modelu porównujemy średnią serii z wartością odniesienia.

Zapisujemy **średnia minus odniesienie**. Znak plus oznacza średnią powyżej odniesienia, znak minus poniżej. Mały rozrzut może wystąpić równocześnie z dużą różnicą względem odniesienia.

## Rozwiązany przykład

Wartość zadana symulatora to 10 jednostek. Odczyty 12, 12, 12 mają rozrzut 0 i średnią 12. Średnia jest o 2 jednostki wyższa od odniesienia. Odczyty są identyczne, ale wszystkie różnią się od wartości zadanej.

## Ćwiczenie

Każdy wiersz to oddzielna seria fikcyjnych danych. Dla każdej oblicz rozrzut, średnią i różnicę średniej względem odniesienia. Jeśli brakuje informacji, zaznacz, czego nie możesz obliczyć.

| Seria | Odczyty | Odniesienie |
| --- | --- | ---: |
| A | 19, 20, 21 | 20 |
| B | 23, 23, 23 | 20 |
| C | 19, 20, 21 | brak zapisu |

Następnie popraw dwa zdania: „B jest najlepsza, bo wyniki się nie różnią” oraz „C na pewno ma taką samą zgodność z odniesieniem co A, bo ma te same odczyty”.

## Odpowiedź i uzasadnienie

| Seria | Rozrzut | Średnia | Średnia minus odniesienie |
| --- | ---: | ---: | ---: |
| A | 2 | 20 | 0 |
| B | 0 | 23 | +3 |
| C | 2 | 20 | nie można obliczyć |

B jest najbardziej powtarzalna **w tych trzech odczytach**, lecz nie jest bliższa odniesieniu niż A. Średnia A równa odniesieniu nie oznacza, że każdy odczyt był równy 20. Dla C można ustalić rozrzut i średnią, ale bez przypisanego odniesienia nie można ocenić różnicy. Nie wolno podstawiać zera ani wartości z innego wiersza.

W raporcie rozdziel dwie informacje: „jak podobne były odczyty?” oraz „jak wypadły wobec udokumentowanego punktu odniesienia?”. Nie wyznaczamy tu progów dopuszczenia dla rzeczywistych badań.
