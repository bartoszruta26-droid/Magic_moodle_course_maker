# 1.6. Te same próbki mogą pochodzić z różnych przebiegów

## Cel
Po lekcji potrafisz wskazać, kiedy częstotliwość regularnego próbkowania pozwala pomylić dwie oscylacje, i wyjaśnić, czemu częstsze odświeżanie ekranu nie naprawia zapisu.

## Teoria
Próbkowanie zapisuje wartość sygnału tylko w wybranych chwilach. Jeżeli dwie różne oscylacje mają te same wartości we wszystkich chwilach próbkowania, z samych próbek nie można ustalić, która wystąpiła. To aliasing. Dla idealnie ograniczonego pasma warunkiem uniknięcia tej niejednoznaczności jest częstotliwość próbkowania **większa niż** dwukrotna najwyższa częstotliwość sygnału. Częstotliwość odświeżania ekranu nie jest tym samym co częstotliwość pozyskiwania nowych próbek.

## Przykład rozwiązany
Fikcyjny symulator przepływu generuje dodatnie i ujemne odchylenia od wartości odniesienia. Dwie oscylacje cosinusoidalne o jednakowej amplitudzie i fazie początkowej mają częstotliwości 1 Hz i 3 Hz. Zapis przy 4 próbkach na sekundę daje dla obu pierwsze pięć znormalizowanych wartości **1, 0, −1, 0, 1**. W połowie między pierwszymi dwiema próbkami (0,125 s) ich wartości mają jednak przeciwne znaki. Wyświetlenie więcej punktów z tej samej zapisanej serii nie odzyska informacji o tej różnicy.

## Ćwiczenie samodzielne
Drugi symulator próbuje 6 razy na sekundę. Porównujesz czyste cosinusoidy 2 Hz i 4 Hz o takiej samej amplitudzie i fazie początkowej. Oblicz pierwsze cztery próbki, zaczynając od chwili 0 s. Czy można z nich wybrać właściwą oscylację? Czy próbkowanie 10 razy na sekundę przekracza dwukrotność najwyższej częstotliwości w tym fikcyjnym przykładzie?

## Odpowiedź i uzasadnienie
Dla obu przebiegów próbki wynoszą **1, −0,5, −0,5, 1**. Nie wystarczą do rozróżnienia oscylacji. Przy 10 próbkach/s mamy 10 > 2 × 4, więc spełniamy podany warunek dla tych idealnych sygnałów. Nie jest to zalecana częstotliwość dla sprzętu medycznego: w prawdziwym urządzeniu trzeba znać pasmo sygnału, tor pomiarowy i sposób zapisu.

Źródło: [MIT 6.300, Sampling and Aliasing](https://sigproc.mit.edu/_static/spring26/recitations/Sampling_and_Aliasing-handout.pdf). Przykłady są syntetyczne, bez odczytów pacjentów.
