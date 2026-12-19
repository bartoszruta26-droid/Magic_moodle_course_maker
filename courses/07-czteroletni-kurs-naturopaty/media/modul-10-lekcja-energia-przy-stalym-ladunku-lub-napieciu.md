# Moduł 10. Energia kondensatora: stałe napięcie czy stały ładunek?

Rok I · Semestry I–II · Biofizyka i bioelektryczność organizmu  
[Wróć do programu](../course.md) · Czas: około 15 minut  
Punkt wyjścia: [Pojemność a ładunek](modul-10-lekcja-pojemnosc-a-ladunek.md).

## Cel

Po lekcji przewidzisz przeciwny kierunek zmiany energii przy zwiększeniu pojemności, zależnie od tego, czy w porównaniu stałe jest napięcie, czy ładunek.

## Teoria

Ładunek Q, pojemność C i napięcie V wiąże zależność Q = C × V. Energię zgromadzoną w idealnym kondensatorze można zapisać jako **E = C × V² / 2** albo **E = Q² / (2 × C)**. Wzory opisują tę samą energię. Wybierz ten, który zawiera wielkość utrzymywaną stałą:

- przy tym samym **napięciu** większa pojemność oznacza większą energię,
- przy tym samym **ładunku** większa pojemność oznacza mniejszą energię, bo odpowiada jej niższe napięcie.

Porównujemy fikcyjne stany końcowe, nie sposób osiągnięcia tych stanów. Dla jednostek µF i V otrzymujemy µJ; ten sam wynik daje użycie µC i µF w drugim wzorze. Wszystkie przykłady wykonujemy na papierze, bez budowy obwodu.

## Przykład rozwiązany

Porównaj karty z pojemnościami **2 µF** i **4 µF**. Przy stałym **V = 3 V** energie to **9 µJ** i **18 µJ**. Gdy zamiast napięcia ustalimy wspólny **Q = 6 µC**, energie wyniosą **9 µJ** i **4,5 µJ**. Pierwsza karta może być w obu porównaniach identyczna, bo 2 µF × 3 V = 6 µC. Druga już nie: przy 6 µC jej napięcie wynosi tylko 1,5 V.

## Praktyka samodzielna

Masz dwie nowe karty: A ma **3 µF**, B ma **6 µF**.

1. Przy wspólnym napięciu **2 V** oblicz dla obu kart ładunek i energię. Ile razy zmieniła się energia?
2. Przy wspólnym ładunku **6 µC** oblicz dla obu kart napięcie i energię. Ile razy zmieniła się energia?
3. Ktoś mówi: „Po podwojeniu pojemności przy niezerowym napięciu zarówno ładunek, jak i napięcie pozostają takie same”. Wyjaśnij błąd jednym zdaniem.

## Odpowiedzi z uzasadnieniem

1. **A:** 6 µC i 6 µJ. **B:** 12 µC i 12 µJ. Energia B jest dwukrotnie większa, bo przy stałym V we wzorze zmienia się tylko C.
2. **A:** 2 V i 6 µJ. **B:** 1 V i 3 µJ. Energia B jest równa połowie energii A, bo przy stałym Q pojemność znajduje się w mianowniku. Ten sam wynik da 6 µF × (1 V)² / 2.
3. Nie jest to możliwe w tym modelu: Q = C × V, więc przy podwojeniu C i niezerowym V co najmniej jedna z pozostałych wielkości musi się zmienić.

Źródło: [OpenStax, *University Physics Volume 2*, §8.3: energia zgromadzona w kondensatorze](https://openstax.org/books/university-physics-volume-2/pages/8-3-energy-stored-in-a-capacitor). To ćwiczenie z idealnego modelu fizycznego, nie model działania organizmu ani wskazówka dotycząca zabiegu.
