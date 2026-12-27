# 6.5 — Klucz i samoocena: migracja etykiet

Klucz dotyczy [nieocenianego zadania](6_5_praktyka_migracja_etykiet.md). Nie jest interpretacją danych onkologicznych. Wszystkie wartości dotyczą umownych papierowych kart. Nie przypisujemy punktów, lecz sprawdzamy rozumowanie, zakres i założenia.

## A. Jedna karta

**A1.** A: suma 14+22+24=60, n=3, średnia=20. B: suma 2+6+10=18, n=3, średnia=6. Katalog: suma 78, sześć kart, średnia=13. Jeśli obliczono średnią nieważoną z 20 i 6, w G0 przypadkowo daje właściwy wynik 13 ze względu na równe liczebności. Zachowaj sumy i n, ponieważ w kolejnych wariantach nie będą symetryczne.

**A2.** G1: A traci P=14, pozostają 22,24, suma 46, n=2, średnia 23. B zyskuje P, suma 32, n=4, średnia 8. Obie średnie wzrosły (20→23, 6→8). Suma katalogu nadal 46+32=78, sześć elementów, średnia 13. Nie zmieniono żadnej wartości P, Q, R, S, T, U. Wzrost odnosi się do dwóch różnych składów grup, a nie do poprawy indywidualnych wyników. 

**A3.** W G2 od stanu G0 przechodzi R=24. A: 60−24=36, n=2, średnia 18 (spadek o 2). B: 18+24=42, n=4, średnia 10,5 (wzrost o 4,5). R ma wartość wyższą niż dawna średnia A i B. Usunięcie elementu powyżej średniej obniża średnią grupy opuszczanej, a dodanie powyżej średniej podnosi średnią grupy przyjmującej. Nadal średnia katalogu wynosi 13. Sam kierunek przeniesienia nie określa kierunku zmian średnich.

**A4.** W G3 przechodzi U=10 z B do A. B: 18−10=8, n=2, średnia 4 (spada z 6). A: 60+10=70, n=4, średnia 17,5 (spada z 20). U jest powyżej średniej opuszczanej B i poniżej średniej przyjmującej A. Zatem obie średnie maleją mimo niezmiennego katalogu. Zjawisko działa w przeciwnym kierunku, gdy zmieni się układ relacji przenoszonej wartości i średnich grup. Wniosek: nie sama etykieta „migracja”, lecz konkretne wartości względem średnich wyznaczają zmianę.

**A5.** Pewne jest, że podane średnie wzrosły w obu grupach po porównaniu opisanych wersji. Nie można z tego ustalić, czy pojedyncze wartości uległy zmianie, jeśli raport zawiera wyłącznie średnie. W ćwiczeniu posiadamy dodatkowo komplet kart i informację o ich niezmienności, więc wiemy, że zmiana wynika wyłącznie ze składu. W innych raportach należałoby znać członkostwo i wyniki w odpowiednich wersjach. Nie należy rozszerzać przykładu matematycznego na realne wyniki zdrowotne.

**A6.** Nieważona średnia średnich G1: (23+8)/2=15,5. Średnia katalogu ważona liczebnościami: (2·23+4·8)/6=(46+32)/6=13. Pierwsza wartość opisuje dwa identycznie ważone wyniki grup niezależnie od ich n, druga każdy odrębny element katalogu z jednakową wagą. Nie są zamienne. W G1 A ma dwie karty, B cztery, więc nieważone porównanie nadmiernie waży A w odniesieniu do opisanej populacji.

## B. Warunki migracji

**B1.** A: 10+12+14+18+26=80, n=5, średnia 16. B: 2+4+6+8=20, n=4, średnia 5. Katalog: 100/9≈11,111. Średnie grup są odrębne od średniej katalogu, a ich wagi wynoszą odpowiednio 5/9 i 4/9. Bez podanych liczebności nie można dokładnie odtworzyć średniej ogólnej w tym przykładzie.

**B2.** Wynik transferu x=10 jest między średnimi: 5<10<16. Po transferze A: (80−10)/4=17,5; B: (20+10)/5=6. Obie wzrosły. Warunek jest spełniony ściśle, ponieważ x leży powyżej średniej B oraz poniżej średniej A. Gdyby ten sam wynik karty pozostał w A, średnie nie zmieniłyby się w tym zamkniętym katalogu.

