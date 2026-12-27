# 29.1 🔑 Klucz formujący: sprzężenie zwrotne w kartach gry

Wszystkie liczby odnoszą się do umownych punktów na papierze. Odpowiedzi nie stanowią modelu klinicznego i nie są instrukcją sterowania jakimkolwiek rzeczywistym układem. Punkty samooceny mają wskazać pojęcia do powtórki, a nie ocenić uczestnika lub przypisywać mu kompetencje medyczne. Jeżeli w rozwiązaniu użyto innej konwencji znaku niż S−T, należy konsekwentnie zmienić nazwy i znaki, zamiast mieszać oba sposoby zapisu. Klucz przyjmuje konwencję przedstawioną w zadaniu.

## Stacja 1 — znak różnicy i zmiany

| Stan | e=S−12 | wartość bezwzględna e | zmiana G | następny stan G | nowe e G |
|---:|---:|---:|---:|---:|---:|
| 6 | −6 | 6 | +2 | 8 | −4 |
| 10 | −2 | 2 | +2 | 12 | 0 |
| 14 | +2 | 2 | −2 | 12 | 0 |
| 18 | +6 | 6 | −2 | 16 | +4 |

Pary 6 i 18 oraz 10 i 14 mają równe odległości od 12, lecz przeciwne znaki różnicy. G dla tych wartości wykonuje zmianę przeciwną do znaku różnicy, przez co bezwzględna odległość maleje. Nie wstawiamy odległości do kolumny zmiany, ponieważ reguła G stosuje wyłącznie +2, 0 lub −2. Wartość e=−6 przekazuje kierunek oraz wielkość różnicy, ale sama w sobie nie jest wartością zmiany wynikającą z karty. Nie należy utożsamiać wszystkich wielkości z tą samą liczbą, nawet jeśli w niektórych wierszach wartości się pokrywają.

| Stan | zmiana H | następny stan H | nowe e | nowa bezwzględna różnica |
|---:|---:|---:|---:|---:|
| 6 | −2 | 4 | −8 | 8 |
| 10 | −2 | 8 | −4 | 4 |
| 14 | +2 | 16 | +4 | 4 |
| 18 | +2 | 20 | +8 | 8 |

H wzmacnia oddalenie od 12 w podanych przypadkach. Terminy „ujemne” i „dodatnie” odnoszą się do kierunku zależności w uproszczonym modelu, a nie do tego, czy gra jest korzystna lub nie. Własny przykład: stany początkowe 11 i 13. G daje odpowiednio 13 i 11, więc w tych szczególnych przypadkach odległość od 12 nadal wynosi 1, pomimo przejścia na drugą stronę. H daje 9 i 15, gdzie odległość wynosi 3. Fakt, że pojedyncza reguła zmienia znak przeciwnie do różnicy, nie gwarantuje zmniejszenia jej bezwzględnej wartości w każdej konfiguracji. Przykład 11 i 13 pokazuje granicę uogólnienia z pierwszych czterech kart. Jeśli przyjąłeś własne przykłady o większej odległości od 12, uzyskałeś inne prawidłowe stany i warto dodatkowo sprawdzić właśnie przypadek odległości 1.

## Stacja 2 — zgodne fragmenty historii

| Reguła i start | S0 | S1 | S2 | S3 | S4 |
|---|---:|---:|---:|---:|---:|
| G, 10 | 10 | 12 | 12 | 12 | 12 |
| P, 10 | 10 | 12 | 14 | 16 | 18 |
| G, 14 | 14 | 12 | 12 | 12 | 12 |
| P, 14 | 14 | 16 | 18 | 20 | 22 |

Przy starcie 10 warianty G i P zgadzają się w stanach S0 i S1, różnią w S2. W turze 0 reguła G jest zgodna z regułą P, ponieważ aktualny stan leży poniżej 12. W turze 1 G reaguje na uzyskaną wartość 12 zmianą zero, podczas gdy P dalej dodaje dwa. Przy starcie 14 różnica występuje już w S1: G zmienia stan o −2, P o +2. Obserwacja rezultatu zależy więc od rozważanego początku gry. Gdy stan początkowy znajduje się w zakresie, gdzie obie karty dają identyczną zmianę, odróżnienie kart wymaga dalszej informacji. Nie ma sprzeczności między zgodnością działania w jednej turze i odmiennością reguły.

