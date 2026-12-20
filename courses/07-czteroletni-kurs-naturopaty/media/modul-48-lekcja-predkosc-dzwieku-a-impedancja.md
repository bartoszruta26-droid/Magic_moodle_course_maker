# Moduł 48. Ta sama prędkość dźwięku a inne odbicie

Rok II, semestr IV · [Wróć do programu](../course.md) · [Odbicie, przejście i pochłanianie](modul-48-lekcja-odbicie-a-przejscie-fali.md)

**Cel:** obliczysz, ile natężenia fali odbija się od granicy dwóch modelowych materiałów, i sprawdzisz, czy taka sama prędkość dźwięku wystarcza do braku odbicia.

## Teoria

Impedancja akustyczna materiału to iloczyn jego gęstości i prędkości dźwięku: **Z = ρc**. Przy prostopadłym padaniu płaskiej fali na płaską granicę dwóch jednorodnych ośrodków udział natężenia odbitego w padającym wynosi **R = ((Z₂ − Z₁)/(Z₂ + Z₁))²**. Prędkość jest tylko jednym z czynników: równe prędkości przy różnych gęstościach mogą dawać różne impedancje. Wynik R jest ułamkiem natężenia, nie amplitudą ciśnienia.

## Przykład rozwiązany

Na papierze ośrodek A ma umowne ρ = 2 i c = 3, więc Z = 6. Ośrodek B ma ρ = 4 i c = 3, więc Z = 12. Prędkości są równe, a mimo to **R = ((12 − 6)/(12 + 6))² = 1/9 ≈ 11,1%**. To małe, ale niezerowe odbicie w modelu.

## Zrób samodzielnie

Fala przychodzi z A (ρ = 2, c = 3). Porównaj dwie oddzielne granice:

| Drugi ośrodek | Gęstość ρ | Prędkość c |
|---|---:|---:|
| C | 3 | 2 |
| D | 6 | 3 |

1. Oblicz impedancję C i D, a następnie procent natężenia odbitego na każdej granicy.
2. Przy której granicy prędkość dźwięku się zmienia, a model nie przewiduje odbicia?
3. Czy można dostać ujemny procent odbicia, zamieniając kolejność dwóch ośrodków w tym wzorze?

**Odpowiedź:** C: Z = 6, więc R = 0 mimo zmiany prędkości. D: Z = 18, więc R = ((18 − 6)/(18 + 6))² = 1/4, czyli **25%**, mimo równej prędkości. Po zamianie kolejności zmienia się znak licznika przed podniesieniem do kwadratu, ale nie zmienia się udział natężenia odbitego.

To symulacja na papierze, nie obliczenie dla konkretnej tkanki, aparatu lub zabiegu. Źródło: [OpenStax, College Physics, §17.7: Ultrasound](https://openstax.org/books/college-physics-ap-courses-2e/pages/17-7-ultrasound).
