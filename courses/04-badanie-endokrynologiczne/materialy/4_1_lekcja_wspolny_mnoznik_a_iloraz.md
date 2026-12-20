# 4.1. Wspólny mnożnik znika z ilorazu, wspólny dodatek zwykle nie

**Cel:** rozpoznać, który wspólny składnik kalibracji znika z ilorazu dwóch wyników, a który pozostaje.

## Teoria

Jeżeli dwa wyniki w tych samych jednostkach są przeskalowane tym samym niezerowym mnożnikiem k, to **(k·A)/(k·B) = A/B**, gdy B ≠ 0. Nie musimy znać dokładnej wartości k, by ten właśnie składnik się skrócił. Gdy oba wyniki powiększy ten sam dodatek b, najczęściej **(A + b)/(B + b) ≠ A/B**. Przeciwnie działa różnica: `(A + b) − (B + b) = A − B`, ale wspólny mnożnik skaluje różnicę. Jeśli występują oba składniki lub wyniki mają niezależne błędy, nie należy z góry zakładać, że zniknie cała niepewność.

## Rozwiązany przykład

W fikcyjnym modelu A = 12 i B = 8. Iloraz wynosi **1,5**, a różnica **4**. Po przemnożeniu obu przez 1,25 otrzymujemy 15 i 10: iloraz nadal **1,5**, różnica **5**. Po dodaniu zamiast tego 2 do obu liczb otrzymujemy 14 i 10: iloraz **1,4**, różnica ponownie **4**.

## Zadanie samodzielne

Dla A = 18 i B = 12 oblicz iloraz A/B oraz różnicę A − B w czterech wersjach:
1. bez zmiany;
2. po przemnożeniu obu liczb przez 2;
3. po dodaniu 3 do obu liczb;
4. po przemnożeniu wyłącznie A przez 1,1, a B przez 0,9.

Która operacja zachowała iloraz, a która różnicę? Czy zgodny iloraz sam dowodzi prawidłowej kalibracji?

### Odpowiedź i uzasadnienie

1. **1,5 i 6**.
2. **36/24 = 1,5 i 12**. Wspólny mnożnik skraca się w ilorazie.
3. **21/15 = 1,4 i 6**. Wspólny dodatek skraca się w różnicy.
4. **19,8/10,8 ≈ 1,83 i 9**. Różne mnożniki nie skracają się.

Zachowanie ilorazu nie potwierdza zgodności pojedynczych wyników. Oba mogą być przeskalowane tak samo, a iloraz tego nie ujawni. To ćwiczenie o modelu pomiaru, nie interpretacja oznaczenia hormonalnego ani ocena kliniczna.

[Źródło: JCGM GUM-6:2020, § 10.5, modelowanie wspólnych wpływów i korelacji](https://www.bipm.org/documents/20126/2071204/JCGM_GUM_6_2020.pdf/d4e77d99-3870-0908-ff37-c1b6a230a337).
