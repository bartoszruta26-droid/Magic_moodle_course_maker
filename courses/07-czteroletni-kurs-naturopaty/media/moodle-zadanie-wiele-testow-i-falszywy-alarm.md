# Zadanie Moodle · Jeden test a co najmniej jeden fałszywy alarm

[Powiązanie: moduł 104, metodologia badań](../course.md#rok-iv--semestr-viii) · 15 minut · 8 pkt · Zadanie otwarte do ręcznej oceny.

**Cel:** obliczyć prawdopodobieństwo co najmniej jednego fałszywego alarmu w modelu niezależnych testów i odróżnić je od poziomu błędu jednego testu.

## Teoria i przykład

Przyjmijmy model, w którym żadna z badanych różnic nie istnieje, każdy test daje fałszywy alarm z prawdopodobieństwem 5%, a testy są niezależne. Szansa braku alarmu w pojedynczym teście wynosi 0,95. Dla kilku niezależnych testów mnożymy te szanse. Aby policzyć szansę **co najmniej jednego** alarmu, odejmujemy wynik od 1.

Dla dwóch testów dostajemy **1 − 0,95² = 0,0975 = 9,75%**. To nie jest 5%, ale też nie dokładnie 10%: proste dodanie dwóch wartości 5% liczy dwa razy przypadki, w których oba testy alarmują. Ten rachunek nie mówi, jakie jest prawdopodobieństwo prawdziwości konkretnej hipotezy po zobaczeniu wyniku.

## Zadanie

W fikcyjnym projekcie szkoleniowym porównuje się dwa sposoby oznaczania kart. W modelu do ćwiczenia żaden sposób nie zmienia wyniku. Analiza A ma 4 niezależne testy, B ma 8 niezależnych testów; każdy test z osobna ma poziom błędu 0,05.

1. Oblicz dla A i B szansę co najmniej jednego fałszywego alarmu. Pokaż wyrażenia i zaokrąglij wynik procentowy do dwóch miejsc.
2. W projekcie C osiem pozycji raportu powstało przez skopiowanie tego samego wyniku osiem razy. Czy rachunek dla ośmiu niezależnych testów nadal pasuje? Podaj szansę alarmu w tym skrajnym modelu i uzasadnij.
3. Zespół chce w sumie ograniczyć prawdopodobieństwo choć jednego fałszywego alarmu do maksymalnie 5% dla ośmiu wcześniej określonych testów. Oblicz próg Bonferroniego na test. Wyjaśnij, dlaczego samo spełnienie takiego progu nie mówi o wielkości efektu.

## Klucz i punktacja

| Kryterium | Odpowiedź | Punkty |
| --- | --- | ---: |
| A | 1 − 0,95⁴ ≈ **18,55%**. | 2: wyrażenie i poprawny wynik |
| B | 1 − 0,95⁸ ≈ **33,66%**. | 2: wyrażenie i poprawny wynik |
| C | **5%**. Wszystkie wpisy są tym samym zdarzeniem: albo wszystkie zawierają alarm, albo żaden. | 2: wynik i uzasadnienie braku niezależności |
| Próg i ograniczenie | 0,05 / 8 = **0,00625** (0,625%). Suma maksymalnych błędów ośmiu testów wynosi 5%, więc stanowi górną granicę dla choć jednego błędu, także przy zależności. Próg nie zastępuje oszacowania wielkości efektu ani oceny jego znaczenia. | 2: próg i ograniczenie wniosku |

Źródło: [NIST/SEMATECH, metoda Bonferroniego](https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm). Ćwiczenie jest fikcyjne i nie dotyczy decyzji medycznych.
