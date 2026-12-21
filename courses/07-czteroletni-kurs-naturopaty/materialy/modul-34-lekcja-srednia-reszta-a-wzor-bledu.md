# Moduł 34. Średnia reszta równa zeru może ukryć wzór błędu

**Cel:** obliczysz reszty względem fikcyjnego modelu pomiaru i rozpoznasz uporządkowany wzór, którego nie widać w średniej.

## Teoria

Reszta to obserwacja minus przewidywanie modelu. Reszta dodatnia oznacza odczyt wyższy od przewidywania, a ujemna niższy. Przeciwne znaki mogą się znieść przy obliczaniu średniej. Dlatego warto zestawić reszty z kolejnymi poziomami badanego sygnału, zamiast używać wyłącznie ich średniej lub jednego wskaźnika dopasowania. Uporządkowany wzór może wskazywać niedopasowanie, ale sam nie wyjaśnia jego przyczyny.

## Przykład rozwiązany

Fikcyjna prosta przewiduje 10, 20, 30 i 40 punktów dla czterech rosnących poziomów. Odczyty z papierowej makiety to 11, 19, 29 i 41. Reszty wynoszą **+1, −1, −1, +1**, a ich średnia jest równa 0. Po ułożeniu ich według poziomu widać wartości dodatnie na krańcach i ujemne pośrodku. Nie oznacza to czterech poprawnych odczytów ani nie dowodzi konkretnej przyczyny. Zapisujemy wzór i potrzebę niezależnej kontroli.

## Ćwiczenie samodzielne

Dla tej samej prostej porównaj dwa fikcyjne zestawy: A daje 12, 18, 28 i 42, a B daje 12, 18, 32 i 38 punktów. Policz reszty, średnią resztę i średnią wartość bezwzględną reszt. Który zestaw ma wzór „krańce dodatnie, środek ujemny”? Czy drugi został przez to zwalidowany?

## Odpowiedź i uzasadnienie

A: **+2, −2, −2, +2**; B: **+2, −2, +2, −2**. W obu średnia wynosi **0**, a średnia wartość bezwzględna **2**. Wzór krańców widać w A. B ma inny układ, ale cztery punkty i dwie zbieżne statystyki nie potwierdzają adekwatności modelu. Zależnie od planu można powtórzyć odczyty na niezależnych kartach, zanotować kolejność oraz sprawdzić, czy wzór występuje nadal. Nie ma tu procedury laboratoryjnej ani progów medycznych.

Źródło: [NIST/SEMATECH, How can I tell if a model fits my data?](https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd44.htm).
