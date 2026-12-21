# 4.1. Średnia różnica między metodami a granice zgodności

**Cel:** Z par fikcyjnych odczytów obliczysz średnią różnicę i odróżnisz ją od rozrzutu różnic pojedynczych par.

## Teoria

Dwie metody można porównywać na tych samych próbkach: dla każdej obliczamy B − A. Średnia odpowiada na pytanie, w którą stronę i o ile wyniki przesuwają się przeciętnie. Duże odchylenia dodatnie i ujemne mogą się jednak znosić. W prostym podejściu Blanda i Altmana szacuje się granice zgodności jako **średnia różnica ± 1,96 × odchylenie standardowe różnic**. To nie przedział ufności średniej. Przy odpowiednich założeniach, m.in. porównywalnym rozrzucie w zakresie pomiarów i w przybliżeniu normalnym rozkładzie różnic, granice opisują w przybliżeniu zakres centralnych 95% różnic pojedynczych par. Dopuszczalny zakres dla danego zastosowania ustala się osobno, przed porównaniem.

## Rozwiązany przykład

W dwóch fikcyjnych porównaniach otrzymano różnice:

| Porównanie | B − A w czterech parach | Średnia | Odchylenie standardowe próby | Szacowane granice |
|---|---|---:|---:|---:|
| X | −1, +1, −1, +1 | 0 | 1,15 | od −2,26 do +2,26 |
| Y | −4, +4, −4, +4 | 0 | 4,62 | od −9,05 do +9,05 |

Obliczenia granic wykonano przed zaokrągleniem odchyleń. W X suma kwadratów odchyleń od średniej wynosi 4, więc odchylenie standardowe próby to √(4/3). W Y wynosi √(64/3). Ta sama średnia 0 nie oznacza podobnej rozbieżności dla pojedynczej próbki.

## Zadanie samodzielne

W czterech nowych parach wartości B − A wynoszą +1, +1, +3 i +3. Dla tej fikcyjnej aparatury wcześniej ustalono zakres dopuszczalny od −4 do +4. Oblicz średnią i szacowane granice. Czy fakt, że wszystkie cztery obserwacje mieszczą się w dopuszczalnym zakresie, oznacza, że szacowane granice też się w nim mieszczą?

### Odpowiedź i uzasadnienie

Średnia wynosi **+2**, a odchylenie standardowe próby to √(4/3). Granice wynoszą około **−0,26 i +4,26**. Wszystkie cztery obserwacje mieszczą się w zadanym zakresie, ale górna oszacowana granica jest powyżej +4. Cztery fikcyjne pary służą wyłącznie do nauki obliczeń: nie wystarczają do oceny założeń, potwierdzenia zamienności metod ani podjęcia decyzji klinicznej.

Źródło: [Bland i Altman, ocena zgodności dwóch metod pomiarowych (1986)](https://pubmed.ncbi.nlm.nih.gov/2868172/).
