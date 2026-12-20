# Moduł 49. Dwie szare powierzchnie: emisyjności nie wystarczy pomnożyć

**Cel:** Na modelu dwóch równoległych płyt obliczysz radiacyjny strumień ciepła netto i wyjaśnisz, dlaczego proste mnożenie emisyjności pomija część wymiany.

## Teoria

Przyjmijmy dwie bardzo rozległe, równoległe, nieprzezroczyste płyty szare, które widzą tylko siebie, oraz ośrodek między nimi, który nie pochłania promieniowania. Niech q₀ = σ(T₁⁴ − T₂⁴) oznacza strumień netto w W/m² dla dwóch powierzchni czarnych przy tych samych temperaturach. Dla emisyjności ε₁ i ε₂ większych od zera model daje:

**q = q₀ / (1/ε₁ + 1/ε₂ − 1).**

Część promieniowania niepochłoniętego w pierwszym spotkaniu odbija się i może wrócić na drugą płytę. Wzór uwzględnia kolejne odbicia. Iloczyn emisyjności opisuje tylko czynnik związany z pierwszym dotarciem i pochłonięciem, nie całą wymianę netto.

## Rozwiązany przykład

Dla przyjętych temperatur obie czarne płyty miałyby q₀ = 120 W/m². Gdy obie mają ε = 0,50, mianownik to 2 + 2 − 1 = **3**, więc q = **40 W/m²**. Dla porównania, proste mnożenie 120 × 0,50 × 0,50 dałoby 30 W/m². Jeżeli tylko płytę drugą zastąpimy czarną, mianownik wyniesie 2 + 1 − 1 = **2**, więc q = **60 W/m²**.

## Ćwiczenie samodzielne

W nowej parze temperatur q₀ = 90 W/m². Pierwsza płyta ma ε₁ = 0,25. Oblicz strumień netto, gdy druga płyta jest czarna, a potem gdy ma ε₂ = 0,50. Czy niższa wartość dla drugiej płyty oznacza odwrócenie kierunku przepływu?

## Odpowiedź i uzasadnienie

Dla płyty czarnej mianownik to **4 + 1 − 1 = 4** i q = **22,5 W/m²**. Dla drugiej płyty szarej mianownik to **4 + 2 − 1 = 5** i q = **18 W/m²**. Kierunek nie zmienia się: oba mianowniki są dodatnie, a znak q wynika z różnicy temperatur do czwartej potęgi. To tylko model wymiany radiacyjnej; nie obejmuje przewodzenia, konwekcji ani kontaktu z ciałem.

**Źródło:** [MIT Unified Engineering, §19.3: wymiana promieniowania między płaskimi powierzchniami](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node136.html). Ćwiczenie rachunkowe, nie instrukcja termoterapii.
