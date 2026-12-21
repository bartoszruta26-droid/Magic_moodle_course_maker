# 4.12. Granica tolerancji nie jest tym samym co granica akceptacji

**Cel:** zastosujesz umowną regułę odbioru fikcyjnego wzorca i odróżnisz brak podstaw do akceptacji od dowodu, że prawdziwa wartość przekracza tolerancję.

## Teoria

Granica tolerancji mówi, jaka największa rzeczywista wartość jest dopuszczona w specyfikacji. Granica akceptacji mówi, jaki największy wynik pomiaru zaakceptujemy po uwzględnieniu określonej reguły. Jeżeli reguła ćwiczenia wymaga, aby wskazanie plus jego niepewność nie przekraczało górnej tolerancji, granica akceptacji jest niższa od tolerancji o przyjętą niepewność. Taka reguła może ograniczać ryzyko błędnego przyjęcia, ale zwiększa liczbę przypadków bez potwierdzonej zgodności. Nie wszystkie procedury stosują tę samą regułę ani ten sam margines.

## Przykład rozwiązany

Fikcyjna karta kontrolna ma górną tolerancję 50 umownych jednostek. Do odbioru przyjmujemy zasadę „wynik + 3 ≤ 50”. Granicą akceptacji wskazania jest **47**. Wskazanie 46 spełnia regułę, bo 46 + 3 = 49. Wskazanie 49 jej nie spełnia, bo 49 + 3 = 52. Wynik 49 leży poniżej 50, lecz nie wystarcza do akceptacji. Nie wynika z tego, że rzeczywista wartość na pewno jest większa niż 50.

## Ćwiczenie samodzielne

Zmień górną tolerancję na 30. Dla tego samego wskazania 28 porównaj raport A z niepewnością 2 i raport B z niepewnością 4. W obu przypadkach stosujemy regułę „wynik + podana niepewność ≤ 30”. Podaj każdą granicę akceptacji. Co powiesz osobie, która chce zapisać „B jest na pewno niezgodne”?

## Odpowiedź i uzasadnienie

A: granica akceptacji wynosi **28**, bo 30 − 2 = 28, a 28 + 2 = 30 mieści się w regule. B: granica akceptacji wynosi **26**, a 28 + 4 = 32 przekracza tolerancję. Dla B zapisujemy „nie potwierdzono zgodności według tej reguły”, a nie „prawdziwa wartość na pewno jest powyżej granicy”. To zadanie o regule decyzji w fikcyjnej karcie kontroli, nie o ustalaniu norm klinicznych.

Źródło: [JCGM 106:2012, The role of measurement uncertainty in conformity assessment, rozdział 8](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true).
