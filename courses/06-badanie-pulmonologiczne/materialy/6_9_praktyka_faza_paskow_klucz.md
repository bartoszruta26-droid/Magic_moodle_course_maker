# ✅ 6.9. Klucz ćwiczenia formującego: faza pasków

Wszystkie rozwiązania odnoszą się wyłącznie do kart z neutralnymi znakami X i O. Nie oceniają ludzi, chorób, rzeczywistych wariantów ani dokumentów klinicznych. Najpierw porównaj swoje paski, następnie przeczytaj uzasadnienia. Nie musisz używać dokładnie tej samej kolejności, jeżeli zachowałeś wszystkie relacje.

## A. Trzy zmienne pozycje

| ID | U | V | P–Q | P–R | Q–R |
|---|---|---|---|---|---|
| A1 | XXX | OOO | razem | razem | razem |
| A2 | XXO | OOX | razem | osobno | osobno |
| A3 | XOX | OXO | osobno | razem | osobno |
| A4 | XOO | OXX | osobno | osobno | razem |

A1. Każda kolumna ma dokładnie jeden X i jeden O. Po przyjęciu umownego X w P na U wybieramy X albo O w Q, następnie X albo O w R. Drugie wiersze uzupełniamy przeciwnymi znakami. Dostajemy cztery rozwiązania. Jeżeli otrzymałeś więcej, sprawdź, czy nie wymieniłeś również zamienionych kolejności jako osobnych par. Jeżeli mniej, zaznacz na osobnej kartce cztery zestawy decyzji w Q i R.

A2. Relacja Q–R jest określona po ustaleniu obu relacji względem P: jeżeli znaki X w Q i R leżą oba z X z P lub oba po drugiej stronie, leżą razem. Jeżeli dokładnie jeden z nich leży z X przy P, są osobno. Sprawdza się to w każdym wierszu powyższej tabeli. Można wykorzystać dwa kolory, ale zawsze zapisz także słowo „razem” lub „osobno”.

A3. Zamienione zapisy to OOO/XXX, OOX/XXO, OXO/XOX, OXX/XOO. Wszystkie są zapisami tych samych czterech nieuporządkowanych par. Osiem jest liczbą zapisów z nazwami U i V, nie liczbą odrębnych par bez tych nazw. Jeśli ktoś uzna U i V za osobne, trwale oznaczone przedmioty, musi jawnie określić inną konwencję. Tutaj celowo tego nie robimy.

A4. Warunek P–R razem zachowuje A1 i A3, które różnią się Q. Nie rozstrzyga Q samodzielnie. Pamiętaj, że dodanie informacji ogranicza możliwe konfiguracje, a nie zmienia fizycznie znaku na papierze.

A5. Dodatkowy warunek Q–R osobno usuwa A1. Pozostaje A3, ponieważ X przy P i R jest na U, X przy Q na V. Równoważny zapis zamienia całe wiersze; nie trzeba ustalać znaczenia etykiet U i V. Jeżeli wybrałeś A2, sprawdź pierwsze ograniczenie, nie tylko ostatnie. A2 spełnia Q–R osobno, lecz nie P–R razem.

A6. Cztery konfiguracje są wynikiem ustalonych reguł kombinatorycznych. Nie wiemy, jaki mechanizm wytworzył kartę albo jak często poszczególne konfiguracje spotyka się w hipotetycznym archiwum. Możliwa wartość nie jest tym samym co empiryczna częstość ani oszacowanie prawdopodobieństwa.

## B. Stałe pola, brakujący znak

B1. Przy kolejności P,Q,R,S uzyskujemy X O X X / O O O X albo X O O X / O O X X. Q i S są jednakowe na obu paskach, można je przepisać bez decyzji. Jedynie P i R mają różne znaki, zatem istnieją dwie pary, cztery zapisy przy nazwanych paskach. Pomyłka polegająca na liczeniu wszystkich czterech kolumn jako zmiennych daje zbyt wiele konfiguracji.

