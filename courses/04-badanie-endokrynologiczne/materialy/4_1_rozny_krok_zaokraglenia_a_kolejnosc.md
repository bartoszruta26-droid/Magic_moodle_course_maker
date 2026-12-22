# 4.1. Różna dokładność raportu może odwrócić kolejność liczb

**Cel:** sprawdzisz, czy z dwóch zaokrąglonych raportów da się jednoznacznie ustalić kolejność pierwotnych odczytów.

## Teoria

Jednakowe zaokrąglenie może zrównać dwie liczby, ale nie odwróci ich kolejności. Gdy raporty używają różnych kroków, np. 1 jednostki i 0,1 jednostki, ta ochrona znika. Porównuj wtedy zakresy wartości zgodnych z każdym zapisem. Jeśli zakresy się nakładają, sama kolejność liczb na ekranie nie wystarcza. Te zakresy wynikają tylko z przyjętej reguły zapisu: **nie są niepewnością pomiaru**. W przykładach używamy zaokrąglenia do najbliższego kroku i unikamy dokładnych połówek.

## Rozwiązany przykład

W fikcyjnym raporcie A pierwotna wartość **4,49** po zaokrągleniu do jedności daje **4**, a w B **4,41** po zaokrągleniu do części dziesiątej daje **4,4**. Ekran pokazuje A < B, choć wejściowo A > B. Gdyby dostępne były tylko raporty, wartość 4 w A odpowiadałaby liczbom między 3,5 a 4,5, a 4,4 w B liczbom między 4,35 a 4,45 (bez rozstrzygania końców). Zakresy się nakładają. Równie możliwy jest przypadek A = 4,10 i B = 4,41, w którym kolejność jest odwrotna niż w pierwszej parze.

## Ćwiczenie samodzielne

Raport C pokazuje **7**, zaokrąglony do jedności. Raport D pokazuje **7,45**, zaokrąglony do setnych. Oba są w tych samych fikcyjnych jednostkach.

1. Podaj dwie pary wartości wejściowych zgodne z tymi samymi raportami: jedną z C > D i drugą z C < D.
2. Jeśli zamiast 7,45 raport D pokazywałby 7,70, czy nadal można uzyskać obie kolejności?
3. Czy zakres zaokrąglenia pozwala ocenić niepewność przyrządu?

## Odpowiedź i uzasadnienie

1. C = **7,49**, D = **7,45** daje C > D. C = **7,10**, D = **7,45** daje C < D. Obie pary odtwarzają wartości z raportów.
2. Nie. Odczyty zgodne z C = 7 leżą między 6,5 a 7,5; zgodne z D = 7,70 między 7,695 a 7,705. Zakresy są rozłączne, więc C < D przy podanych założeniach o zapisie.
3. Nie. Zasada zaokrąglania dotyczy zapisu liczby. Nie mówi, jak blisko odczyt jest wartości mierzonej. Do tego potrzebna jest osobna informacja o metodzie i niepewności.

**Źródło:** [NIST SP 811, dodatek B.7: zasady zaokrąglania](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors). Przykłady nie zawierają wyników pacjentów ani progów klinicznych.
