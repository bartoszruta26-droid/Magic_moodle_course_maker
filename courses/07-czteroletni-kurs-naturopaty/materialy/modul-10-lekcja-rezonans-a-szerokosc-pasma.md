# Moduł 10. Ten sam rezonans, różna szerokość pasma

**Cel:** odróżnić położenie maksimum mocy od szerokości pasma wokół niego w szeregowym modelu RLC.

## Teoria

Częstotliwość kątowa rezonansu **ω₀ = 1/√(LC)** mówi, gdzie średnia moc osiąga maksimum. Szerokość pasma **Δω** to różnica między dwiema częstotliwościami kątowymi, dla których średnia moc spada do połowy **własnego** maksimum danego obwodu. Dla idealizowanego szeregowego RLC, przy stałym napięciu skutecznym źródła, **Δω = R/L**, a dobroć **Q = ω₀/Δω**. Większy opór przy tej samej cewce i pojemności może zatem rozszerzyć pasmo bez przesuwania rezonansu. Nie oznacza większej mocy szczytowej: w tym modelu maksimum wynosi **Uₛₖ²/R**.

## Przykład rozwiązany

Dwa fikcyjne obwody mają L = 0,10 H, C = 100 µF i napięcie skuteczne 4 V. W obu **ω₀ ≈ 316,2 rad/s**. Przy R = 4 Ω szerokość wynosi **40 rad/s**, Q ≈ **7,9** i moc maksymalna **4 W**. Przy R = 8 Ω szerokość wynosi **80 rad/s**, Q ≈ **4,0** i moc maksymalna **2 W**. Połowy maksimów to odpowiednio 2 W i 1 W, więc nie odczytujemy szerokości obu przebiegów przy tej samej liczbie watów.

## Zadanie samodzielne

W dwóch kolejnych modelach L = 0,20 H, C = 125 µF, Uₛₖ = 6 V, a rezystancje wynoszą 5 Ω i 10 Ω.

1. Oblicz rezonans i szerokość pasma każdego obwodu.
2. Oblicz Q oraz moc maksymalną każdego obwodu.
3. Wskaż obwód o szerszym paśmie. Czy ma on wyższe maksimum?

### Odpowiedź i uzasadnienie

1. **ω₀ = 200 rad/s** w obu. Szerokości wynoszą **25 i 50 rad/s**, czyli 5/0,20 i 10/0,20.
2. Dobroci to **8 i 4**. Moce maksymalne to **7,2 W i 3,6 W**.
3. Obwód **10 Ω** ma szersze pasmo, ale niższe maksimum. Szerokość zależy od R/L, a maksimum przy ustalonym napięciu jest odwrotnie proporcjonalne do R. To dwie cechy wykresu.

Ćwiczenie jest rachunkiem na papierze, nie instrukcją budowy ani użycia urządzeń medycznych.

**Źródło:** [OpenStax, University Physics, §15.5: rezonans i szerokość pasma](https://openstax.org/books/university-physics-volume-2/pages/15-5-resonance-in-an-ac-circuit).
