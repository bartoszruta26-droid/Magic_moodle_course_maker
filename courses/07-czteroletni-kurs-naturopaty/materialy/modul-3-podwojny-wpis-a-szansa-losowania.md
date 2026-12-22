# Moduł 3. Jeden los z listy: czy każdy uczestnik ma jedną szansę?

**Cel:** przeliczysz szansę wylosowania osoby, gdy ta sama osoba ma dwa wpisy, i odróżnisz duplikat od zbieżnych inicjałów.

## Teoria

W prostym losowaniu jednego wiersza każdy wiersz ma tę samą szansę. Osoby mają równe szanse tylko wtedy, gdy ich liczby wierszy są równe. Duplikat może powstać po scaleniu dwóch list. Nie można go jednak usuwać na podstawie samych inicjałów czy podobnego nazwiska. Jeśli uprawnieni mają już wewnętrzne identyfikatory, służą one do rzetelnej kontroli powtórzeń bez ujawniania listy.

## Rozwiązany przykład

W fikcyjnej liście wierszami są K1, K2, K2 i K3. Przy jednym losowaniu K2 ma szansę **2/4**, a K1 i K3 po **1/4**. Po potwierdzeniu, że oba wpisy K2 opisują tę samą osobę, zostają trzy wiersze z szansą **1/3** dla każdej osoby.

## Zadanie

Po połączeniu rejestru porannego i wieczornego masz identyfikatory W1, W2, W2, W3, W4. W1 i W3 mają takie same inicjały, ale są różnymi uprawnionymi osobami. Oblicz szansę wybrania W2 i W3 z obecnej listy. Który wpis usuniesz i jaka będzie szansa po poprawce? Zaproponuj krótką notatkę o metodzie bez ujawniania listy.

## Odpowiedź i uzasadnienie

Obecnie W2 ma **2/5**, a W3 **1/5**. Usuń tylko potwierdzony drugi wpis W2. W1 i W3 zachowaj. Po poprawce cztery osoby mają po **1/4**. Notatka może brzmieć: „Przed losowaniem jednego zaproszenia sprawdzono uprawnienia i usunięto jeden potwierdzony duplikat według identyfikatora; nie łączono osób na podstawie inicjałów”. Zaproszenie nie jest równoznaczne ze zgodą na udział.

Źródło: [Statistics Canada, Quality Guidelines: kontrola ram doboru, w tym duplikatów](https://www.statcan.gc.ca/pub/12-539-x/4194542-eng.pdf#page=18). Identyfikatory są fikcyjne.
