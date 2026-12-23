# 1.3. Łączne odchylenie i przeciętne odchylenie w czasie

**Cel:** Rozróżnisz pole odchylenia bez znaku i średnie bezwzględne odchylenie, gdy fikcyjne przebiegi cAMP obserwowano przez różny czas.

## Teoria

Pole bez znaku sumuje wielkość odchylenia od poziomu odniesienia przez całe okno. Dla modelu schodkowego pomnóż wartość bezwzględną odchylenia przez czas każdego odcinka i dodaj wyniki. Pole ma jednostkę „jednostka sygnału × minuta”. Podziel je przez długość okna, aby obliczyć średnie bezwzględne odchylenie w jednostkach sygnału. Ta średnia nie mówi o kierunku zmian i nie zapewnia porównywalności faz: dodatkowa minuta rzeczywiście spędzona na poziomie odniesienia zmienia mianownik, a minuta bez odczytu nie jest taką samą informacją.

## Przykład rozwiązany

Fikcyjny przebieg A ma odchylenie +3 przez jedną minutę i −1 przez kolejną: pole to 4, a średnie bezwzględne odchylenie 4/2 = 2. B ma +1 przez cztery minuty: jego pole też wynosi 4, ale średnie odchylenie 4/4 = 1. To samo łączne pole nie oznacza tej samej przeciętnej wielkości odchylenia. Bez dodatkowych danych nie porównujemy całych trajektorii w tym samym oknie.

## Ćwiczenie samodzielne

Sygnał C ma +4 przez dwie minuty i −2 przez następną. Sygnał D ma +3 przez dwie minuty i −1 przez dwie kolejne. Oblicz oba pola i obie średnie. Następnie rozważ osobno dwa raporty o czwartej minucie C: (1) odchylenie wynosiło zero przez całą minutę; (2) w tej minucie nie zebrano danych. W którym przypadku wolno obliczyć średnią C za cztery minuty bez dopisywania założeń?

## Odpowiedź i uzasadnienie

C ma pole **10** i średnią **10/3**, a D pole **8** i średnią **2**. W raporcie (1) C ma nadal pole 10 i średnią **10/4 = 2,5** za cztery minuty. W raporcie (2) nie znamy wkładu czwartej minuty. Można podać średnią **10/3 za trzy obserwowane minuty**, a nie 2,5 za cztery. Żadna z tych średnich nie określa kierunku zmian.

Źródło wzoru: [OpenStax, Calculus Volume 2: średnia wartość funkcji i pole bez znaku](https://openstax.org/books/calculus-volume-2/pages/1-key-terms). To papierowy model sygnału, nie pomiar fizjologiczny ani próg kliniczny.
