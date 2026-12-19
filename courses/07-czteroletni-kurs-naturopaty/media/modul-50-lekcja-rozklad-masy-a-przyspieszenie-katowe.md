# Moduł 50. Ta sama masa, inne przyspieszenie kątowe

**Cel:** przewidzieć, jak rozkład masy wpływa na przyspieszenie przy tym samym momencie siły.

## Teoria

Moment siły opisuje działanie obracające wokół osi. Nie mówi jednak sam, jak szybko zmienia się prędkość obrotu. W papierowym modelu sztywnego układu ze stałą osią, bez uwzględniania tarcia, obowiązuje `α = τ / I`, gdzie `τ` to moment wypadkowy, a `I` to moment bezwładności względem tej osi. Dla punktowych ciężarków `I = suma(m × r²)`. Zatem ta sama masa umieszczona dwa razy dalej od osi wnosi cztery razy większy wkład do momentu bezwładności.

Nie myl odległości ciężarka od osi z ramieniem siły, którą model wprawia się w ruch. Można zmienić pierwszą bez zmiany drugiej.

## Przykład rozwiązany

Rozważamy rysunek lekkiego krążka, którego własną bezwładność pomijamy. Ma dwa symetryczne punkty o masie 0,10 kg każdy. Gdy oba leżą w odległości 0,10 m od osi, `I = 2 × 0,10 × 0,10² = 0,002 kg·m²`. Po przeniesieniu obu na 0,20 m `I = 0,008 kg·m²`. Dla momentu wypadkowego 0,024 N·m przyspieszenie wynosi odpowiednio **12** i **3 rad/s²**. Masa i moment siły nie zmieniły się; zmieniło się rozłożenie masy.

## Praktyka samodzielna

Na dwóch rysunkach widzisz po dwa symetryczne punkty. Krążek znów pomijamy, a oś się nie przemieszcza.

| Rysunek | Masa każdego punktu | Odległość od osi | Moment wypadkowy |
|---|---:|---:|---:|
| A | 0,20 kg | 0,10 m | 0,012 N·m |
| B | 0,20 kg | 0,20 m | 0,012 N·m |

1. Oblicz moment bezwładności i przyspieszenie w A i B.
2. Jaki moment wypadkowy dałby w B przyspieszenie obliczone dla A?
3. Czy z samego momentu bezwładności można określić bieżącą prędkość obrotu?

## Odpowiedź i uzasadnienie

1. A: **0,004 kg·m²** i **3 rad/s²**. B: **0,016 kg·m²** i **0,75 rad/s²**. Dwukrotna odległość dała czterokrotny moment bezwładności, a przy stałym momencie siły jedną czwartą przyspieszenia.
2. **0,048 N·m**, ponieważ 0,016 × 3 = 0,048.
3. **Nie.** Moment bezwładności opisuje rozkład masy względem osi. Bieżąca prędkość zależy m.in. od stanu początkowego i wcześniejszego ruchu.

To zadanie z mechaniki na rysunku, nie instrukcja konstruowania lub dobierania wyrobu wspomagającego.

**Źródło:** [OpenStax, University Physics, §10.4 i §10.7](https://openstax.org/books/university-physics-volume-1/pages/10-summary).
