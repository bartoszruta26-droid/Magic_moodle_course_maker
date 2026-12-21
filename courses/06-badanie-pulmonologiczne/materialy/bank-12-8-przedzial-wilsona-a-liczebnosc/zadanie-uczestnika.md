# 12.8. Ten sam odsetek, różna szerokość przedziału

**Cel:** oblicz przedział Wilsona dla odsetka 50% i porównaj precyzję oszacowań. Maksymalnie 8 punktów.

## Teoria

Punktowy odsetek opisuje obserwowany wynik, natomiast szerokość przedziału ufności pomaga ocenić jego precyzję. W tym ćwiczeniu przyjmij niezależne wyniki binarne i przybliżony dwustronny 95-procentowy przedział Wilsona. Gdy obserwowany odsetek wynosi dokładnie 50%, granice mają prostą postać: **0,5 ± 1,96 / (2√(n + 1,96²))**, gdzie n oznacza liczbę osób z odnotowanym wynikiem. Nie używaj uproszczenia dla innych odsetków.

## Rozwiązany przykład

W fikcyjnej ocenie czytelności instrukcji po 8 z 16 oraz po 32 z 64 osób wykonało zadanie poprawnie. W obu grupach wynik punktowy to 50%. Przedziały: **28,0–72,0%** i **38,1–61,9%**. Drugi jest węższy, choć odsetek jest taki sam.

## Zadanie

W dwóch niezależnych ćwiczeniach po 18 z 36 oraz 72 ze 144 uczestników poprawnie uzupełniło fikcyjny dzienniczek. Policz odsetki i oba przedziały (do 0,1 punktu procentowego). Napisz, które oszacowanie jest precyzyjniejsze i czy samo porównanie przedziałów oznacza dowód przewagi jednej instrukcji. To ćwiczenie statystyczne, nie porada kliniczna.

Źródło: [NIST, przedział Wilsona dla proporcji](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).
