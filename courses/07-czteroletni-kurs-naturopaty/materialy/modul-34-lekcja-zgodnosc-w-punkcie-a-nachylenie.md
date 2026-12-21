# Semestr III · Moduł 34. Zgodność w jednym punkcie nie potwierdza skali

**Cel:** rozpoznawać, kiedy błąd odczytu wynika ze zmiany nachylenia, a nie z jednego stałego przesunięcia.

## Teoria

W prostym modelu liniowym odczyt przyrządu y opisuje zależność `y = a + b × x`, gdzie x to wartość wzorca, a to przesunięcie, a b to nachylenie. Jeżeli b = 1, odczyt różni się od wzorca o stałe a. Przy innym b błąd zmienia się wraz z wartością wzorca i może raz być dodatni, a raz ujemny. Jeden punkt zgodności nie potwierdza poprawnego nachylenia ani całego zakresu. Dwa różne punkty pozwalają wyznaczyć prostą **w założonym modelu**, ale nie dowodzą, że rzeczywisty przyrząd zachowuje się liniowo.

## Rozwiązany przykład

W symulatorze tor A pokazuje `y = x`, a tor B pokazuje `y = 10 + 0,8 × x`. Dla wzorca 50 oba pokazują 50. Przy wzorcu 20 tor B pokazuje 26 (błąd +6), a przy wzorcu 80 pokazuje 74 (błąd −6). Odjęcie 6 od wszystkich odczytów skorygowałoby dolny punkt, lecz pogorszyłoby górny: nowy odczyt 68 dla wzorca 80 dałby błąd −12.

## Zadanie samodzielne

W fikcyjnym torze C dla wzorca 20 odczyt wynosi 14, a dla wzorca 80 wynosi 86. Załóż liniowość **tylko na potrzeby zadania**. Wyznacz b jako zmianę odczytu podzieloną przez zmianę wartości wzorca, następnie oblicz a. Co pokaże tor przy x = 50? Na jaki x wskazuje odczyt y = 62? Podaj też przykładową kontrolę, którą warto wykonać, zanim użyje się modelu w szerszym zakresie.

## Odpowiedź i uzasadnienie

`b = (86 − 14)/(80 − 20) = 1,2` i `a = 14 − 1,2 × 20 = −10`. Przy x = 50 odczyt wynosi **50**, mimo że skala jest nachylona inaczej niż `y = x`. Dla y = 62 dostajemy `x = (62 + 10)/1,2 = 60`. Przed użyciem modelu warto porównać kilka dodatkowych, niezależnych punktów wzorcowych w zakresie pracy, np. 30 i 70, oraz powtórzyć odczyty. Dwa punkty wyznaczające prostą nie sprawdzają, czy odczyty pośrodku rzeczywiście do niej pasują.

Źródło: [NIST/SEMATECH, Issues in calibration](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc31.htm). Dane i jednostki są umowne; ćwiczenie nie dotyczy oceny żadnego rzeczywistego wyniku laboratoryjnego.