B2. Cztery pary to XXXX/OOOX, XXOX/OOXX, XOXX/OXOX, XOOX/OXXX. W każdym przypadku znak S jest X na obu paskach. Pierwsza oraz trzecia para mają tę samą relację P–R razem; druga i czwarta mają ją osobno. Dla każdej relacji P–R z B1 pojawiły się dwie możliwości fazy Q, ponieważ Q stała się dodatkową zmienną kolumną. Nie powiększyliśmy liczby pasków, lecz liczbę ich możliwych opisów.

B3. Jedyny zestaw to XOOX/XOOX. Zamiana nazw nie daje drugiego zapisu o innej zawartości. Potęga z wykładnikiem k minus jeden opisuje sytuację, w której istnieje przynajmniej jedno miejsce pozwalające odróżnić paski. Przy braku takich miejsc mamy jedną parę i jeden zapis zawartości.

B4. Jeżeli brakujący Q to O, pozostaje wariant B1 i dwie konfiguracje. Jeżeli jest X, pozostaje B2 i cztery konfiguracje. Suma sześciu możliwości odpowiada dwóm rozłącznym wersjom zawartości marginalnej, nie sześciu równoważnym alternatywom jednej kompletnej karty. Uczestniku, sprawdź teraz, czy Twoja lista ma jedną kolumnę Q o dwóch O i osobną listę z różnymi znakami.

B5. Do wyboru listy potrzeba informacji o brakującym znaku. Przyjęcie którejś wartości samo nie ustala relacji pomiędzy zmiennymi polami. Przykład XOXX/OOOX należy do B1, a nie B2, ponieważ w Q obie litery są O. Dla porównania XOXX/OXOX należy do B2: w Q pojawia się X oraz O. Obie karty mają identyczne marginalia P i R oraz identyczną relację P–R, ale odmienną zawartość Q.

B6. Model poprawnego zawiadomienia: „P i R zawierają po jednym X i O, S zawiera dwa X. W Q jeden znak jest O, drugi pozostaje nieznany. Relacje między różnymi kolumnami nie są opisane”. Odbiorca może z takiego tekstu odtworzyć podział na dwie listy. Gdyby dostał jedynie „karta niekompletna”, nie wiedziałby, które informacje zachować.

## C. Bloki

C1. Łącząc a z c oraz b z d otrzymujemy XXXO/OOOX, a łącząc a z d oraz b z c: XXOX/OOXO. Obie pary spełniają lokalne zapisy bloków. Nie są równoważne przez zamianę pełnych wierszy. Sprawdź najpierw lewą i prawą połowę każdego z uzyskanych pasków osobno, dopiero potem porównuj całe wiersze.

C2. Pierwszy zestaw ma X z P i R razem, drugi osobno. W obu P–Q pozostaje razem, a R–S osobno: są to relacje wewnętrzne, które zachowujemy niezależnie od wyboru połączenia. To przykład sytuacji, w której lokalna faza nie wymaga znajomości rozstrzygnięcia globalnego.

C3. Informacja b–c wybiera drugi zestaw (a–d i b–c). Na każdym bloku znaki pozostają takie jak wcześniej. Zmienia się wyłącznie poziom wiedzy o tym, która lewa połowa odpowiada której prawej. Jeżeli zamiast wskazać łącznik zamieniłeś znaki w samym bloku, stworzyłeś trzecią kartę, a nie złożyłeś zadane dwie.

C4. Przy założeniu dokładnie dwóch różnych pasków prawe c może odpowiadać tylko jednemu z a i b. Oba zdania naraz są niespójne. Nie tworzymy dodatkowej kopii c ani nie przesuwamy symboli; w tym modelu komplet ograniczeń nie daje rozwiązania. Rozróżnij taką niespójność od wcześniejszej sytuacji, kiedy dwie konfiguracje były dopuszczalne z powodu braku łącznika.

C5. Jeżeli nazwy U i V są jedynie lokalne, wymagane jest osobne ustalenie relacji bloków. Jeżeli zostały zdefiniowane jako globalne identyfikatory tej samej pary obiektów, można łączyć U z U i V z V. Bez zadania wspólnej konwencji słowo U nie jest dowodem tożsamości. W obu interpretacjach nie zmieniamy znajomości wewnętrznych relacji.

