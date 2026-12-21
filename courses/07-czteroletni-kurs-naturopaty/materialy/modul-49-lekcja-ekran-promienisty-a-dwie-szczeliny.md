# Moduł 49. Ekran promienisty tworzy dwie szczeliny wymiany

**Cel:** obliczyć, jak wstawienie nieprzezroczystego ekranu zmienia ustalony strumień promieniowania między dwiema czarnymi płytami w idealnym modelu.

## Teoria

Wyobraź sobie bardzo duże, równoległe płyty, których temperatury są utrzymywane na stałych poziomach. Wymieniają ciepło tylko przez promieniowanie. Bez ekranu gęstość strumienia to `q₀ = σ(T_g⁴ − T_z⁴)`, gdzie temperatury są w kelwinach. Wstawiamy nieprzezroczysty ekran o tej samej emisyjności `ε` po obu stronach. W modelu obie strony ekranu mają tę samą temperaturę, a ekran nie odbiera ani nie oddaje ciepła inną drogą.

Po ustaleniu temperatury ekranu strumień w pierwszej szczelinie ma tę samą wartość co w drugiej. Dla pary „czarna płyta i ekran” każda szczelina ma ten sam bezwymiarowy opór promienisty `1/ε` przy porównaniu różnicy `σT⁴` na jej końcach. Opory sumują się: `q = q₀ / (2/ε)`. Nawet ekran czarny, z `ε = 1`, zmniejsza strumień do połowy w tym modelu, mimo że sam także emituje.

## Rozwiązany przykład

Niech bez ekranu wynik wynosi 96 W/m². Ekran czarny daje `96/2 = 48 W/m²`. Przy ekranie o `ε = 0,50` każda szczelina ma opór 2, więc strumień to `96/(2+2) = 24 W/m²`. Nie sumujemy 24 i 24 jako przepływu do zimnej płyty: ta sama energia przechodzi kolejno przez obie szczeliny.

## Zadanie

W innym fikcyjnym modelu bez ekranu jest 120 W/m². Policz strumień dla czarnego ekranu i dla ekranu o `ε = 0,25` po obu stronach. Wskaż procent strumienia początkowego, który dociera do chłodniejszej płyty w obu przypadkach. Czy kalkulacja automatycznie obowiązuje, jeśli ekran dotknie jednej płyty?

## Odpowiedź i uzasadnienie

- Czarny ekran: **60 W/m²**, czyli **50%** pierwotnego strumienia.
- Ekran o emisyjności 0,25: opory 4 i 4 dają **15 W/m²**, czyli **12,5%** pierwotnego strumienia.
- **Nie.** Po zetknięciu dochodzi droga przewodzenia, a model dwóch oddzielnych szczelin promienistych przestaje opisywać cały bilans.

To ćwiczenie rachunkowe, a nie projekt izolacji lub aparatury. Nie uwzględnia przewodzenia, ruchu gazu ani strat na krawędziach. Źródło: [NPTEL, Radiative Heat Transfer: Radiation Shields](https://archive.nptel.ac.in/content/storage2/courses/103103032/module7/lec32/1.html).
