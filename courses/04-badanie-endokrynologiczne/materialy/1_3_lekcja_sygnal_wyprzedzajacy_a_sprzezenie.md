# 1.3. Lekcja: sygnał wyprzedzający a sprzężenie zwrotne

**Cel:** w papierowym schemacie regulacji rozpoznasz, który sygnał uruchamia reakcję, i odróżnisz reakcję wyprzedzającą od korekty zależnej od odczytu.

## Teoria

W regulacji wyprzedzającej reakcję uruchamia wskazówka zapowiadająca zmianę. W sprzężeniu zwrotnym działanie zależy od informacji o stanie wielkości regulowanej. W prostym ujemnym sprzężeniu korekta przeciwdziała wykrytemu odchyleniu. Obie drogi mogą działać w jednym układzie. Sama kolejność „reakcja wystąpiła najpierw” nie pokazuje, z którego sygnału układ skorzystał: wcześniejszy odczyt mógł nie zostać zapisany. Dlatego na schemacie narysuj strzałkę od źródła, które rzeczywiście uruchamia reakcję.

## Przykład rozwiązany

W fikcyjnym modelu regulator włącza niebieską lampkę po otrzymaniu znacznika „za chwilę dojdą kostki”, zanim zmieni się ich liczba na stole. To droga **wyprzedzająca**. Czerwoną lampkę zapala tylko wtedy, gdy czujnik zgłosi nadmiar kostek; lampka uruchamia odłożenie części z nich, czyli **korektę ujemnego sprzężenia zwrotnego**. Gdy zapowiedziane kostki nie dojdą, niebieska nadal może się włączyć, a czerwona nie musi.

## Ćwiczenie samodzielne

Rozpatrz trzy osobne plansze:
- **A:** lampka zapaliła się po sygnale planowanej dostawy. Odczyt licznika w chwili włączenia nie zmienił się, a strzałka od zapowiedzi prowadzi bezpośrednio do lampki.
- **B:** lampka zapaliła się dopiero po odczycie wskazującym nadmiar. Strzałka od czujnika uruchamia odłożenie części kostek.
- **C:** zapisano tylko godzinę włączenia lampki i późniejszy odczyt nadmiaru. Nie zapisano wejścia sterującego.

1. Nazwij drogę w A i B i wskaż, co ją uruchomiło.
2. Czy można tak samo sklasyfikować C? Podaj informację, która pomogłaby to zrobić.

## Odpowiedź i uzasadnienie

1. **A: wyprzedzanie**, bo regułę uruchomiła zapowiedź, nie zmiana odczytu. **B: ujemne sprzężenie zwrotne**, bo wykryty nadmiar uruchamia działanie przeciwne do odchylenia.
2. **Nie.** Ostatni pomiar wypada później, ale nie znamy wejścia lampki. Potrzebny jest opis reguły lub zapis źródła sygnału przy włączeniu, nie tylko dwa znaczniki czasu.

Kostki są modelem dydaktycznym dróg sygnału, nie modelem konkretnej osi hormonalnej osoby badanej.

- [Program kursu: rozdział 1.3](../course.md#13-mechanizmy-regulacji-hormonalnej)
- [Modell i współautorzy: regulacja wyprzedzająca i sprzężenie zwrotne w fizjologii](https://pmc.ncbi.nlm.nih.gov/articles/PMC4669363/)