Sekwencja 8,10,12 jest zgodna zarówno z G, jak i P. Jeśli wiadomo, że istnieją tylko te dwie karty, kolejny stan 12 rozróżnia G od P, a 14 rozróżnia P od G, przy założeniu braku dodatkowych zdarzeń i zgodności zapisu. Jednak dla większej rodziny reguł sam kolejny stan nie musi rozstrzygać. Można skonstruować hipotetyczną kartę, która zachowa się tak jak G przez pierwsze trzy tury, a później zostanie zmieniona według z góry ustalonego zapisu. Nie musimy powoływać się na taki przypadek jako fakt, wystarczy zauważyć logiczną możliwość innego opisu. Wprost zapisana reguła daje bardziej bezpośrednią informację o mechanizmie gry niż przypuszczenie na podstawie krótkiej sekwencji. Samo poznanie instrukcji nie dowodzi jeszcze, że w każdej turze została zastosowana; potwierdzony zapis przebiegu jest odrębnym rodzajem informacji.

## Stacja 3 — korzystanie ze starszej kartki

Dla GD stan S(−1) i S(0) wynoszą 8. Ustalona reguła wymaga, by w turze t wykorzystać wartość S(t−1), a nie bieżącą S(t).

| tura | bieżący stan | odczyt starej kartki | różnica kartki od 12 | zmiana | następny stan |
|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 8 | −4 | +2 | 10 |
| 1 | 10 | 8 | −4 | +2 | 12 |
| 2 | 12 | 10 | −2 | +2 | 14 |
| 3 | 14 | 12 | 0 | 0 | 14 |
| 4 | 14 | 14 | +2 | −2 | 12 |
| 5 | 12 | 14 | +2 | −2 | 10 |

Karta G przy starcie 8 daje stany 8,10,12,12,12,12,12. GD daje 8,10,12,14,14,12,10. Pierwsza różnica w zmianie występuje w turze 2: bieżący stan w obu wariantach wynosi 12. G odczytuje 12, więc zmienia o 0. GD odczytuje poprzedni stan 10, więc zmienia o +2. W turze 3 GD otrzymuje odczyt 12 i nie modyfikuje bieżącego 14. W turze 5 GD korzysta z dawnej wartości 14, dodając do obecnie równego 12 stanowi zmianę −2, po której nowy stan wynosi 10.

Bezwzględna różnica od 12 w GD w stanach od 0 do 6: 4,2,0,2,2,0,2. W kartach G: 4,2,0,0,0,0,0. Odpowiedni podpis: „W turze 2 wariantu GD zmiana +2 wynika z kartki stanu 1 równej 10, choć bieżący stan wynosi 12. W rezultacie nowy stan osiąga 14”. Jeśli odnotowałeś błędnie w turze 2 zmianę zero, odczytano bieżącą liczbę zamiast kartki wcześniejszej. Porównanie tabeli ze znacznikami tur jest skuteczniejsze niż zgadywanie kierunku dalszego ruchu. Nie przenosimy tej sekwencji na fizjologię czy urządzenie. To wyłącznie rachunki uzyskane z gotowego regulaminu fikcyjnej gry.

## Stacja 4 — kilka składników zmiany

| Tura | S | zmiana G | W | suma zmian | wynik |
|---|---:|---:|---:|---:|---:|
| A | 8 | +2 | −2 | 0 | 8 |
| B | 8 | +2 | +1 | +3 | 11 |
| C | 14 | −2 | +2 | 0 | 14 |
| D | 14 | −2 | −1 | −3 | 11 |

Dla A i C stan końcowy jest identyczny jak stan początkowy, choć G wykonało zmianę i wystąpił podpisany składnik W. Całkowita zmiana zero może zatem być wynikiem sumy dwóch niezerowych składników. B i D mają identyczny stan końcowy 11, lecz różne stany początkowe i odmienne sumaryczne zmiany. Nie można wnioskować o historii tylko na podstawie końca. Każda karta musi być opisana razem z danymi początkowymi i wszystkimi składnikami.

