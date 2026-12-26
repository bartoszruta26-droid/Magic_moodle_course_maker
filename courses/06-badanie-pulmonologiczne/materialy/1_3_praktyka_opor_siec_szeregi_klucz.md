# 1.3 — Klucz i rubryka: opór zastępczy w modelu papierowym

Wróć do [arkusza](1_3_praktyka_opor_siec_szeregi.md) po samodzielnym wykonaniu stacji. Wszystkie wartości są umowne i bezwymiarowe; nie dotyczą układu oddechowego, osób ani urządzeń. Wyniki służą doskonaleniu rachunku i rozumowania, bez oceniania.

## Stacja 1. Połączenia

| Karta | Rachunek | R zastępczy |
|---|---|---:|
| D | 3 + 6 | 9 |
| E | 1/3 + 1/6 = 3/6 = 1/2, odwrócenie | 2 |
| F | 4 + 4 + 4 | 12 |
| G | 1/4 + 1/4 + 1/4 = 3/4, odwrócenie | 4/3 |

D i E mają te same dwie wartości indywidualne, ale różnią się jawnie opisanymi połączeniami. F i G także zawierają te same trzy elementy o wartości 4. F ma wynik 12, G 4/3. W G liczba 12 byłaby sumą R w szeregu, podczas gdy mamy trzy gałęzie równoległe o wspólnych końcach. Poprawny wynik 4/3 jest mniejszy od każdej wartości 4. Jeżeli obliczono samą sumę 3/4 i nazwano ją oporem, pominięto odwrócenie — to druga możliwa pomyłka. Rachunek powinien pokazać dwa kroki, aby je odróżnić. Poprawne podsumowanie: „D i E mają identyczne wartości pojedyncze, ale odmienną topologię. D daje R=9 jako szereg, E R=2 jako równoległość; sama lista wartości nie określa wyniku”. Nie dopisujemy znaczenia zdrowotnego.

## Stacja 2. Kontrola odwrotności

H: rgr = 1/2 + 1/3 = 3/6 + 2/6 = 5/6. Rr = 6/5 = 1,2. J: rgr = 1/2 + 1/6 = 4/6 = 2/3. Rr = 3/2 = 1,5. W J wynik 2/3 jest sumą odwrotności, nie oporem zastępczym. K: rgr = 1/2 + 1/6 + 1/3 = 3/6 + 1/6 + 2/6 = 1. Rr = 1. Przy dodaniu do J trzeciej gałęzi R=3, a do H trzeciej gałęzi R=6, uzyskano tę samą kartę K. Oba porównania dają niższy R zastępczy, ponieważ dodawanie dodatniego składnika zwiększyło sumę odwrotności. Wniosek dotyczy tylko zdefiniowanego modelu. Żadna z tych liczb nie ma jednostki klinicznej.

Dwa pytania kontroli: „Czy wykonałem odwrócenie sumy odwrotności?” oraz „Czy R równoległy przy co najmniej dwóch dodatnich elementach jest mniejszy od każdego z nich?”. Odpowiedź twierdząca na drugie pytanie nie dowodzi kompletnej poprawności arytmetycznej, ale odpowiedź przecząca sygnalizuje problem z zastosowaniem przyjętej reguły. Na przykład błędne 2/3 w J także jest mniejsze od 2, dlatego potrzebujemy pierwszego pytania. Nie polegamy na pojedynczym teście poprawności.

## Stacja 3. Sieć mieszana

L: pierwsza jawna grupa do uproszczenia to gałęzie 4 i 12 między a i Q. Ich odwrotności dają 1/4 + 1/12 = 3/12 + 1/12 = 4/12 = 1/3. R grupy to 3. Następnie żeton 3 między P i a oraz zastępczy 3 między a i Q tworzą szereg, R = 6. W M grupa 4 i 12 leży pomiędzy P i a, a pojedynczy żeton 3 między a i Q. R grupy ponownie wynosi 3 i pełny R = 6. Wynik między P i Q jest taki sam pomimo odmiennego położenia części składowych.

N: w pierwszej gałęzi 3 + 3 = 6, więc od P do Q istnieją dwie gałęzie zastępcze o wartości 6. Dla całego N mamy 1/6 + 1/6 = 1/3 i R = 3. Nie wolno potraktować 3, 3 i 6 jako trzech odrębnych gałęzi, ponieważ oba żetony 3 dzielą punkt pośredni w jednej gałęzi; każdy z nich nie ma tej samej pary końców P–Q. Prawidłowy dwustopniowy zapis: „P–[3–3]–Q → P–[6]–Q; równolegle druga P–[6]–Q. Wynik 1/(1/6+1/6)=3”. Każdy zastępowany fragment ma wskazane końce. L i M mają R = 6, N R = 3. Nie oznacza to żadnej różnicy klinicznej, gdyż obrazy nie przedstawiają rzeczywistych układów.

