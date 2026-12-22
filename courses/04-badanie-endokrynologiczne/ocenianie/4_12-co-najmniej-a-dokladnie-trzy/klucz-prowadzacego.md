# Klucz prowadzącego: pokrycie dla części czterech odczytów

1. Niepowodzenie oznacza, że dwie najwyższe rangi są nowe. Dwie etykiety można wybrać na C(12,2)=66 sposobów, z czego C(4,2)=6 to dwie nowe. Pokrycie to **1−6/66=10/11 ≈ 90,91%**.
2. Dla wszystkich czterech najwyższa ranga musi być wcześniejsza: **8/12=2/3 ≈ 66,67%**. „Dokładnie trzy” nie obejmuje przypadku czterech, który należy do „co najmniej trzech”. Odejmujemy zatem **10/11−2/3=8/33 ≈ 24,24%**.
3. Wzór to 1−6/C(n+4,2). Wartość rośnie z n. Przy n=7 otrzymujemy 1−6/55=49/55 ≈ 89,09%, a przy n=8 przekraczamy 90%. Najmniejsze n to **8**.
4. Nie można zastosować deklarowanego pokrycia bez podstaw do wymienności. Jeśli przyrządy wprowadzają różne przesunięcie, etykiety nie muszą być jednakowo prawdopodobne na poszczególnych rangach. Pokrycie nie jest też gwarancją dla jednej znanej wartości maksimum.

## Rubryka (8 punktów)

- 2 pkt: 1 za poprawne zdarzenie przeciwne, 1 za wynik i poprawny stosunek liczby par.
- 2 pkt: 1 za obliczenie pokrycia wszystkich czterech, 1 za dokładnie trzy i uzasadnienie odejmowania.
- 2 pkt: 1 za poprawne minimum, 1 za granicę n=7 i wyjaśnienie, dlaczego mniejsze n też nie spełnią warunku.
- 2 pkt: 1 za odmowę zastosowania wyniku bez sprawdzenia warunków, 1 za wyjaśnienie związku przesunięcia z wymiennością rang.

Dopuszczaj równoważne ułamki, prawidłowo zaokrąglone procenty i niezależne wyprowadzenia. Klucz trzymaj osobno od materiału uczestnika.

**Źródło tła:** [Durham University: Nonparametric predictive inference for future order statistics](https://durham-repository.worktribe.com/output/1358216/nonparametric-predictive-inference-for-future-order-statistics). Obliczenia wynikają tu bezpośrednio z rang; liczby i pomiary są fikcyjne.
