# 4.12. Pół okresu kasuje jedną składową, ale nie drugą

**Cel:** sprawdzisz, czy średnia dwóch odczytów oddalonych o pół okresu usuwa zakłócenie zawierające dwie składowe okresowe. Używamy fikcyjnego sygnału kontroli urządzenia, bez próbek pacjentów i bez zaleceń dotyczących czasu pobrania.

## Teoria

Niech m oznacza stałe tło, a θ fazę podstawowego cyklu. Zapis x(θ) = m + A cos θ + B cos(2θ) zawiera zakłócenie powtarzające się raz na cykl i zakłócenie powtarzające się dwa razy na cykl. Pół cyklu podstawowego dodaje π do θ. Pierwszy cosinus zmienia wtedy znak, drugi zaś przesuwa się o pełny własny cykl 2π i zachowuje wartość. Średnia pary to więc **m + B cos(2θ)**, a nie zawsze m.

Dla dokładnie tego uproszczonego modelu cztery odczyty co ćwierć cyklu ze wspólnej fazy początkowej kasują obie składowe przy równych wagach. Nie jest to gwarancja dla dowolnego zakłócenia; np. składowa powtarzająca się cztery razy na cykl może nadal dać to samo odchylenie we wszystkich czterech punktach.

## Rozwiązany przykład

Dla m = 80, A = 6 i B = 2 otrzymujemy:

| Faza cyklu podstawowego | 0 | 1/4 | 1/2 | 3/4 |
|---|---:|---:|---:|---:|
| Odczyt | 88 | 78 | 76 | 78 |

Średnia pary 0 i 1/2 to 82, a pary 1/4 i 3/4 to 78. W obu parach pierwsza składowa znika, ale druga pozostaje ze znakiem zależnym od fazy. Średnia wszystkich czterech wyników wynosi 80. To wniosek o modelu, a nie dowód braku innych błędów.

## Zadanie

Kontrolny sygnał ma m = 50, A = 4 i B = 3. Oblicz odczyty w fazach 0, 1/4, 1/2 i 3/4. Podaj średnią każdej pary oddalonej o pół cyklu oraz średnią czterech odczytów. Która składowa tłumaczy różnicę między parami?

## Odpowiedź i uzasadnienie

Odczyty to **57, 47, 49, 47**. Średnia pary 0 i 1/2 wynosi **53**, a 1/4 i 3/4 **47**. Średnia czterech odczytów to **50**. W każdej parze składnik cos(2θ) zachowuje znak, ale między parami zmienia się z +1 na −1. Dlatego różnica 6 jednostek to dwukrotna amplituda drugiej składowej w tych konkretnych fazach, a nie zmiana tła m.

Źródło pojęcia okresu: [OpenStax, Calculus Volume 1, §1.3](https://openstax.org/books/calculus-volume-1/pages/1-3-trigonometric-functions). Bilans odczytów wyprowadzono powyżej.