**B3.** x=26 jest powyżej obu średnich. A: (80−26)/4=13,5 (spadek), B: (20+26)/5=9,2 (wzrost). Kierunek transferu pozostaje A→B, ale usuwamy wynik powyżej średniej źródła. Nie wolno stosować reguły „obie rosną” bez sprawdzenia warunków. W obu wariantach B2 i B3 suma katalogu nadal wynosi 100 przy dziewięciu elementach.

**B4.** Podzbiór 10 i 12 ma sumę 22, n=2, średnią 11. Po transferze A: (80−22)/3=58/3≈19,333; B: (20+22)/6=7. Obie wzrosły, bo 5<11<16. Warunek dotyczący średniej transferowanego podzbioru można uzasadnić: usunięcie łącznie dwóch elementów o średniej niższej niż A zwiększa średnią pozostałych, a ich dołączenie przy średniej wyższej od B zwiększa średnią B. Nie jest konieczne, aby każdy element osobno spełniał identyczne warunki, gdy analizuje się transfer grupowy; decyduje ich średnia i liczba.

**B5.** Przed zmianą A: średnia 12, B: średnia 6. Przenoszona wartość 12 równa się średniej A. Po zmianie A ma jedną kartę 12, średnia pozostaje 12. B ma 4,8,12, średnia wynosi 8. Tylko B wzrasta ściśle. Jeśli przenoszona wartość równałaby się średniej odbiorczej, jej dodanie nie zmieniłoby tej średniej. Dlatego w warunku podwójnego wzrostu pojawiają się nierówności ścisłe.

**B6.** Gdy grupa źródłowa z pozostającymi elementami ma średnią a, odbiorcza średnią b, przenoszona karta lub podzbiór średnią x, to dla b<x<a obie średnie rosną. Model wymaga zachowania tożsamości i wartości elementów, niepustej grupy źródłowej po transferze oraz wiarygodnych liczebności. Porównujemy te same rodzaje wyników przy tej samej definicji miary. Wzór nie mówi, które obiekty powinny należeć do której grupy; opisuje skutek zadanego transferu, nie zasadność klasyfikacji.

## C. Dwa składniki zmiany

**C1.** G0 przy r0: A ma M=10,N=20, średnia 15; B O=2,P=6, średnia 4. G1 przy nadal r0: A ma N=20, średnia 20; B M=10,O=2,P=6, średnia 6. Obie rosną wskutek zmiany etykiety, podczas gdy średnia całego katalogu 38/4=9,5 pozostaje ta sama. Dzięki użyciu r0 w obu rachunkach zmiana wyników została wyłączona z tego konkretnego kontrastu.

**C2.** G0 przy r1: A=12,20, średnia 16; B=4,6, średnia 5. Obie średnie wzrosły o 1 w porównaniu z G0/r0. To kontrast wartości przy tym samym członkostwie, ponieważ M i O zmieniają r, a przynależność G0 zostaje w rachunku zachowana. Nie jest dowodem działania określonej przyczyny. Karty jedynie deklarują zmiany wartości.

**C3.** G1 przy r1: A=20, średnia 20; B=12,4,6, średnia 22/3≈7,333. Całkowita różnica B od G0/r0 to 22/3−4=10/3≈3,333. Ścieżka rekwalifikacja najpierw: 4→6 (składnik +2), potem 6→22/3 (+4/3). Suma +10/3. Nie jest to dowód, że w świecie rzeczywistym dokładnie te dwie przyczyny działały w takiej kolejności; to arytmetyczny kontrast według zdefiniowanych wersji.

**C4.** Ścieżka r najpierw: G0/r0 B=4, G0/r1 B=5, G1/r1 B=22/3. Zmiana r daje +1, zmiana grup +7/3. Suma znów +10/3, ale poszczególne składniki są inne niż w C3. Różnica wynika z tego, że w obu ścieżkach zmiana wartości jest liczona dla innych podzbiorów. Wynik końcowy jest ten sam, jednak rozkład zależy od wybranej ścieżki. Nie przedstawiamy go jako jedynego przyczynowego rozkładu.

**C5.** Suma r0: 10+20+2+6=38; suma r1: 12+20+4+6=42, średnie 9,5 i 10,5. Zmiana średniej katalogu wynosi +1. Same etykiety nie mogą spowodować tej różnicy, ponieważ wszystkie cztery karty są nadal ujęte po jednym razie. W modelu zmieniono dwie wartości o +2. Nie przypisujemy tej zmiany rzeczywistemu procesowi leczenia, a jedynie jawnie podanym wartościom kart.

