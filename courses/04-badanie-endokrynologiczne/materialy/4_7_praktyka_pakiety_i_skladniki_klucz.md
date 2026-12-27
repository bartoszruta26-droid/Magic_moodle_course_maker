# 4.7. Pakiety i składniki — klucz samodzielny

Przed sprawdzeniem obliczeń upewnij się, że używasz właściwej legendy: X daje po jednym A i B, Y dwa A i jedno B, Z jedno A i dwa B. Liczby całkowite oznaczają wolne żetony albo całe paczki fikcyjnej kartoteki. Nie jest to analiza chemiczna ani laboratoryjna, nie występują rzeczywiste jednostki biologiczne. W tych zadaniach nie zmienia się symbol A w symbol B, a pakiety są tylko sposobem grupowania elementów. Wszelkie dodatkowe założenia powinny być jawne. 

## A — różne jednostki liczenia

A1: A_tot=2+2+2×2+1=9; B_tot=1+2+2+2×1=7. E=2+1+2+2+1=8. Łączna liczba żetonów 16. A2: A_tot=4, B_tot=8, E=4, suma 12. Chociaż A2 ma mniej obiektów i mniejszą ogólną liczbę żetonów, ma więcej B (8 zamiast 7). Nie można zatem wnioskować o każdym rodzaju składnika z samej liczby obiektów albo z sumy wszystkich kategorii. To podstawowy przykład informacji, którą traci pojedyncza suma.

Karta A3 z samymi wolnymi żetonami: a=9, b=7, x=y=z=0. A_tot=9, B_tot=7, E=16. W porównaniu z A1 zasób każdej kategorii pozostał ten sam, a liczba obiektów wzrosła z 8 do 16. W modelu paczka jest liczona jako jeden obiekt, choć zawiera więcej żetonów. Przy rozgrupowaniu paczek zwiększa się liczba odrębnych obiektów, nie przybywa rzeczywistych żetonów. W innym sposobie liczenia trzeba byłoby jawnie podać, że E oznacza na przykład tylko paczki albo tylko wolne elementy, zamiast mieszać definicje. 

## B — zachowanie składowych

B1: A=1+2+2+1=6, B=1+2+1+2=6, E=6. B2: A=6, B=6, E=6. Obie mają identyczne całkowite liczby kategorii, więc są zgodne z tym samym zamkniętym zasobem w zakresie tego testu. To nie znaczy, że każdy pakiet ma to samo pochodzenie ani że oba opisy są identyczne: B1 ma wolne elementy i zróżnicowane paczki, B2 wyłącznie X. B3: A=6+1=7, B=3+2=5, E=4. Suma nadal wynosi 12, lecz A i B są odmiennie rozłożone. Użycie samej liczby 12 nie pozwala ujawnić przejścia z 6/6 do 7/5. 

Własny wariant: a=8, b=4, brak paczek. Suma 12, A=8 i B=4. Nie można uznać go za równoważny zamkniętemu zasobowi A=6/B=6, jeżeli obie kategorie muszą się zachować. Przy dodatkowym transferze mogłyby wystąpić różne wyjaśnienia, lecz nie wolno ich odgadywać. Trzeba zapisać osobne składowe i status informacji o granicach zbioru.

## C — legenda i identyfikator

C1 według oryginalnej legendy: trzy X dostarczają 3 A i 3 B, jedna Y 2 A i 1 B. Suma A=5, B=4, E=4. C2 według drugiej legendy: trzy paczki o nowym składzie (2,1) dostarczają 6 A, 3 B, jedna paczka o nowym składzie (1,2) dostarcza 1 A, 2 B. Suma A=7, B=5, E=4. Identyczność liczby obiektów i ciągu napisów „trzy X, jedna Y” nie dowodzi identyczności kategorii. W drugiej legendzie można użyć nazw X′ i Y′; z punktu widzenia oryginalnych składów X′ odpowiada Y, Y′ odpowiada Z. 

Dwa rejestry można porównywać po jednoznacznym przypisaniu ich symboli do tej samej definicji, zachowaniu liczebności i wskazaniu zakresu. Nie wolno zmieniać treści paczki bez odnotowania, że zmieniła się jej definicja lub sposób opisu. Gdyby nie udostępniono drugiej legendy, jedyną potwierdzoną informacją byłaby liczba oznaczonych obiektów, nie ich skład. To uzasadnia odłożenie porównania, a nie dopisanie wygodnych wartości.

