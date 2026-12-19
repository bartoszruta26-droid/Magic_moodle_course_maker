# Moduł 72. Gdy wynik łączny odwraca porównanie w podgrupach

**Cel:** Obliczysz odsetki w dwóch z góry opisanych podgrupach i rozpoznasz, jak różne proporcje tych podgrup mogą odwrócić wynik łączny.

## Teoria

Odsetek łączny to suma zaliczeń podzielona przez sumę uczestników. Większa podgrupa ma w nim większą wagę. Jeśli dwie metody porównujemy w grupach o innym składzie, ich odsetki łączne mogą wskazać inny kierunek niż porównania w każdej podgrupie. To tzw. paradoks Simpsona. Nie zakładaj jednak, że któryś wynik automatycznie jest „prawdziwym efektem”. Zależy to od pytania, sposobu przydziału i od tego, czy cechę podziału ustalono przed ćwiczeniem, czy powstała po nim.

## Przykład rozwiązany

W fikcyjnym warsztacie kursanci wykonują zadanie polegające na przepisaniu znaków z kart. Porównujemy dwie instrukcje, A i B, na poziomie podstawowym i zaawansowanym. Poziom zapisano przed ćwiczeniem.

| Poziom | Zaliczono przy A | Zaliczono przy B |
|---|---:|---:|
| Podstawowy | 9/10 = 90% | 72/90 = 80% |
| Zaawansowany | 18/90 = 20% | 1/10 = 10% |
| Łącznie | 27/100 = 27% | 73/100 = 73% |

Przy A odsetek jest wyższy o 10 punktów procentowych na każdym poziomie. Ale A miała głównie trudniejsze zadania, a B głównie łatwiejsze. W swoich faktycznych grupach B miała wyższy odsetek łączny. Gdyby obu instrukcjom nadać te same umowne wagi, po połowie na poziom, porównanie wyniosłoby 55% dla A i 45% dla B. To przeliczenie na wspólny skład, a nie odsetek zaobserwowany w warsztacie ani dowód wpływu instrukcji.

## Ćwiczenie samodzielne

W drugim fikcyjnym warsztacie wynik zapisano jak niżej. Każdy uczestnik wykonał jedno zadanie.

| Poziom | Zaliczono przy C | Zaliczono przy D |
|---|---:|---:|
| Podstawowy | 6/8 | 20/32 |
| Zaawansowany | 8/32 | 1/8 |

1. Oblicz odsetek dla każdej instrukcji na każdym poziomie i odsetek łączny. Gdzie zmienia się kierunek porównania?
2. Przelicz obie instrukcje dla wspólnego składu: po 50% na każdy poziom.
3. Napisz jedno zdanie, które oddzieli to, co opisuje tabela, od twierdzenia o skuteczności instrukcji.

## Odpowiedź i uzasadnienie

1. Podstawowy: C 75%, D 62,5%. Zaawansowany: C 25%, D 12,5%. C wypada wyżej na obu poziomach. Łącznie C ma 14/40 = 35%, D ma 21/40 = 52,5%. Łączny kierunek się odwraca; 32 z 40 osób w C było na poziomie zaawansowanym, a w D tylko 8 z 40.
2. C: (75% + 25%)/2 = 50%. D: (62,5% + 12,5%)/2 = 37,5%. Wspólne wagi usuwają tę różnicę w składzie z samego przeliczenia.
3. Przykład: „D miała wyższy odsetek w faktycznych grupach, a C wyższy na każdym poziomie zadania; bez wiedzy o przydziale i innych różnicach nie wynika z tego, która instrukcja spowodowała lepszy wynik”.

[Program kursu, semestr VI](../course.md#rok-iii--semestr-vi) · [E. H. Simpson, oryginalny artykuł o interpretacji tabel kontyngencji](https://doi.org/10.1111/j.2517-6161.1951.tb00088.x). Liczby są wyłącznie dydaktyczne i nie opisują terapii.
