# 3.7. Źródło i filtr — klucz

Obliczenia dotyczą wyłącznie fikcyjnych liczb żetonów, nie sygnałów, badania czy głosu człowieka. Odpowiedzi zawarte w kluczu mają pomóc sprawdzić, czy uczeń odróżnia własności modelu od wniosku o przyczynie. Można wykorzystać inne liczby, jeśli wszystkie pola i założenia są jawne i prawidłowe. Gdy problem nie pozwala obliczyć jednej odpowiedzi, wskazanie niejednoznaczności jest częścią rozwiązania, nie niepowodzeniem. Własne opisy mogą być tekstowe; nie potrzeba wykonywać wykresów, dźwięków ani prób w realnych warunkach.

## A — maksimum a położenie

A z G1: Y1=(2,5,3,1), maksimum to 5 w b. A z G2: Y2=(8,5,3,2), maksimum to 8 w a. Pozycja b pozostaje b, jej liczba również pozostaje 5; a zmieniło się z 2 do 8. Największy słupek znalazł się w innym miejscu dlatego, że zmieniły się wielkości, a nie dlatego, że przestawiono istniejące pozycje. Neutralny opis: „Na obu kartach zachowano kolejność a,b,c,d; przy G2 największą wartość ma a, przy G1 miało b”. 

Przykładowe G3=(1,1,1,6) daje Y3=(2,5,3,6). Zmieniono tylko d wobec pierwszego wyniku, d staje się największe. Inna dopuszczalna interpretacja zadania, jeśli uczniowi chodzi o zachowanie Y2 w a,b,c, to G3=(4,1,1,9), która daje (8,5,3,9). Ważne, żeby zaznaczyć, którą wcześniejszą kartę przyjmujemy za punkt wyjścia, i udowodnić, że pozostałe współczynniki zachowano. W obu przypadkach nie zmienia się żadna z etykiet. Nie wyprowadzamy z tego tezy o fizycznym przesuwaniu częstotliwości; przyjęliśmy model zachowujący indeksy. 

## B — odmienne historie

B1 daje (3×2,4×1,2×3,1×4)=(6,4,6,4). B2 daje (6×1,2×2,3×2,2×2)=(6,4,6,4). Po odczytaniu samego Y nie można ustalić, która z tych dwóch kart źródła była użyta; obie dają dokładnie ten sam rezultat. Trzecia historia S=(6,4,6,4), G=(1,1,1,1) również daje to samo Y. Jest matematycznie zgodna, ale nie dowodzi istnienia takiej historii w archiwum. Potrzeba niezależnego zapisu wejścia, współczynników albo dodatkowego warunku, który rozróżni kandydatów. Nie wystarczy wyliczyć jedną możliwą parę i ogłosić ją jedyną. 

Gdyby czytelnik otrzymał informację, że wykorzystano G=(2,1,3,4), wówczas w granicach naszego modelu, gdzie współczynniki są niezerowe, dałoby się odtworzyć S=(3,4,2,1). To nadal wniosek warunkowy: zależny od prawidłowego zapisu G oraz założonej reguły Y=S×G po pozycjach. Nie jest to metoda odtwarzania realnego źródła akustycznego.

## C — zero i brak

C1 daje (4,0,4,6), C2 także (4,0,4,6). C3 daje ten sam wynik, nawet jeśli nie wiadomo, ile skończonych żetonów było w b, bo w modelu każdą taką liczbę mnożymy przez zero. Wynik w b jest ustalony, wejście b pozostaje nieznane. Nie ma możliwości odwrócenia tej operacji przez dzielenie przez zero. Równanie 0 = 0×S_b ma wiele zgodnych wartości S_b, w tym 1 oraz 9. Nie należy zapisywać jako rezultatu odtwarzania S_b=0. Jeżeli G_b byłoby nieznane, sam wynik zero również nie rozstrzygałby, czy źródło było zerowe i filtr niezerowy, czy odwrotnie.

W C4 przy współczynniku w b równym 1 otrzymujemy Y=(4,?,4,6); nieznana wartość wejścia przechodzi do tego pola wyniku. Wartość G_b równa 1 oznacza zachowanie wartości, nie przesądza, jaka ona była. W tabeli należy zachować znak zapytania albo zapis „brak danych”, a nie zmieniać go na 0. C3 i C4 są przykładami dwóch różnych przypadków: w C3 model ustala wynik mimo braku danych wejściowych; w C4 brak danych uniemożliwia podanie dokładnego wyniku. 

