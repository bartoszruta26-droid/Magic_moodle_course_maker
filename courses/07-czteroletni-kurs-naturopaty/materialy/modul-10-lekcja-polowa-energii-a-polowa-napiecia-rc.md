# Moduł 10. Kondensator: połowa napięcia nie oznacza połowy energii

**Cel:** obliczyć, kiedy w rozładowującym się kondensatorze zostaje połowa energii, i odróżnić ten moment od chwili, w której napięcie spada o połowę.

## Teoria

W idealnym obwodzie RC rozładowywanym przez opornik, bez źródła, napięcie maleje według zależności U(t) = U₀·exp(−t/τ), gdzie τ = RC. Energia kondensatora wynosi E = C·U²/2. Po podstawieniu wynika, że **E(t)/E₀ = exp(−2t/τ)**. Energia maleje więc z czasem charakterystycznym τ/2, a napięcie z czasem τ. Energia utracona przez kondensator zamienia się w tym modelu w ciepło w oporniku.

## Przykład rozwiązany

Jeśli początkowa energia wynosi 80 µJ, to przy napięciu równym połowie początkowego zostaje 80 × (1/2)² = **20 µJ**. Wydzieliło się więc **60 µJ**, nie 40 µJ. Połowa energii pozostaje wcześniej, gdy napięcie wynosi U₀/√2, czyli około 71% wartości początkowej.

## Zadanie do samodzielnego wykonania

W papierowym przykładzie τ = 4 s, U₀ = 4 V i E₀ = 48 µJ. Oblicz czas do połowy początkowej energii i czas do połowy napięcia. Ile energii zostaje w drugiej chwili? Podaj też napięcie w pierwszej chwili. Przyjmij ln 2 ≈ 0,693.

## Odpowiedź i uzasadnienie

- Połowa energii: **(4 s / 2)·ln 2 ≈ 1,39 s**, a napięcie wtedy wynosi 4/√2 ≈ **2,83 V**.
- Połowa napięcia: **4 s·ln 2 ≈ 2,77 s**. W kondensatorze pozostaje **12 µJ**, a w oporniku do tej chwili wydzieliło się 36 µJ.

Wyniki są modelem liczbowym, nie instrukcją pracy z instalacją lub badania człowieka. Źródła: [OpenStax, rozładowanie obwodu RC](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits) oraz [energia kondensatora](https://openstax.org/books/university-physics-volume-2/pages/8-3-energy-stored-in-a-capacitor).