## D — zmienna nieznana

D1: A=1+2+2y+1=4+2y, B=2+2+y+2=6+y, E=1+2+2+y+1=6+y. Przy y od 0 do 3 A przyjmuje wartości 4,6,8,10, B wartości 6,7,8,9 i E wartości 6,7,8,9. To zbiory powiązanych wartości, nie dowolne niezależne przedziały: np. A=10 przy y=3 wiąże się z B=9 i E=9. Przy y=1 wariantowo A=6, B=7, E=7. 

Jeśli inny zapis mówi A=9, równanie 4+2y=9 daje y=2,5, ale w zadaniu y jest całkowitą liczebnością paczek. Wniosek: żaden dopuszczalny y nie spełnia tej wartości przy reszcie założeń. Nie należy zaokrąglać do dwóch lub trzech, bo nie uzyska się wtedy zadanej sumy A. To informacja o niespójności modelowych kart, nie dowód błędu konkretnej osoby ani realnego stanu. Jeżeli A=9 pochodzi z innego zakresu, porównanie może być nieuprawnione; nie można wtedy uznać niespójności w tym samym zbiorze. Potrzebne jest potwierdzenie zakresu, legendy i kompletności.

## E — transfer między pokojami

Początkowo E1: 4 A,3 B, E=7; E2:2 A,5 B,E=7. Łącznie 6 A i8 B, E=14. Po przeniesieniu dwóch A: E1=2 A,3 B,E=5; E2=4 A,5 B,E=9. W całym zbiorze nadal 6 A i8 B, E=14, tylko położenie się zmieniło. Po zapisaniu dwóch paczek X w E2 pozostają w nim wolne 2 A i3 B oraz x=2. A_tot=2+2=4, B_tot=3+2=5, E=2+3+2=7 zamiast 9. Liczba obiektów się zmniejszyła, lecz zasoby odrębnie pozostają takie same. Dwa kroki mają różne znaczenie: transfer między pokojami zmienia stan jednego pokoju, a grupowanie pozostawia zasób danego pokoju bez zmian.

Jeśli wiemy wyłącznie o E1, jego lokalna różnica A wynosi −2. Nie można z niej wyprowadzić straty w całym zbiorze albo zniszczenia żetonów bez informacji o miejscu docelowym i granicach modelu. Dopisanie drugiego pokoju jako partnera transferu jest uzasadnione tylko wtedy, gdy jest to informacja podana w scenariuszu, nie zgadywana z wyniku.

## F — samodzielny kontrprzykład

Pierwszy opis: a=8,b=6,x=y=z=0, E=14. Drugi: a=2,b=0,x=6,y=z=0, A=8,B=6,E=8. Trzeci: a=9,b=5,x=y=z=0, A=9,B=5,E=14; zachowuje łączną czternastkę, lecz nie zasób każdej kategorii. W wersji z brakującym y trzeba ustalić jego liczbę albo uzyskać niezależny, jednoznaczny zapis zasobu jednej kategorii przy znajomości pozostałych liczb. Dopiero wtedy można rozwiązać równanie i sprawdzić, czy liczba jest dopuszczalna. Zgodność kategorii nie rozstrzyga, jak przeorganizowano pakiety — istnieją różne opisy tych samych całkowitych zasobów. 

## Rubryka samosprawdzenia

Na każdej stacji 0 oznacza pomieszanie jednostek liczenia lub brak odpowiedzi; 1 częściowo poprawny rachunek z niepełnym uzasadnieniem; 2 poprawny wynik oraz opis ograniczeń. A: zasób vs paczka; B: suma vs składowe; C: jawna legenda; D: brak i całkowitość liczebności; E: granice zbioru; F: kontrprzykład. Maksymalna suma 12 służy wyłącznie planowaniu własnej nauki, nie ocenie zdrowia, zaliczeniu lub ustalaniu kwalifikacji. Jeśli otrzymałeś niemożliwą wartość, przeanalizuj ponownie dane i warunki, zamiast poprawiać liczbę dowolnie. 