## D — zmiana przy ustalonym G

D1: Y=(8,2,3,3), suma 16. D2: Y=(4,4,9,1), suma 18. Największy słupek w D1 znajduje się w a, w D2 w c. Różnice D2−D1 wynoszą (−4,+2,+6,−2). Nie wszystkie pola zmieniły się w tę samą stronę, mimo że karta G była stała. Jeżeli S z D1 połączymy z G=(1,2,1,3), otrzymamy (4,4,1,9) i sumę 18. Trzecia karta oraz D2 mają tę samą sumę, ale inne wartości w c i d. Porównanie pojedynczej sumy nie identyfikuje profilu, a nawet identyczny profil nie identyfikuje jednoznacznie źródła i filtra, jak wykazano w B.

Opis: „W D1 i D2 zmieniło się S przy tym samym udokumentowanym G; w trzecim wariancie zachowano S z D1 i zmieniono G”. Wiemy to, ponieważ obie karty wejściowe są dostępne, a nie dlatego, że obliczyliśmy sumę. Gdy dostępna jest tylko karta Y, pozostaje możliwość różnych historii. Nie przypisujemy indywidualnej przyczyny. 

## E — suma i względne udziały

E z G1: Y1=(4,2,6,4), suma 16, udziały (4/16,2/16,6/16,4/16) czyli (1/4,1/8,3/8,1/4). Z G2: Y2=(1,4,3,8), suma 16, udziały (1/16,1/4,3/16,1/2). Maksimum przeniosło się z c na d w sensie miejsca największej wartości, ale etykiety pozostały na swoich pozycjach. W tym konkretnym porównaniu sumy są jednakowe, dlatego nie ma większej sumy jednej z dwóch kart. Możemy jednak zbudować kontrprzykład, używając Y3=2×Y1=(8,4,12,8), sumy 32 i udziałów niezmienionych względem Y1. Porównując Y3 z Y2, suma Y3 jest większa, a udział d wynosi 1/4, mniej niż 1/2 w Y2. Zatem większa suma nie gwarantuje większego udziału każdego składnika.

Udział w sumie jest znormalizowanym opisem konkretnej karty, nie miarą mocy akustycznej, głośności ani odczuwania dźwięku. Gdyby suma wynosiła zero, udział pojedynczej wartości w sumie nie byłby zdefiniowany. Nie tworzymy wówczas procentów z umownego dzielenia przez zero. Żaden wynik nie jest wartością zdrowotną.

## F — własny projekt

Przykład pierwszej pary: S=(2,1,3,2), G1=(1,1,1,1), G2=(3,1,1,1). Wyniki (2,1,3,2) i (6,1,3,2) zmieniają maksimum z c na a przy niezmienionych pozycjach. Druga para: S1=(2,4,1,3), G1=(2,1,6,2); S2=(4,2,3,1), G2=(1,2,2,6). Obie dają Y=(4,4,6,6), więc są dwa maksima, c i d. Przykład wyzerowania G=(1,0,1,1), S1=(1,2,3,4), S2=(1,9,3,4), wynik zawsze (1,0,3,4). Przykład braku: S=(1,?,3,4), G=(1,2,1,1); Y=(1,?,3,4).

Poprawna alternatywa wymienia karty i ich pola w tej samej kolejności, a nie tylko największy słupek. Granice: „Przyjęliśmy uproszczone, niezależne mnożenie czterech abstrakcyjnych pozycji. Rzeczywiste złożone sygnały mają inne własności i z tej tablicy nie da się ustalić ich źródła ani stanu zdrowia”. 

## Rubryka samosprawdzenia

Na każdej stacji: 0 — brak rozróżnienia S, G i Y lub brak odpowiedzi, 1 — częściowo trafne obliczenie, ale nieuzasadnione utożsamienie efektu z przyczyną, 2 — poprawne obliczenia oraz opis, co wiadomo i czego nie można ustalić. A: położenie i wysokość; B: odmienne historie; C: zero i brak; D: stałe lub zmienne wejście; E: udział i suma; F: kontrprzykład oraz granice modelu. Maksymalna suma 12 służy wyłącznie samodzielnemu ustaleniu, do którego pojęcia wrócić. Nie stanowi progu zaliczenia, oceny funkcji czy zdrowia. Możesz wykonać kolejny papierowy kontrprzykład i porównać go z własnymi kryteriami; nie potrzeba żadnej czynności klinicznej ani dźwięku.
