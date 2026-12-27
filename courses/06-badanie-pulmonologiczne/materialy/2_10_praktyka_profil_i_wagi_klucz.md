# 2.10. Profil i wagi — klucz samodzielny

Wszystkie liczby odnoszą się wyłącznie do ofert fikcyjnej biblioteki i nie służą ocenie zdrowia, jakości życia, funkcjonowania realnych osób ani planowaniu decyzji klinicznych. Suma ważona to tutaj ćwiczenie rachunkowe z jawnie określonymi zasadami, nie narzędzie do przypisywania osobie punktów. Własne przykłady o poprawnych relacjach są równie dobre jak podane w kluczu. Jeżeli występuje niejednoznaczność reguły lub brak danych, odpowiedź „nie można ustalić” z właściwym uzasadnieniem może być pełnym rozwiązaniem.

## A — zachowanie profilu

A1, A2 i A3 mają tę samą zwykłą sumę: 7+3=10, 3+7=10, 6+4=10. Przy P wartości wynoszą 24, 16, 22. Przy Q otrzymujemy odpowiednio 16, 24, 18. W P najwyższa jest A1, w Q A2. A3 ma przewagę nad A2 tylko w P: 22>16, natomiast w Q 18<24. A1 i A2 są przykładową parą o tej samej sumie, lecz składniki zostały zamienione miejscami. Gdy ktoś patrzy wyłącznie na liczbę 10, nie może określić, czy A ma wartość 7, 3, 6 lub jeszcze inną. Również nie może wywnioskować, która oferta otrzyma wyższą sumę według P. 

Przykładowy opis: „Wszystkie trzy karty mają tę samą zwykłą sumę dziesięć. Przy większej wadze A (P) wyżej uporządkowano A1, a przy większej wadze B (Q) A2”. Jest to stwierdzenie o warunkowym modelu, nie o rzeczywistej wartości, postawie, czy potrzebach osoby. Zmiana kolejności jest matematycznie zgodna z definicją; nie jest oznaką niewiarygodności danych. Można zachować pełny profil i pokazać oba uporządkowania bez konieczności przyjmowania jednego domyślnego.

## B — zmiana wag

B1=(6,3), B2=(4,6). P: B1=18+3=21, B2=12+6=18; różnica +3. Q: B1=6+9=15, B2=4+18=22; różnica −7. R: B1=12+6=18, B2=8+12=20; różnica −2. Porządek rzeczywiście odwraca się między P i Q, lecz w R nadal wyżej B2. Równanie remisu ma postać 6wA+3wB=4wA+6wB, zatem 2wA=3wB. Jedna para dodatnich wag to wA=3, wB=2. Wtedy B1=18+6=24, B2=12+12=24. Można również przeskalować obie wagi do sumy 4, ale nie jest to konieczne w pytaniu.

Jeśli dodatni wspólny mnożnik k przemnaża obydwie wagi, każdą sumę przemnażamy przez k, dlatego porządek i remisy zachowują się. Przykład: wagi (3,1) oraz (6,2) dają odpowiednio 21/18 oraz 42/36. Liczbowo wynik urósł dwukrotnie, lecz nie zmieniły się profile ani względne priorytety. Nie należy porównywać samych wartości absolutnych obliczonych przy różnych skalach wag bez podania ich wersji. W odniesieniu do danych rzeczywistych takie rachunki wymagają odpowiedniej metody; tu uczymy się tylko struktury modelu.

## C — dominacja

Wszystkie C1, C2 oraz C3? Sprawdź każdy składnik: C1=(5,4) dominuje C4=(3,3), C2=(5,7) też, lecz C3=(8,2) nie, ponieważ jej B jest mniejsze od B w C4. C2 dominuje C1, gdyż ma takie samo A i większe B. C2 vs C3: C3 ma więcej A (8>5), C2 więcej B (7>2); żadna nie dominuje drugiej po obu osiach. Przy (4,0) C1 oraz C2 otrzymują 20 i 20, ponieważ B nie wnosi wkładu do sumy. Przy (0,4) C1=16, C2=28. Zmiana wag nie zmieniła żadnego profilu, tylko sposób obliczenia. 

Przykład kontrmodelu remisu: A=(2,6), B=(6,2), przy wagach (1,1) oba mają 8, chociaż składowe się różnią. Jeżeli wszystkie wagi są nieujemne, opcja dominująca nie otrzyma mniejszej sumy niż zdominowana. Jednak przy zerowej wadze osi, w której jest przewaga, może wystąpić remis. Gdyby niektóre wagi miały znak ujemny, prosta reguła dominacji nie działałaby w ten sam sposób; nie wprowadzamy tego przypadku do zadań, bo założyliśmy wyłącznie wagi nieujemne. Zapis granic modelu stanowi część odpowiedzi.

