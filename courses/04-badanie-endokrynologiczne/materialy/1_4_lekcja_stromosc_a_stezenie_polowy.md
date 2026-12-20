# Lekcja 1.4. To samo EC₅₀ nie oznacza tej samej stromości odpowiedzi

**Cel:** Z dwóch fikcyjnych krzywych rozpoznasz ten sam punkt połowy odpowiedzi i porównasz, która szybciej narasta w jego pobliżu.

Uzupełnienie [modułu 1.4](../course.md) i [lekcji o EC₅₀ i maksimum](1_4_lekcja_stezenie_polowy_a_maksimum_odpowiedzi.md). To model liczbowy, bez rzeczywistych hormonów, dawek i oceny klinicznej.

## Teoria

W prostym rosnącym modelu z zerową wartością wyjściową odpowiedź wynosi **E = Emax × xⁿ/(1 + xⁿ)**, gdzie **x = stężenie / EC₅₀**. Gdy stężenie równa się EC₅₀, x = 1, więc dla każdego dodatniego n odpowiedź to połowa Emax. W tym modelu większe n daje bardziej strome przejście wokół tej połowy, ale nie przesuwa jej wzdłuż osi stężenia. Sam wykładnik dopasowanej krzywej nie jest dowodem na określoną liczbę miejsc wiązania.

## Przykład rozwiązany

Obie krzywe mają Emax = 100 jednostek i EC₅₀ = 4 jednostki stężenia. Dla A przyjmij n = 1, dla B n = 2. Przy stężeniu 4 obie dają **50**. Przy stężeniu 2 (x = 0,5) A daje **około 33,3**, a B **20**. Przy stężeniu 8 (x = 2) A daje **około 66,7**, a B **80**. Zatem między 2 a 8 B przechodzi przez większą część zakresu odpowiedzi, ale punkt połowy jest ten sam.

## Zrób samodzielnie

Dwie nowe krzywe mają Emax = 90 i EC₅₀ = 6. W C przyjmij n = 1, w D n = 2.

1. Oblicz odpowiedź przy stężeniach 3, 6 i 12 dla C oraz D.
2. Porównaj zmianę od 3 do 12. Czy krzywa, która wzrosła bardziej, ma mniejsze EC₅₀?
3. Czy z samego n = 2 wolno wnioskować, że układ ma dokładnie dwa miejsca wiązania?

## Odpowiedź i uzasadnienie

1. **C: 30, 45, 60. D: 18, 45, 72.** W obu środkowych punktach x = 1.
2. **C rośnie o 30, D o 54 jednostki.** D jest bardziej stroma w tym porównaniu, ale obie mają EC₅₀ = 6.
3. **Nie.** W tym zadaniu n opisuje kształt krzywej odpowiedzi. Wyjaśnienie mechanizmu wymaga odrębnych danych, a nie samego dopasowania wykładnika.

Źródło: [opis parametru nachylenia modelu odpowiedzi, Scientific Reports](https://doi.org/10.1038/s41598-023-45004-7).
