# 4.12. Jedne granice, dwie różne deklaracje

**Cel:** obliczyć ufność objęcia określonej części wyników i odróżnić ją od granic akceptacji. Zadanie pisemne, 8 pkt.

**Teoria:** statystyczny przedział tolerancji odpowiada na pytanie o część rozkładu, która mieści się między granicami, z określoną ufnością. Dla przedziału od minimum do maksimum, przy n niezależnych losowych obserwacjach z tego samego ciągłego rozkładu, ufność objęcia co najmniej części p wynosi `1 − n × p^(n−1) + (n−1) × p^n`. Wymaganie techniczne, np. dopuszczalne granice odczytu, jest osobną informacją.

**Przykład rozwiązany:** przy n=12 i celu p=0,75 wzór daje około 84,2% ufności. Nie należy zamieniać tych liczb miejscami: 75% to docelowa część wyników procesu, a 84,2% to ufność konstrukcji przedziału.

## Zadanie
Fikcyjne stanowisko dydaktyczne dało 18 niezależnych odczytów ciągłego modelu; minimum to 28, maksimum 44 jednostki umowne. Porównaj dwa cele: objąć co najmniej 75% albo co najmniej 90% wyników procesu. W obu przypadkach wymagana ufność wynosi 95%.

1. Oblicz ufność dla obu celów. Którą deklarację wspiera przedział 28–44 przy założonym modelu?
2. Dokument ćwiczenia osobno podaje zakres akceptacji 30–42. Czy spełnienie jednej z deklaracji oznacza, że wszystkie obserwacje spełniły wymóg 30–42? Uzasadnij.
3. Dwa z 18 zapisów okazały się kopiami innych odczytów. Dlaczego nie wolno zostawić n=18? Podaj nową liczbę niezależnych obserwacji, zakładając, że wszystkie pozostałe są niezależne. Nie przeliczaj ufności.

Źródło: [NIST, przedział z minimum i maksimum](https://itl.nist.gov/div898/handbook/prc/section2/prc264.htm). Dane nie są zakresem referencyjnym ani wynikiem badania osoby.