**C6.** M: G0 A, G1 B, r 10→12. O: G0 B, G1 B, r 2→4. N pozostaje A z wynikiem 20, P pozostaje B z wynikiem 6. Grupa B zawiera w G0 O i P, w G1 M, O i P, więc nie jest identyczną grupą. Poprawny raport może pokazać jednocześnie przejścia etykiet i samą zmianę r. Nie musi redukować ich do jednej tabeli średnich, która ukrywa indywidualne przejścia.

## D. Nieznana etykieta i kopia

**D1.** D0: A suma 12+18+24=54, n=3, średnia 18. B suma 3+9=12, n=2, średnia 6. Katalog: 66/5=13,2. Wszystkie identyfikatory są odrębne i wszystkie wartości znane.

**D2.** W D1 znana A zawiera Y=18, n=1, średnia znanych 18. B zawiera X=12,J=3,K=9, suma 24, n=3, średnia 8. Etykieta Z pozostaje brakująca, a kopia Y nie tworzy nowego obiektu. Nie nazywamy wyniku 18 pełną średnią A bez zastrzeżenia „wśród kart o ustalonej etykiecie”. D0 i D1 mogą różnić się nie tylko członkostwem, ale też kompletnością ustalenia etykiet.

**D3.** Jeśli Z należy do A, A=(18+24)/2=21, B pozostaje 8. Obie średnie rosną względem 18 i 6 z D0. Jeśli Z należy do B, A ma 18, B=(12+3+9+24)/4=48/4=12. A nie zmienia średniej, B rośnie. To dwa hipotetyczne warianty, nie dwa rzeczywiście zaobserwowane stany. Nie można ogłosić pewnego podwójnego wzrostu, dopóki etykieta Z nie jest znana.

**D4.** Tak, wyznaczamy średnią katalogu 66/5=13,2, ponieważ znamy wyniki i tożsamości wszystkich pięciu kart. Nie potrzeba ich etykiet do tego rachunku. Nie rozstrzyga to średnich grup, które wymagają informacji o członkostwie. Braki etykiet i braki wartości r są odrębnymi rodzajami niewiedzy. W razie braku r średnia całego katalogu mogłaby nie być jednoznacznie ustalona.

**D5.** Błędne doliczenie kopii Y=18 daje 66+18=84 i n=6, średnią 14. W wariancie Z w A błędna średnia A po rekordach wynosi (18+18+24)/3=20 zamiast 21. Nie jest to porównanie pięciu odrębnych obiektów: podwójna waga Y zmienia zarówno skład zbioru użytego do średniej, jak i mianownik. Można osobno zarejestrować liczbę egzemplarzy, zachowując jeden ID dla oryginalnego obiektu, żeby oba typy informacji nie były sprzeczne.

**D6.** Przykładowy raport: „W D1 X zmieniła etykietę na B, Y pozostaje A, Z ma znany wynik 24 i nieznaną etykietę. J,K pozostają B. Wszystkie pięć wartości jest znanych i niezmienionych; średnia katalogu 13,2. Wśród znanych etykiet A ma średnią 18, B 8. Po warunkowym uzupełnieniu etykiety Z średnie grup wynoszą odpowiednio 21/8 lub 18/12. Dodatkowy wydruk Y jest kopią”. Taki opis ujawnia granicę informacji i pozwala ponownie przeliczyć raport, jeśli pojawi się nowe potwierdzone członkostwo.

## Samoocena bez punktów

| Umiejętność | Umiem wyjaśnić | Wracam do przykładu |
|---|---|---|
| Zachowanie katalogu | Śledzę sumę i liczbę ID | W, A |
| Kierunki średnich | Porównuję x z obiema średnimi | B |
| Zmiana wartości vs etykiety | Oddzielam dwa kontrasty | C |
| Niewiedza i kopia | Nie dopisuję brakującej etykiety | D |
| Zakres wniosku | Nie mylę zmiany grupy z poprawą osoby | Całość |

Po sprawdzeniu wybierz jeden błąd do samodzielnej korekty. Napisz, jaka była jednostka analizy i jaki warunek pozwalał obliczyć średnią. Nie ma formalnej oceny ani progu zaliczenia.