## D — zmiana wersji

Wersja I: 3×7+1×2=23. II: 1×7+3×2=13, zmiana −10 przy tym samym profilu. III: 1×6+3×3=15, zmiana +2 przy stałych wagach. Jeśli porównamy profil I z III przy stałych wagach (1,3), otrzymujemy 13 i 15, zatem +2. Nie przypisujemy całkowitej zmiany (23→15, czyli −8) samemu profilowi. Suma dwóch modelowych różnic przejściowych w tym konkretnym porządku jest −10+2=−8, lecz alternatywna droga rozdzielenia zmian może mieć inne wartości częściowe. Dlatego jawnie należy opisać, w jakiej kolejności porównano profile i wagi. 

Dwa profile o tej samej sumie przy (1,3): (6,3) daje 15; (9,2) również 15. Samo wystąpienie liczby 15 nie pozwala ustalić, który wpis był przyczyną. Poprawna tabela zawiera osobny wiersz dla każdej wersji oraz kolumny A, B, wA, wB, S. Wiersza starego nie należy zastępować nowym, jeśli celem jest wyjaśnienie historii modelu. Jeśli nie ma wagi, opisujemy profil bez sumy, a nie odgadujemy brakującej reguły. Jeżeli nie ma profilu, suma jest nieodtwarzalna z samego wyniku.

## E — brak danych

E1=3×5+4=19. E2 ma możliwe wartości 15+B, gdzie B należy do umownego zbioru liczb całkowitych od 0 do 8. Zatem możliwe sumy obejmują 15,16,17,18,19,20,21,22,23. E2 może mieć mniej, tyle samo lub więcej niż E1. Przy B=0 wartość hipotetyczna wynosi 15, przy B=8 — 23. Oba wyniki wymagają jawnego dopisania założenia, nie są odnotowanymi danymi. Gdy E2 nie ma ustalonego B, prawidłowy pojedynczy wynik pozostaje nieznany. E3 również nie pozwala na uzyskanie pojedynczej sumy, ponieważ A brak, a dla tej karty nie podano nawet zakresu. Nie przenosimy automatycznie zakresu E2 na inną zmienną E3. 

Proponowany zapis: E1 (5,4), P, S=19; E2 (5, brak), P, S=nieustalone, wariant modelowy 15–23 przy wskazanym zakresie B; E3 (brak,4), P, S=nieustalone, brak zakresu A. To przejrzysty opis bez wymuszenia liczby. Nie ma podstaw do dopisywania zer w pustych polach; zero byłoby konkretną wartością zaobserwowaną albo wyraźnie przyjętym hipotetycznym założeniem.

## F — projekt rozwiązany

Przykład: T1=(5,2), T2=(5,4), T3=(8,1), T4=(1,8). T2 dominuje T1. T3 i T4 mają tę samą sumę dziewięć, każdy ma przewagę w innej składowej. Przy P=(3,1): T1=17, T2=19, T3=25, T4=11. Przy Q=(1,3): T1=11, T2=17, T3=11, T4=25. T3 i T4 odwracają miejsce, a w Q T1 i T3 remisują mimo różnych profili. Neutralne objaśnienie: „Tutaj są liczby opisujące dwa składniki; możesz je porównać osobno. Jeśli wybierzesz umowne wagi, policzymy modelowy rezultat, lecz możesz również nie tworzyć sumy”. W rzeczywistej sytuacji istotne mogą być dodatkowe ograniczenia, własne oczekiwania, sposób definiowania elementów i dostępność; nie są one częścią tego modelu. Nie pytamy o prywatne okoliczności uczestnika.

## Rubryka

Każda stacja: 0 — brak odpowiedzi lub zasadnicze pomieszanie danych i wag; 1 — częściowo trafne obliczenie lub relacja, ale bezzasadna generalizacja albo brak uzasadnienia; 2 — poprawny wynik i jawna interpretacja w granicach modelu. A: potrafię zachować profil; B: potrafię wykazać odwrócenie i remis; C: rozpoznaję dominację i efekt wagi zerowej; D: oddzielam zmianę profilu od zmiany wag; E: rozumiem brak i wariant; F: umiem samodzielnie przygotować dwa scenariusze i neutralny opis. Suma maksymalna 12 służy wyłącznie własnej decyzji, który temat powtórzyć. Nie jest progiem, oceną jakości życia, kompetencji klinicznej ani stopniem. Wybierz niewygodny przykład do ponownego przeanalizowania w wybranym formacie, porównaj z kluczem i sprawdź, czy umiesz stworzyć własny kontrprzykład.
