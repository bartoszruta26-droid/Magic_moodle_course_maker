# Zadanie 12.8. Zero zdarzeń to nie dowód zerowego ryzyka

**Cel:** policzyć jednostronną górną granicę 95% dla zera zdarzeń i wyjaśnić rolę liczby pełnych obserwacji. Maksymalnie **8 punktów**.

## Teoria i rozwiązany przykład

Jeżeli każda z `n` niezależnych osób ma to samo prawdopodobieństwo zdarzenia `p` w danym oknie obserwacji, prawdopodobieństwo zaobserwowania zera zdarzeń wynosi `(1−p)ⁿ`. Jednostronną górną granicę 95% dla przypadku zera wyznacza równanie `(1−p_g)ⁿ = 0,05`, czyli `p_g = 1 − 0,05^(1/n)`. Reguła `3/n` jest przybliżeniem, nie dokładną granicą.

Przykład: przy 0 zdarzeń w 20 kompletnych obserwacjach dokładna granica to około **13,91%**, podczas gdy przybliżenie daje **15%**. Zaobserwowany odsetek to 0%, ale dane są zgodne również z niezerowym ryzykiem. Liczba 95% opisuje poziom ufności metody, nie prawdopodobieństwo, że indywidualna osoba uniknie zdarzenia.

## Zadanie

W fikcyjnym projekcie edukacyjnym śledzono całkowitą rezygnację z programu zajęć w ciągu 30 dni. Na potrzeby obliczeń załóż wspólne ryzyko w każdej grupie i niezależne, pełne obserwacje, o ile nie podano inaczej.

1. W grupie A nikt z 30 obserwowanych nie zrezygnował. Podaj dokładną górną granicę w procentach i przybliżenie 3/n. **(2 pkt)**
2. W grupie B nikt ze 100 obserwowanych nie zrezygnował. Podaj obie granice i porównaj je z A. **(2 pkt)**
3. Okazuje się, że w B zarejestrowano 120 osób, ale znamy wynik 30-dniowy tylko u 100. Czy można użyć `n = 120`? Co trzeba dopisać do wniosku z obliczenia dla 100? **(2 pkt)**
4. Czy te wyniki dowodzą, że B ma niższe ryzyko od A? Uzasadnij. **(2 pkt)**
