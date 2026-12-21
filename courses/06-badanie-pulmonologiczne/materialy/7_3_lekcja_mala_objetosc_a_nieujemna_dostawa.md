# 7.3. Mały wdech w modelu nie daje ujemnej dostawy świeżego powietrza

**Cel:** odróżnisz brak dopływu do końca rury od ujemnego wyniku odejmowania i sprawdzisz, kiedy uśrednianie impulsów przed obliczeniem zmienia wynik. Model nie służy do odtwarzania oddychania człowieka ani oceny pacjenta.

## Teoria

Wyobraź sobie fikcyjną rurę pomiędzy wejściem a komorą. W symulacji na początku każdego niezależnego impulsu rura zawiera początkowy gaz, a przepływ wypiera go bez mieszania. Nowy gaz dociera do komory dopiero, gdy przesunięta objętość V przekroczy objętość rury D. W takim modelu objętość nowego gazu w komorze to **max(V − D, 0)**. Jeśli V < D, ujemna różnica V − D mówi, ile brakuje do pokonania progu, a nie że z komory ubyło tyle nowego gazu.

Rura pokazuje jedno ograniczenie pojęcia przestrzeni martwej. Rzeczywiste drogi oddechowe nie są taką rurą: gazy mogą się mieszać, a to ćwiczenie nie wyznacza rzeczywistej wentylacji pęcherzykowej.

## Rozwiązany przykład

D = 150 mL. Dwa niezależne impulsy mają 100 i 200 mL. Pierwszy doprowadza do komory **0 mL** nowego gazu, drugi **50 mL**. Razem jest 50 mL. Średnia objętość dwóch impulsów to 150 mL, ale podstawienie jej zamiast obu pomiarów dałoby 0 mL dla obu. Mały impuls nie może odjąć części dopływu z innego impulsu.

## Zadanie

D = 120 mL. Trzy niezależne impulsy to 60, 130 i 200 mL. Dla każdego podaj ilość nowego gazu w komorze. Oblicz sumę oraz wynik błędnej metody: najpierw uśrednij objętość impulsu, potem zastosuj regułę progu i pomnóż przez trzy. Wyjaśnij różnicę.

## Odpowiedź i uzasadnienie

Osobne wyniki to **0, 10 i 80 mL**; suma **90 mL**. Średnia objętość to 390/3 = 130 mL, więc błędna metoda daje 3 × (130 − 120) = **30 mL**. Błąd wynika z podstawienia średniej do reguły z progiem. Niedobór 60 mL z pierwszego impulsu nie jest ujemnym dopływem do komory i nie odejmuje się go od pozostałych.

Źródło pojęcia przestrzeni martwej: [OpenStax, Anatomy and Physiology 2e, §22.3](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing). Rura, wartości i reguła w tym zadaniu są dydaktyczne.
