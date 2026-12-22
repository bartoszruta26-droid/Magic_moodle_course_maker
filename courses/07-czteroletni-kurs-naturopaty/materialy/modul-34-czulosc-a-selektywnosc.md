# Moduł 34. Czułość nie mówi, czy zmiana pochodzi z właściwego źródła

**Cel:** obliczyć czułość na zmianę wielkości mierzonej i osobno sprawdzić, czy inna wielkość wpływa na wskazanie.

## Teoria
Czułość w metrologii mówi, o ile zmieniło się wskazanie w stosunku do zmiany mierzonej wielkości. Tu sprawdzamy ją przy stałych pozostałych warunkach i zmianie większej od rozdzielczości. Selektywność dotyczy innego pytania: czy w danej procedurze i zakresie pomiar zmienia się także wskutek innej wielkości? Ten sam współczynnik czułości nie przesądza o selektywności. Nie chodzi tu o czułość testu przesiewowego.

## Przykład rozwiązany
W fikcyjnej symulacji model dwóch czujników pokazuje sygnał w jednostkach umownych (j.u.). Przy stałej wielkości zakłócającej przejście wielkości badanej z 4 do 7 jednostek zwiększa wskazanie obu czujników z 8 do 14 j.u. Czułość obu w tym przedziale wynosi (14 − 8)/(7 − 4) = 2 j.u. na jednostkę wejścia.

Teraz zatrzymujemy wielkość badaną na 7 i zmieniamy tylko wielkość zakłócającą. Wskazanie X pozostaje 14, a Y rośnie z 14 do 17. To dowód wpływu sprawdzonego zakłócenia na Y w tej symulacji. Brak wykrytej zmiany w X nie oznacza odporności na wszystkie inne zakłócenia.

## Zadanie
W drugim modelu przy stałym zakłóceniu wielkość badana rośnie z 2 do 6, a wskazanie z 6 do 18 j.u. Gdy wielkość badana pozostaje na 6, zmiana samego zakłócenia przesuwa wskazanie z 18 do 22. Oblicz czułość w badanym przedziale. Czy wzrost o 4 w drugiej próbie świadczy o zmianie mierzonej wielkości?

## Odpowiedź i uzasadnienie
Czułość wynosi (18 − 6)/(6 − 2) = 3 j.u. na jednostkę wejścia. W drugiej próbie wejście badane pozostaje stałe, więc wzrost o 4 pokazuje wpływ zakłócenia, a nie rzeczywistą zmianę wielkości badanej. Do oceny innego zakłócenia lub innego zakresu potrzeba osobnej próby.

Dane są fikcyjne; nie jest to procedura kliniczna. [JCGM VIM 4.12: czułość](https://jcgm.bipm.org/vim/en/4.12.html) oraz [4.13: selektywność](https://jcgm.bipm.org/vim/en/4.13.html).
