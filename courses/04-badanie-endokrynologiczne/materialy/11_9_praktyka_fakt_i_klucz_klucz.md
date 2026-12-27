# 11.9 · Klucz formujący: fakt i klucz

Nie jest to klucz egzaminacyjny. Służy wyłącznie do porównania rozumowania w papierowych modelach. Dopuszczalne są inne oznaczenia, jeśli zachowują identyczne znaczenie. Nie zapisujemy ani nie oceniamy rzeczywistych danych. Wynik nie świadczy o kwalifikacjach do obsługi systemów medycznych.

## 🔎 Stacja 1

P → T, tytuł jest cechą planszy. Odwrotność T → P nie obowiązuje, ponieważ P1 i P2 zgodnie z deklaracją mają tytuł Fala. Konflikt w kartach pokazów dotyczy wierszy P1 S1 Fala i P1 S2 Zatoka. Występowanie dwóch miejsc nie uzasadnia dwóch równoczesnych tytułów w tym modelu. Deklaracja katalogu niezależnie podaje Fala jako właściwy tytuł, zatem rozbieżność wskazujemy dokładnie względem niej. Karta P3 Lód znika w wykazie samych pokazów mimo istnienia planszy. Właściwa tabela plansz zawiera P1 Fala, P2 Fala, P3 Lód, a tabela pokazów trzy zadeklarowane pary.

Przykładowy komunikat: „Dla P1 w kartach pokazów zapisano Fala oraz Zatoka, podczas gdy deklaracja ustanawia jeden tytuł Fala. Nie wiemy, na którym etapie kopia pozyskała błędną nazwę i nie przypisujemy odpowiedzialności bez informacji o pochodzeniu”. Częstą pomyłką jest zastąpienie klucza P parą T,S. T nie jest jednoznacznym identyfikatorem i zmiana tytułu nie oznacza, że pojawiła się inna plansza. W modelu nazwa opisuje obiekt, nie stanowi jego stałej tożsamości.

## 🔎 Stacja 2

Karty obiektów: K1 Atlas, K2 Folder, K3 Mapa; klucz K. Karty miejsc: M1 R, M2 Q; klucz M. Karty pokazów: (K1,M1) A, (K1,M2) B, (K2,M1) C; klucz K,M. Dla K1 M2 składają się Atlas, Q i forma B. K2 M2 nie występuje w zadeklarowanym katalogu pokazów, toteż nie tworzymy jego postaci przez połączenie dostępnych kart obiektu i miejsca. Nie twierdzimy, że poza obrębem katalogu nigdy nie istniał. Jego nieobecność określa zakres wiedzy tego modelu.

K1 występuje zarówno z formą A, jak i B. Gdyby forma należała do K1 jako całości, nie moglibyśmy wiernie zapisać tych dwóch faktów. Dodajemy M3 Z wyłącznie do kart miejsc. W szerokiej tabeli wymagającej pary K,M trzeba byłoby wymyślić obiekt do M3 lub użyć pola bez właściwego klucza: jest to przykład anomalii wstawiania. W modelu po rozdzieleniu informacje nie są od siebie uzależnione w sposób sprzeczny z deklaracją. Nie należy jednak usuwać pary K,M z wykazu pokazów, gdyż to właśnie ona zachowuje właściwą relację.

## 🔎 Stacja 3

Zależności U → B oraz B → O oznaczają, że jeżeli dwa stanowiska należą do jednego budynku, jego opis w jednej zadeklarowanej wersji powinien być identyczny. U → O wynika z nich przechodnio, natomiast U → oznaczenie stanowiska to reguła opisująca bezpośrednio stanowisko. Karty stanowisk: U1 R B1, U2 S B1, U3 T B2. Karty budynków: B1 opis sporny, B2 Jasny. Nie wybieramy większościowego wpisu jako dowodu prawdziwości. Jeżeli autor katalogu potwierdził wersję Szary dla B1, karta budynku może zawierać Szary. Oba odtworzone wiersze mają więc opis Szary, a oznaczenia R i S pozostają różne.

Oddzielenie kart ogranicza anomalię aktualizacji, ale nie eliminuje błędów merytorycznych. Gdyby ktoś wpisał B1 Biały w jedynej autorytatywnej karcie pomimo niezgodności z obiektem, wszystkie odtworzone opisy byłyby zgodne między sobą, lecz mogłyby być nieprawdziwe. To ważne odróżnienie spójności wewnętrznej od jakości faktu. Normalizacja nie zastępuje walidacji źródła.

## 🔎 Stacja 4

