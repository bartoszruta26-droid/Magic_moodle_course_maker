# Zadanie oceniane: tyle samo zgodności, inne częstości kategorii

**Cel:** policzyć zgodność obserwowaną i zgodność oczekiwaną z częstości kategorii, a następnie wyjaśnić, dlaczego samo 80% zgodności nie wystarcza do porównania dwóch par oceniających.

## Teoria i przykład

Wspólne decyzje liczymy dla tych samych prac. Współczynnik kappa Cohena porównuje zgodność obserwowaną z wartością oczekiwaną w modelu niezależnych ocen przy tych samych częstościach kategorii. Dla kategorii Z oraz N: mnożymy odsetki Z obu osób i odsetki N obu osób, a iloczyny dodajemy. Kappa to (zgodność obserwowana minus oczekiwana) podzielone przez (1 minus oczekiwana). Model oczekiwanej zgodności nie mówi, że konkretne decyzje zapadły przypadkowo.

Przykład: przy 8 pracach jest 3 razy Z/Z, 1 raz Z/N, 1 raz N/Z i 3 razy N/N. Zgodność to 6/8 = 0,75. Każda osoba użyła Z i N po połowie, więc oczekiwana zgodność wynosi 0,5 × 0,5 + 0,5 × 0,5 = 0,50. Kappa to (0,75 − 0,50)/(1 − 0,50) = 0,50.

## Zastosuj samodzielnie

Każdy wiersz to oddzielny zestaw 20 fikcyjnych prac. W nagłówkach najpierw podano ocenę A, potem B.

| Zestaw | Z/Z | Z/N | N/Z | N/N |
| --- | ---: | ---: | ---: | ---: |
| X | 8 | 2 | 2 | 8 |
| Y | 16 | 2 | 2 | 0 |

1. Oblicz zgodność obserwowaną dla obu zestawów.
2. Dla każdego zestawu podaj odsetki Z i N u obu oceniających oraz zgodność oczekiwaną.
3. Oblicz kappę z dokładnością do dwóch miejsc po przecinku.
4. Wyjaśnij różnicę między wynikami i powiedz, czy tabela wystarcza do ustalenia, kto lepiej ocenia pojedynczą pracę.

## Klucz dla prowadzącego

- **X:** 16/20 = 0,80. Każda osoba: po 10 Z i 10 N; oczekiwana zgodność 0,50. Kappa **0,60**.
- **Y:** 16/20 = 0,80. Każda osoba: po 18 Z i 2 N; oczekiwana zgodność 0,9² + 0,1² = 0,82. Kappa (0,80 − 0,82)/(1 − 0,82) ≈ **−0,11**.
- W Y dominuje jedna kategoria, więc w tym modelu częstsze jest oczekiwane dopasowanie. Surowe 80% nie pokazuje tego tła. Nie wiemy, kto oceniał trafniej; potrzebujemy uzasadnienia według rubryki lub niezależnego punktu odniesienia.

**Ocena (8 pkt):** 1 pkt za oba odsetki surowe, po 1 pkt za częstości kategorii i oczekiwaną zgodność w X i Y (2 pkt), po 1 pkt za każdą kappę (2 pkt), 1 pkt za wyjaśnienie przewagi kategorii Z w Y, 1 pkt za odróżnienie zgodności od poprawności, 1 pkt za wskazanie sposobu weryfikacji rozbieżnej oceny.

[Program: moduł 104](../course.md) · [J. Cohen, pierwotna publikacja o współczynniku zgodności](https://doi.org/10.1177/001316446002000104).
