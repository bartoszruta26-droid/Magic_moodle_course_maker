# Zadanie oceniane 12.8. Iloraz ryzyka a skala logarytmiczna

**Cel:** W fikcyjnym zestawie obliczysz łączny iloraz na podstawie średniej ważonej logarytmów i odróżnisz go od średniej surowych ilorazów.

## Teoria i przykład rozwiązany

Jeśli porównujemy ryzyko w grupie A z ryzykiem w grupie B, iloraz RR = 1 oznacza równe ryzyko w obu grupach. Para 0,5 i 2 leży po przeciwnych stronach 1 w sensie mnożenia: są to wartości odwrotne. Na skali logarytmu naturalnego mają równe odległości od zera i przeciwne znaki.

W ćwiczeniu zastosujemy uproszczone łączenie: przelicz ilorazy na logarytmy, oblicz ich średnią ważoną, a potem wróć przez funkcję wykładniczą. Wagi podano z góry; w rzeczywistej analizie trzeba uzasadnić sposób ich wyznaczenia.

Przykład: przy RR 0,5 i 2 z równymi wagami średnia logarytmów jest równa 0, więc łączny RR wynosi exp(0) = 1. Średnia surowa wyniosłaby 1,25, ale to nie wynik tej metody.

## Zrób samodzielnie

W dwóch fikcyjnych badaniach nad odsetkiem ukończenia ćwiczenia odczytu wykresów RR wynoszą 0,25 i 4. W obu porównanie jest zapisane w tym samym kierunku. Możesz użyć: ln(4) = 2 ln(2), ln(0,25) = −2 ln(2) i exp(−ln(2)) = 0,5.

1. Oblicz wynik przy wagach 1 i 1. Wyjaśnij, czemu nie jest to dowód, że w obu badaniach zaobserwowano równy wynik. (3 pkt)
2. Oblicz wynik przy wagach 3 dla RR 0,25 i 1 dla RR 4. Następnie dla porównania oblicz średnią ważoną surowych ilorazów. (3 pkt)
3. Czy z tych wyników można ustalić, o ile punktów procentowych różniło się ukończenie ćwiczenia? Jakiej informacji brakuje? (2 pkt)

**Źródło:** [Cochrane Handbook, rozdział 6: skala ilorazów](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) i [rozdział 10: średnia ważona](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10).
