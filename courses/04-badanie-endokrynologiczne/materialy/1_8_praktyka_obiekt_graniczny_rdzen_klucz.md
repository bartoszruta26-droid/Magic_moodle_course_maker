# 1.8. Klucz samodzielny — obiekt graniczny, wspólny rdzeń i lokalne użycia

Dokument nieoceniany, formujący, bez progu. Rozwiązania dotyczą wyłącznie warunków zdefiniowanych w fikcyjnym modelu R/L/Z. Nie oceniają rzeczywistych zespołów, osób, kompetencji lub systemu opieki. Zachowanie rdzenia nie jest dowodem skuteczności współpracy i nie przesądza, czy dane narzędzie byłoby w pełnym socjologicznym znaczeniu obiektem granicznym.

## 🔑 Stacja 1

| Karta | Zgodność rdzenia | Pole lokalne | Uwaga |
|---|---|---|---|
| X1 | tak | położenie S1 | B1, model mostu, T, 1 |
| Y1 | tak | podpis K2 | te same cztery pola R |
| X2 | tak | położenie S2 | B2, szkic łuku, T, 1 |
| Y2 | nie | podpis K3 | wersja 2 wobec wersji 1 w R |
| Y3 | nie | podpis K2 | „model łuku” wobec „model mostu” w R |

X1 i Y1 reprezentują wspólny rdzeń B1. Ich pola lokalne odnoszą się do dwóch różnych własności, więc nie ma pomiędzy nimi sprzeczności na poziomie zdefiniowanego R. Jeżeli w X1 znajdziemy lokalizację S1, a w Y1 podpis K2, to żadne z pól nie zastępuje ID, rodzaju, zakresu ani wersji. Różnica lokalnych pól jest dopuszczona przez Z.

W Y2 rozbieżność dotyczy wersji. W Y3 dotyczy rodzaju obiektu. Nie wolno samodzielnie wybierać wartości lokalnego formularza jako nowego rdzenia tylko dlatego, że karta wyświetla ten sam numer. Nie ustalamy również z góry, że lokalne wersje są błędne w świecie poza modelem. Poprawny raport: „Y2 zawiera wersję 2, rdzeń udostępniony w katalogu B2 wskazuje 1. Brak informacji, czy wersja 2 jest zatwierdzonym nowym rdzeniem. Y3 zawiera inną nazwę rodzaju względem B1, przy tym samym ID. Nie podano wyjaśnienia.” W ten sposób zachowujemy źródłową rozbieżność, zamiast wymieniać ją na nową niepotwierdzoną wartość.

## 🔑 Stacja 2

Kartoteka wspólna zawiera C1, C2, C3 wraz z ich nazwami. U1 podaje kolejność C2, C1, C3. U2 podaje grupy S1={C1,C3}, S2={C2}. Oba widoki pokazują wszystkie trzy obiekty, lecz w innej kolejności lub grupowaniu. Nie jest to utworzenie nowych obiektów. Osiągnięcie zgodności rdzenia wymaga poprawnych identyfikatorów i pełnych nazw, nie jednakowej kolejności. Etykieta S1 albo S2 jest lokalną częścią U2, nie częścią zdefiniowanego R. Gdyby lokalny widok U1 nie zawierał tych etykiet, nadal może zachować wspólny rdzeń obiektu.

U3 podaje C1 i C2. Jeśli jawnie deklaruje „wybrane karty”, jego dwa wpisy mogą być pełnym zapisem właśnie tego lokalnego wyboru. C3 nadal istnieje we wspólnej kartotece i nie ma w niej luki. Nie wynika z tego, że U3 zawiera trzy obiekty albo że brak C3 nie ma znaczenia dla innego celu. Gdyby w U3 zadeklarowano wszystkie obiekty R, brak C3 oznaczałby niespełnienie tego warunku pełności. Należy więc zawsze wymienić zakres, względem którego formułujemy wniosek.

Uczestnik może dodatkowo zapisać zasadę: każda lokalna pozycja odsyła do odpowiedniej pozycji kartoteki, ale częstotliwość jej występowania w widokach nie jest właściwością samego eksponatu. Dwukrotne pokazanie C1 w dwóch różnych układach nie wytwarza dwóch nowych obiektów. Nie przesądzamy o rzeczywistym wykorzystaniu repozytorium lub preferencjach odbiorców.

## 🔑 Stacja 3

Wspólny obrys to dziewięć pól z listą A1, A2, A3; B1, B2, B3; C1, C2, C3. L1 zachowuje go i zaznacza P w A1, B2, C3. L2 zachowuje go i zaznacza Q w A3, B2, C1. Pole B2 jest wspólną lokalizacją dwóch oznaczeń. Nie wynika z tego identyczne znaczenie P i Q, bo definicje są odrębne. Ustalenie wspólnego obrysu nie wymaga przyjęcia wspólnej kategorii wnętrza. Przy każdym widoku należy zachować jego legendę; symbol P z L1 nie jest automatycznie wymienny z Q z L2.