C6. Przykład: „W P–Q dwa X są razem, a w R–S osobno. Nie wiadomo, czy X w P oraz X w R znajdują się na jednej kopii. Dopiero łącznik określający, która lewa i prawa część tworzą całość, pozwala wybrać jeden z dwóch zestawów”. Trzy zdania powinny opisywać to samo ograniczone zadanie, nie nową sytuację.

## D. Opisy i korekta

D1/D2. W obu P–Q osobno, P–R razem. Zawartość pary jest XOX/OXO. W D3 mamy P–Q razem, P–R osobno (XXO/OOX). Porównanie relacji nie zależy od kolejności dwóch wierszy, o ile nazwy są jedynie porządkowe. Zwróć uwagę, że pojedyncze przestawienie znaków P między paskami D1 nie jest zamianą pełnego wiersza.

| Porównanie | Zgodność opisu | Rozstrzygnięcie |
|---|---|---|
| D1 z D2 | Tak | Ta sama pełna para |
| D1 z D3 | Nie jako kompletne układy tej samej karty | Odmienne fazy |
| D4 z D1 | Tak | Wciąż jedna z czterech możliwości D4 |
| D4 z D3 | Tak | Także dopuszczalna alternatywa |

D4 nie potwierdza równocześnie dwóch sprzecznych pełnych układów, tylko nie zawiera informacji, która między nimi rozstrzyga. Różnica pomiędzy zgodnością z niepełnym opisem i tożsamością pełnych opisów jest tu istotna.

D5. Przypisanie do szuflad dodaje informację o miejscu każdego paska. Po zamianie dwóch wierszy nie zmienia się nieuporządkowana para znaków, ale opis szuflad jest inny. Zapis „U/V bez nazw kopii” i „U/V z trwałym odniesieniem” nie może być automatycznie traktowany tak samo. Opisz różnicę w dwóch rubrykach: zawartość i lokalizacja.

D6. Pozostają A1 i A3 ze stacji A. D1 odpowiada A3, zatem jest zgodna z relacją P–R razem. Jednak dopiero znana tożsamość obiektu pozwalałaby łączyć jego szczegółowy opis z ograniczeniami D6. Bez tego D1 pozostaje przykładem zgodnego układu, nie dowodem kompletnej zawartości obiektu opisanego przez D6.

E1–E3. E2 jako kopia zmienia widok, nie zawartość pełnej pary. E3 różni się faktycznie przypisaniem znaków względem siebie. Bez wyjaśnienia podstawy i obiektu korekty nie wolno utożsamiać samego przyrostu liczby wersji z przyrostem wiedzy. W pracy edukacyjnej oznacz te dokumenty jako różne reprezentacje albo różne układy, zamiast wybierać według chronologii.

D6. Możliwy zapis końcowy: „Marginalia: D4 opisuje trzy pary X/O. Faza: D1 to XOX/OXO. Granica fazy: D4 nie rozstrzyga między czterema pełnymi parami. Tożsamość: D1 i D2 są równoważne w konwencji anonimowych pasków, natomiast E3 przedstawia odmienny układ”. Jeśli zamiast D1 wykorzystałeś D3 jako przykład fazy, również jest to poprawne, pod warunkiem zachowania jego relacji.

## 📝 Rubryka samodzielnej pracy (bez ocen)

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję jednego przykładu | Wracam do teorii |
|---|---|---|---|
| Rozpoznaję margines i parę | Pokazuję dwa różne zestawy o tych samych kolumnach | Odtwarzam przykład W | Myliłem kolumnę z paskiem |
| Eliminuję równoważne zapisy | Zamieniam całość, nie wybrane pole | Korzystam z konwencji A | Nadałem nazwie znaczenie bez podstawy |
| Łączę bloki | Wskazuję dwa lokalnie zgodne układy | Rysuję dwa łączniki ze stacji C | Scalam na podstawie samych nazw |
| Zachowuję informację o braku | Odróżniam nieznany znak od nieznanej fazy | Uzupełniam komunikat B6 | Domyślnie zastępuję brak przez O |

Wybierz po jednej czynności do poprawy. Ćwiczenie jest ukończone, gdy umiesz wskazać konkretny kontrprzykład dla własnego błędu. Nie wymaga wyniku liczbowego, dokumentacji osobowej ani wykonania jakiegokolwiek badania.
