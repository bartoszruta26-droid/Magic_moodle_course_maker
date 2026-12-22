# Moduł 34: Wspólny wzorzec nie gwarantuje zgodnych wyników

**Cel:** rozróżnisz wspólne odniesienie metrologiczne od zgodności dwóch pomiarów tej samej wielkości z uwzględnieniem niepewności.

## Teoria

Według VIM wyniki pomiarów wielkości tego samego rodzaju są porównywalne metrologicznie, jeżeli są odniesione do tego samego odniesienia udokumentowanym łańcuchem spójności pomiarowej. To nie znaczy, że ich wartości muszą się zgadzać. Dla dwóch wyników dotyczących tej samej mierzonej wielkości można dodatkowo sprawdzić, czy wartość bezwzględna różnicy jest mniejsza niż przyjęta wielokrotność standardowej niepewności różnicy. Jeżeli niepewności są nieskorelowane, niepewność różnicy liczymy jako pierwiastek z sumy ich kwadratów. Jeżeli zależą np. od tego samego składnika kalibracji, trzeba uwzględnić korelację zamiast automatycznie stosować ten skrót.

## Rozwiązany przykład

Dwie fikcyjne wagi mierzą tę samą masę w tej samej konfiguracji. Obie mają udokumentowane odniesienie do tego samego wzorca. Wyniki to 10,0 g i 10,6 g. W modelu szkoleniowym niezależne składowe dają niepewności standardowe 0,3 g oraz 0,4 g. Niepewność różnicy to √(0,3² + 0,4²) = 0,5 g. Przy ustalonym przed porównaniem współczynniku 2 próg to 1,0 g. Różnica 0,6 g jest mniejsza, czyli wyniki są zgodne metrologicznie według tego kryterium.

## Samodzielna praktyka

W drugiej fikcyjnej karcie pomiary również odnoszą się do tego samego wzorca i dotyczą tej samej masy. Wyniki to 20,0 g i 21,3 g, a niepewności pozostają 0,3 g i 0,4 g. Rozważ model z nieskorelowanymi niepewnościami i ten sam współczynnik 2. Czy wyniki są porównywalne? Czy spełniają przyjęte kryterium zgodności? Jak zapiszesz wniosek, jeśli dokumentacja nie pozwala ocenić korelacji?

## Odpowiedź i uzasadnienie

Porównywalność jest udokumentowana wspólnym odniesieniem, ale różnica 1,3 g przekracza próg 1,0 g. Wyniki nie spełniają tego kryterium w modelu nieskorelowanym. Nie oznacza to automatycznie, że konkretny przyrząd jest zepsuty. Gdy nie znamy korelacji, podajemy wynik warunkowy i sprawdzamy wspólne składniki niepewności, zanim potwierdzimy zgodność lub jej brak.

Źródła: JCGM VIM [2.46, porównywalność](https://jcgm.bipm.org/vim/en/2.46.html) oraz [2.47, zgodność](https://jcgm.bipm.org/vim/en/2.47.html). Wagi, liczby i kryterium w zadaniu są wyłącznie ilustracyjne.