L3 obejmuje B1–D3, czyli B1, B2, B3; C1, C2, C3; D1, D2, D3. Pokrycie wspólne względem pierwotnego obrysu to sześć pól B i C. A1–A3 należą tylko do pierwszego obrysu, D1–D3 tylko do L3. Wspólna całkowita liczba pól wynosząca dziewięć nie świadczy o identyczności obrysów. Uczestnik powinien zgłosić zmianę zakresu i nie traktować L3 jako drugiej kompletnej reprezentacji tego samego pierwotnego obrysu bez dodatkowego uzgodnienia Z. Nie jest to propozycja zmiany rzeczywistej mapy ani opracowania systemu współpracy.

## 🔑 Stacja 4

| Karta | Rdzeń | Kompletność pola lokalnego | Uwaga |
|---|---|---|---|
| A1 | zgodny | pełne M | N poza zakresem A |
| B1 | zgodny | pełne N | M poza zakresem B |
| A2 | rozbieżny | pełne M | M1 wstawiono zamiast V1 |
| B2 | zgodny | brak N | lokalny brak nie jest utratą R |

W A1 puste N nie jest błędem zgodnie z definicją zakresu formularza typu A. W B2 pole N jest wymagane, więc występuje brak lokalnej informacji. Zgodność rdzenia B2 pozostaje zachowana. W A2 lokalne M zawiera M1, ale identyczną wartość wstawiono do wspólnego pola wersja, w którym obowiązywała V1. Dlatego nie wolno uznać kompletności lokalnego pola za uzasadnienie zgodności rdzenia. W poprawionej notatce A2 pozostaje oznaczone jako rozbieżne lub w jawnej nowej wersji ćwiczenia można przywrócić V1, zaznaczając, że jest to korekta w modelu. Nie dopisujemy brakującego N do B2.

Zdanie podsumowujące: „Każda karta odpowiada za zachowanie wspólnych pól R; M jest wymagane w typie A, N w typie B, a lokalne pola nie zastępują wspólnej wersji.” To przyjęta tutaj specyfikacja, nie ogólna definicja standardu prawnego lub rzeczywistej wymiany danych. Nie ma informacji, jak jakikolwiek człowiek korzystałby z tych formularzy.

## 🔑 Stacja 5

W F1 wspólny zbiór węzłów A,B,C oraz relacje A–B i B–C zostały zachowane. Dodano lokalne p w węźle A. W F2 zachowano ten sam rdzeń i dodano lokalne q w B. F3 zachowuje nazwy trzech węzłów, ale nie zachowuje wspólnego zbioru relacji: brak B–C, dodano A–C. Wspólna etykieta nie wystarcza do rozpoznania wszystkich właściwości, które autor włączył do R.

W jawnej nowej wersji V2 R zawiera A,B,C oraz A–B, B–C, A–C. W F3 istnieją A–B i A–C, ale brak B–C; pozostaje jedna brakująca relacja. F3 nie staje się automatycznie zgodny z V2 tylko dlatego, że nowe połączenie A–C znalazło się w obydwu schematach. Tak samo fakt zachowania przez F1 i F2 wcześniejszego rdzenia nie wystarcza do zgodności z rozszerzonym V2, który ma dodatkowy wymóg. Należy stwierdzić, względem której wersji porównujemy każdy widok, i nie dopisywać automatycznie nowych relacji. 

Przykładowy raport F1 względem V1: R zachowany; L = p w A dopuszczalne; Z podana. F3 względem V1: R zmieniony, brak B–C i dodano A–C; pola lokalne nie zostały zaprojektowane w sposób zmieniający R; Z wyraźnie wymaga wcześniejszych dwóch połączeń. W obu przypadkach oceniamy formalną zgodność kart, nie działanie organizacji. Aby badać rzeczywistą rolę obiektu granicznego, potrzebny byłby szerszy opis praktyk, kontekstów i warunków współpracy, których ten model nie zawiera.

## 🧭 Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawna kontrola rdzeni X/Y i odróżnienie pól lokalnych od dwóch rozbieżności.
- **2 pkt:** dwa układy C oraz odrębność pełności zbioru i widoku częściowego.
- **2 pkt:** pokrywające się granice D, lokalne znaczenia P/Q i różnica obrysów L3.
- **2 pkt:** niezależna ocena R i kompletności L w czterech kartach E.
- **2 pkt:** zachowanie i utrata relacji F1–F3 w obu wersjach rdzenia.
- **2 pkt:** neutralny raport R/L/Z oraz jawne ograniczenie wniosków o współdziałaniu.

Punktacja służy wyłącznie wskazaniu elementów do samodzielnego powtórzenia. Nie jest oceną osób, kwalifikacji lub kursu. [12 pytań samosprawdzenia](1_8_praktyka_obiekt_graniczny_rdzen.gift) z feedbackiem oraz [H5P](../h5p/1_8_praktyka_obiekt_graniczny_rdzen.h5p) powtarzają rozróżnienia, zawierają alternatywę tekstową i nie wymagają oglądania animacji.
