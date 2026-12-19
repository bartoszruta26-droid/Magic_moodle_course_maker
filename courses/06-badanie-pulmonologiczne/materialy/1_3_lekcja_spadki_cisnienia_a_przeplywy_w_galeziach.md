# 1.3. Kiedy dodajemy spadki ciśnienia, a kiedy przepływy?

**Cel:** rozpoznasz, jak zmienia się rachunek przepływu po połączeniu tych samych dwóch przewodów jeden za drugim albo w dwóch gałęziach. To papierowy model fizyczny do rozdziału [1.3](../1_3_fizjologia_oddychania.md), bez prób oddechowych.

## Teoria

W modelu przepływ się ustalił, przewody są sztywne, nie ma wycieków ani gromadzenia płynu, a opór każdego odcinka jest stały. Przepływ objętościowy to `Q = ΔP/R`: różnica ciśnień `ΔP` podzielona przez opór `R`.

- **Jeden przewód za drugim:** ta sama objętość w jednostce czasu przechodzi przez oba odcinki. Dodają się ich spadki ciśnienia, więc w tym modelu dodają się opory.
- **Dwie gałęzie między tymi samymi punktami:** obie mają tę samą różnicę ciśnień między wlotem a wylotem. Dodają się przepływy w gałęziach, a nie ich spadki ciśnienia.

## Rozwiązany przykład

Całkowita różnica ciśnień to 12 jednostek, a opory odcinków wynoszą 2 i 4 w zgodnych jednostkach.

- **Szeregowo:** `Q = 12/(2 + 4) = 2` jednostki objętości na sekundę. Spadki na odcinkach to `2 × 2 = 4` i `2 × 4 = 8`, razem 12.
- **Równolegle:** obie gałęzie mają różnicę 12. Przepływy to `12/2 = 6` i `12/4 = 3`, razem 9 jednostek objętości na sekundę.

## Samodzielna praktyka

W nowym rysunku całkowita różnica ciśnień to 18. Oba odcinki mają opór 3. Oblicz przepływ układu i spadek ciśnienia na każdym odcinku przy połączeniu szeregowym. Następnie oblicz przepływy w gałęziach i na ich wspólnym wlocie po połączeniu równoległym. Czy w obu modelach jeden odcinek ma ten sam spadek ciśnienia?

### Odpowiedź i uzasadnienie

Szeregowo przepływ wynosi `18/(3 + 3) = 3` na każdym odcinku, a spadek na odcinku to `3 × 3 = 9`. Równolegle różnica ciśnień na każdej gałęzi wynosi 18, nie 9. Każda przewodzi `18/3 = 6`, a wspólny wlot przewodzi `6 + 6 = 12`. Ten rachunek nie wyznacza rzeczywistego oporu dróg oddechowych ani wyniku badania.

Źródło zależności między przepływem, różnicą ciśnień i oporem: [OpenStax College Physics 2e, §12.4](https://openstax.org/books/college-physics-2e/pages/12-4-viscosity-and-laminar-flow-poiseuilles-law).
