# 5.1 · To samo pH, różne składniki ilorazu

[Plan kursu: gazometria](../course.md#51-gazometria-krwi) · 15 minut · Model liczbowy na kartce, bez wyników pacjentów.

**Cel:** obliczyć iloraz dwóch składników w modelu buforu wodorowęglanowego i wyjaśnić, czego nie da się ustalić na podstawie samego pH.

## Teoria

W uproszczonym opisie buforu wodorowęglanowego pH zależy logarytmicznie od stosunku stężenia wodorowęglanów (licznik) do stężenia rozpuszczonego CO₂ (mianownik). Jeżeli w raporcie podano ciśnienie cząstkowe CO₂, nie jest ono stężeniem: w równaniu najpierw używa się współczynnika rozpuszczalności, aby uzyskać stężenie w mianowniku. W tym ćwiczeniu oba składniki są już wyrażone w tej samej umownej jednostce stężenia.

Użyj reguły `pH modelu = stała + log₁₀(licznik / mianownik)`. Dwie różne pary dają to samo pH modelu, jeśli ich iloraz jest ten sam. To nie mówi, czy wartości składowe są takie same ani co spowodowało ich układ.

## Rozwiązany przykład

W karcie A wpisano 10 i 1, a w B 20 i 2. Ilorazy to odpowiednio **10 / 1 = 10** i **20 / 2 = 10**. W obu kartach `log₁₀(10) = 1`, więc pH modelu jest takie samo. W B oba składniki są dwa razy większe niż w A; odczyt samego pH tego nie pokaże.

## Zadanie samodzielne

| Karta | Wodorowęglany w modelu | Rozpuszczony CO₂ w modelu |
| --- | ---: | ---: |
| C | 12 | 2 |
| D | 24 | 4 |
| E | 24 | 2 |

1. Oblicz trzy ilorazy i wskaż parę o takim samym pH modelu.
2. Ile wynosi różnica „pH modelu E minus pH modelu C”, jeśli `log₁₀(2) ≈ 0,30`? Zapisz sposób liczenia bez potrzeby znajomości stałej.
3. Na osobnej karcie zapisano tylko „pH jak w C”. Czy można z tego odzyskać obie liczby lub ocenić przyczynę? Napisz jedno zdanie określające ograniczenie.

## Odpowiedź i uzasadnienie

1. **C: 6, D: 6, E: 12.** C i D mają ten sam iloraz, więc to samo pH modelu.
2. **Około +0,30.** Stała się skraca: `log₁₀(12) − log₁₀(6) = log₁₀(12/6) = log₁₀(2)`. Nie oznacza to podwojenia pH.
3. **Nie.** Taki zapis wskazuje wartość zależną od ilorazu, lecz pasuje do więcej niż jednej pary, np. C i D. Nie określa także kolejności zmian ani przyczyny. W realnej interpretacji potrzeba pełnych wyników i kontekstu klinicznego.

Źródła: [OpenStax, *Acid-Base Balance*](https://openstax.org/books/anatomy-and-physiology-2e/pages/26-4-acid-base-balance) oraz [D. K. Brooks, równanie Hendersona–Hasselbalcha w opisie buforu](https://journals.sagepub.com/doi/pdf/10.1177/036985646300200615#page=1). Wartości są umowne i nie stanowią progów ani zaleceń klinicznych.
