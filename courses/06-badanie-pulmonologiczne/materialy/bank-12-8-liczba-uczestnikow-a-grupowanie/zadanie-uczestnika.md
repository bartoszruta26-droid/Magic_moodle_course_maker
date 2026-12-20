# Zadanie 12.8. Tak samo liczne badania, różna ilość informacji

**Cel:** wyjaśnić związek między grupowaniem uczestników a precyzją i użyć przybliżonej korekty w fikcyjnym przykładzie. **Maksimum: 8 pkt.**

Jeśli przydział losuje się dla całych poradni, a nie osobno dla osób, wyniki z jednej poradni mogą być do siebie podobne. Dodatnia korelacja wewnątrz grupy (ICC) sprawia, że obserwacje nie wnoszą tyle niezależnej informacji, ile sugeruje prosty licznik uczestników. W tym ćwiczeniu poradnie w danym badaniu mają taki sam rozmiar. Dla analizy nieuwzględniającej grupowania zastosuj orientacyjne przybliżenie: **mnożnik wariancji D = 1 + (m − 1) × ICC**, a **efektywna liczebność ≈ N / D**. To nie jest zmiana rzeczywistej liczby uczestników.

**Przykład rozwiązany:** dla 120 osób, po 10 na poradnię i ICC 0,10, D = 1 + 9 × 0,10 = 1,9. Orientacyjna efektywna liczebność wynosi 120/1,9 ≈ 63,2.

Dwa fikcyjne badania sposobu dokumentowania edukacji oddechowej obejmują po 220 osób. Losowanie w obu badaniach odbyło się na poziomie poradni, a ICC w ćwiczeniu wynosi 0,10.

| Badanie | Liczba poradni | Osób na poradnię |
|---|---:|---:|
| A | 20 | 11 |
| B | 10 | 22 |

1. Co w tych badaniach losowano i dlaczego nie wolno po prostu przyjąć 220 niezależnych obserwacji w każdym badaniu? (2 pkt)
2. Oblicz D i efektywną liczebność dla A i B. Podaj wartości do jednego miejsca po przecinku tam, gdzie potrzeba. (4 pkt)
3. Który wynik przy tych założeniach ma większą efektywną liczebność? Czy to dowodzi, że oceniana metoda działa lepiej w tym badaniu? (2 pkt)

[Źródło: Cochrane Handbook, rozdział 23, analiza badań z losowaniem klastrowym](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23). Dane są fikcyjne, bez zaleceń klinicznych.