## Stacja 4. Stan gałęzi i nieustalenie

| Karta | Wynik lub zapis | Status |
|---|---|---|
| O | 1/(1/4+1/4)=2 | Dwie aktywne znane gałęzie |
| P | 4 | Tylko jedna gałąź |
| Q | 1/(1/4+1/x), x>0 | Dokładne R nieustalone |
| R | Nieustalone | Brak stanu połączenia i wartości |

W P nie podstawiamy R=0 — gałąź została jawnie wyłączona, więc w tym modelu nie wchodzi do sumy. W Q jest obecna z nieznanym dodatnim x, więc nie możemy ustalić dokładnej wartości, chociaż relacja ma zdefiniowaną postać. W R brak zarówno stanu obecności, jak i wartości. Nie wolno przyjąć równania Q jako faktu bez ustalenia, czy rzeczywiście występuje druga aktywna gałąź. W R można podać dwa warianty warunkowe: jeśli druga gałąź została wyłączona, R=4; jeśli jest obecna z dodatnią wartością x, obowiązuje równanie Q. Żaden wariant nie jest ustaloną odpowiedzią o stanie modelu R.

Przykładowe etykiety: „O: dwie znane gałęzie, R=2”; „P: jedna aktywna gałąź, R=4”; „Q: dwie aktywne gałęzie, jedna wartość nieznana”; „R: stan i wartość drugiej gałęzi nieustalone”. Jeśli uczestnik napisał, że gałąź R „na pewno jest niedrożna”, wykracza poza opis i wprowadza termin kliniczny, którego nie używamy. Wróć do stanu dokumentacji. Brak danych nie jest zdarzeniem fizjologicznym.

## Stacja 5. Granice równoważności

S: R = 4. T: R = 1 + 3 = 4. U: odwrotności 1/8 + 1/8 = 1/4 i R = 4. S opisuje jeden żeton, T dwa szeregowo, U dwie gałęzie równoległe. V podaje wartość 4 bez danych o budowie, więc nie można przypisać mu jednej z tych reprezentacji na podstawie samej liczby. Możliwe jest wiele abstrakcyjnych modeli o zgodnej wartości zastępczej między danymi końcami. W U1 druga gałąź 8 została jawnie wyłączona, więc pozostawiamy jedną gałąź 8, R zastępczy 8. W V nie wiemy nawet, czy taka gałąź istniała. Nie określamy wyniku analogicznej zmiany. Poprawny raport: „S, T i U mają R zastępcze 4 według ustalonych reguł, przy odmiennych jawnych konfiguracjach. V podaje jedynie wynik 4, bez danych o wewnętrznych elementach. Zmiana U1 daje 8, lecz nie wynika z niej odpowiedź dla V. Karty są fikcyjne i nie pozwalają wywodzić informacji o konkretnym układzie oddechowym lub sprzęcie”.

## 📋 Rubryka samodoskonalenia

W każdej z pięciu stacji przypisz sobie 0–2 punkty za każdy obszar. Punkty służą do wybrania tematu do powtórki, nie są oceną ani kwalifikacją.

| Obszar | 0 | 1 | 2 |
|---|---|---|---|
| Połączenia | Nie rozpoznano | Rozpoznana część | Jawne końce i grupa |
| Rachunek | Błąd lub brak | Częściowy | Poprawny wzór, wyniki |
| Nieustalenie | Brak zamieniony na zero | Niepełny opis | Rozróżniona obecność i wartość |
| Komunikacja | Wniosek poza modelem | Częściowe granice | Neutralny, określony zakres |

Jeżeli największa trudność dotyczy sumy odwrotności, wróć do stacji 2. Jeżeli błędnie włączasz elementy różnych gałęzi, przerysuj końce i stację 3. Jeżeli mylisz brak danych oraz wyłączenie, ponownie wykonaj stację 4. Zapisz pierwotne i poprawione rozumowanie, wskazując przesłankę, której wcześniej brakowało. Nie wykorzystuj rubryki do oceny sprawności innych ludzi.

Źródła reguł [OpenStax University Physics Volume 2, 10.2](https://openstax.org/books/university-physics-volume-2/pages/10-2-resistors-in-series-and-parallel), [ZPE/Politechnika Warszawska](https://zpe.gov.pl/a/przeczytaj/D199FwsL2). Wszystkie dane, schematy i rozwiązania są autorskie.