Zmiana nazwy O1 w szerokiej tabeli wymusza poprawkę przy M1 i M2; pozostawienie starej nazwy w jednej kopii powoduje anomalię aktualizacji. Usunięcie ostatniego pokazu O2 M1 pozbawiłoby szeroką tabelę jedynego wiersza zawierającego nazwę obiektu: anomalia usuwania. Dodanie O4 bez miejsca nie ma pełnego klucza w tabeli pokazów: anomalia wstawiania. Oddzielne karty po zmianie: O1 Diament, O2 Koło, O3 Trójkąt, O4 Kwadrat. Karty pokazów: O1 M1, O1 M2. Nie znikają karty O2 ani O3.

Potrzebna jest dodatkowa reguła i potwierdzony fakt o wykreśleniu obiektu z katalogu, niezależny od braku aktywnego powiązania. W obecnym modelu deklaracja odróżnia ich istnienie i połączenie. Nie mamy podstawy, aby uznać koniec pokazu za likwidację obiektu. Nie mylimy też korekty nazwy z utworzeniem nowego obiektu. W rzeczywistym środowisku politykę archiwizacji określają odrębne wymagania, których przykładowa rozpiska nie zastępuje.

## 🔎 Stacja 5

Nieudokumentowane trójki to przykładowo P1 A F2, P1 B F1, P2 A F1, P2 B F1 i P2 B F2. Właściwe pozostają wyłącznie P1 A F1, P1 B F2 oraz P2 A F2. Wykaz plansz i miejsc mówi, które obiekty znamy; nie zawiera informacji, które zestawienia są rzeczywiste. Informacja F2 wystąpiła dwa razy jest podsumowaniem, które nie określa przypisania. Mogłaby dotyczyć innych par. Tabela pokazów zachowuje identyfikatory obu składowych i formę.

Kontrola papierowa polega na tym, że każdą trójkę wynikową można wskazać w dokładnie jednej zadeklarowanej karcie pokazu, a właściwości obiektów odczytuje się przez ich identyfikatory. Przez błędny podział utracono związek. Wymienienie wszystkich możliwości nie stanowi odtworzenia. Nie wystarczy jednak kontrola liczby kart: trzy przypadkowo wybrane trójki również miałyby tę samą liczebność. Trzeba sprawdzić każdą parę i jej właściwość.

## 🔎 Stacja 6

Karta historycznej nazwy ma klucz P,V. Znane pary to P1 V1 Most, P2 V1 Las, P1 V2 Wisła, P2 V2 Las. Plakietka pokazu P1 M1 F1 w V1 ma nazwę Most. Plakietka P1 M2 F2 w V2 ma nazwę Wisła. Lista Most i Wisła nie zawiera przyporządkowania do V1 i V2. Samo zachowanie dwóch wartości nie wystarcza do ustalenia kolejności ani wersji. Brak wersji przy P1 M3 pozwala jedynie podać dostępne warianty i wskazać brak wiarygodnego przyporządkowania w historii. Nie dowodzi ani Most, ani Wisła.

P → T nie obowiązuje bez ograniczenia do jednej wersji w połączonym katalogu historycznym, ponieważ P1 ma dwa różne tytuły. (P,V) → T zachowuje regułę przy podanym modelu. Można nadal prowadzić oddzielny wykaz bieżących nazw, ale nie mylić go z zapisem dawnych zdarzeń. Tytuł w danym źródle i tytuł po aktualizacji są innymi faktami, gdy historia ma znaczenie.

## 📋 Rubryka samodzielna

Każda stacja: 0 punktów za brak poprawnej reguły i wyniku; 1 za poprawną regułę albo wynik z niepełnym uzasadnieniem; 2 za poprawne rozróżnienie oraz uzasadniony wynik z ograniczeniem. Maksymalnie 12. Nie jest to próg zaliczenia.

- Stacja 1: zależność oraz kontrprzykład, odrębna karta planszy.
- Stacja 2: trzy tabele i rekonstrukcja bez nowych par.
- Stacja 3: przypisanie opisu budynku oraz rozróżnienie spójności i prawdziwości.
- Stacja 4: trzy anomalie i stan po zmianach.
- Stacja 5: poprawny wykaz relacji i przykłady fikcyjnych nadmiarowych trójek.
- Stacja 6: klucz historyczny, odtworzenie i uczciwa niepewność.

Jeżeli nie uzasadniłeś jednego z wniosków, wróć do deklaracji modelu, zaznacz właściwy klucz i rozwiąż stację ponownie na czystej kartce. Własne błędy są okazją do nauki, nie podstawą oceny osoby. Samosprawdzenie jest osobnym zestawem informacji zwrotnej, nie bankiem egzaminacyjnym. Źródła i ograniczenia licencji wskazano w karcie uczestnika.
