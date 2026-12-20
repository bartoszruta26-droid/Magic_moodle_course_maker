# 4.1. Połączone odchylenie powtarzalności nie jest średnią odchyleń

## Cel
Po lekcji obliczysz wspólne odchylenie powtarzalności z dwóch fikcyjnych serii o różnych liczebnościach i odróżnisz je od oceny przesunięcia średnich między seriami.

## Teoria
Każda seria zawiera powtórzenia tej samej próbki kontrolnej. Jeśli jest uzasadnione założenie o wspólnej wariancji wewnątrz serii, ich informacje można połączyć. Dla każdej serii obliczamy wagę **n − 1**, gdzie n jest liczbą powtórzeń, i mnożymy ją przez **kwadrat odchylenia standardowego s**. Sumę takich iloczynów dzielimy przez sumę wag. Dopiero wtedy wyciągamy pierwiastek. Wagi to stopnie swobody po oszacowaniu osobnej średniej w każdej serii.

Połączone odchylenie opisuje rozrzut **wokół średniej własnej serii**. Nie odpowiada na pytanie, czy między seriami wystąpiło przesunięcie średniej. Jeżeli rozrzuty wyraźnie zależą od warunków lub poziomu stężenia, nie należy bez sprawdzenia zastępować ich jedną wartością.

## Rozwiązany przykład
Fikcyjne odchylenia to 1 jednostka przy 3 powtórzeniach i 3 jednostki przy 7 powtórzeniach. Na potrzeby rachunku zakładamy wspólną wariancję i używamy wag 2 i 6. Wariancja połączona to (2 × 1² + 6 × 3²)/8 = 7. Odchylenie to **√7 ≈ 2,65 jednostki**, a nie średnia arytmetyczna odchyleń równa 2.

## Ćwiczenie samodzielne
Dla fikcyjnej próbki kontrolnej seria A ma 5 powtórzeń i s = 2 jednostki, a seria B ma 2 powtórzenia i s = 4 jednostki. Przy roboczym założeniu wspólnej wariancji oblicz połączone odchylenie. Jeżeli średnia serii A wynosi 20, a B 26 jednostek, czy otrzymane odchylenie obejmuje różnicę średnich?

## Odpowiedź i uzasadnienie
Wagi to 4 i 1. Wariancja połączona wynosi (4 × 2² + 1 × 4²)/5 = 6,4, a odchylenie **√6,4 ≈ 2,53 jednostki**. Różnica 6 jednostek między średnimi nie wchodzi do tego rachunku. Trzeba ocenić ją osobno, uwzględniając warunki i ograniczoną liczbę powtórzeń. Z tych liczb nie wynika przyczyna przesunięcia.

Źródło: [NIST/SEMATECH, Analysis of repeatability](https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm). Dane są syntetyczne. Lekcja nie zastępuje kryteriów kontroli jakości danej metody.