Jeżeli nie znamy reguły zmiany i W, z samego S i wyniku końcowego znamy jedynie sumę obu składników. Na przykład całkowita zmiana +1 może być sumą +2 i −1 albo −2 i +3. Może także być sumą 0 i +1, jeśli dopuszczamy taki wariant. To rozwiązania arytmetyczne, nie identyfikacja przyczyn lub zdarzeń. Gdy reguła i stan użyty w tej regule są znane, można obliczyć brakujący składnik w ramach założeń modelu, co będzie przedmiotem ostatniej stacji. Nie należy traktować takiego obliczenia jako osobnego, niezależnego pomiaru brakującej wielkości.

## Stacja 5 — protokół V1 i V2

Różnice między kolejnymi stanami 10,12,12,14 wynoszą +2,0,+2. W V1 nie znamy ani karty, ani W. Przyjmując G albo P jako dwa odrębne dopuszczalne modele, otrzymujemy:

| tura | S | stan następny | zmiana G | W zgodne z G | zmiana P | W zgodne z P |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 10 | 12 | +2 | 0 | +2 | 0 |
| 1 | 12 | 12 | 0 | 0 | +2 | −2 |
| 2 | 12 | 14 | 0 | +2 | +2 | 0 |

Obliczenia kontrolne dla G: 10+2+0=12, 12+0+0=12, 12+0+2=14. Dla P: 10+2+0=12, 12+2−2=12, 12+2+0=14. Obie tabele odtwarzają ten sam ciąg liczb. Dopóki reguły i składniki nie są niezależnie określone, nie można wybierać jednej tabeli jako rzeczywistego przebiegu. W V2 podano regułę G i aktualny odczyt, stąd wartości W obliczone warunkowo to 0,0,+2. Informacja „W nie rejestrowano bezpośrednio” pozostaje w mocy. W nie zmienia się automatycznie w zarejestrowane zdarzenie tylko dlatego, że potrafimy je odtworzyć z równania; jest brakującym składnikiem modelu określonym przy przyjętej regule.

Podpis V1: „Trzy różnice stanów wynoszą +2,0,+2; bez znajomości karty i W istnieją różne zgodne rozkłady”. Podpis V2: „Przy dopisanej regule G i aktualnym odczycie, brakujące składniki W wynikałyby jako 0,0,+2, lecz nie zostały niezależnie odnotowane”. Przykład własny: sekwencja 12,14,14. G daje w kolejnych turach zmianę 0 oraz −2, więc odpowiednie W musiałyby wynieść +2, +2. P daje dwie zmiany +2, więc W wyniosłyby 0, −2. Oba zestawy są zgodne z sekwencją: 12+0+2=14 i 14−2+2=14; 12+2+0=14 i 14+2−2=14. Do odróżnienia wariantów brakuje potwierdzenia treści reguły albo niezależnej informacji o poszczególnych składnikach zmian. Nie znamy przyczyn W i nie przypisujemy mu żadnego analogonu klinicznego.

## 📋 Rubryka samooceny (informacyjna, bez progu)

- **2 pkt:** poprawny znak różnicy i wartość bezwzględna oraz porównanie G i H, w tym własny przykład.
- **2 pkt:** cztery ciągi stacji 2, wskazanie pierwszej różnicy i ograniczenia pojedynczego wyniku.
- **2 pkt:** komplet sześciu tur GD, czytelne odróżnienie bieżącego stanu od wcześniejszej kartki.
- **2 pkt:** cztery poprawne bilanse stacji 4, odróżnienie braku całkowitej zmiany od braku poszczególnego składnika.
- **2 pkt:** dwie zgodne rekonstrukcje V1 i poprawne obliczenia warunkowe V2.
- **2 pkt:** własna sekwencja i poprawny podpis odróżniający informację dostępną od obliczonej.

Przyznaj sobie jeden punkt za poprawne częściowe wykonanie, zero za element pominięty. Suma dwunastu punktów jest informacją o wykonaniu pracowni, bez progu zaliczenia i bez wpisu oceny. Po samosprawdzeniu wybierz jedną tabelę, w której szczególnie ważna jest kolejność tur albo wiedza o składnikach. Zrekonstruuj jej opis w pełnym zdaniu. Jeśli drugiej osobie wyjaśniasz różnicę między odczytem a bilansem, użyj wyłącznie umownych stanów z tej planszy. Nie przedstawiaj wyników gry jako parametrów biologicznych, zasad diagnozowania lub podstawy decyzji o leczeniu.
