# 1.4. Wiadomo, że jedną parę wykluczono, ale nie wiadomo którą

Papierowy model czasu, bez zastosowania klinicznego. Odczyt znacznika to 60 s, a granicy 62 s. Do każdego dodajemy resztę −1, 0 albo +1 s. Wspólna poprawka już się skróciła. Audyt potwierdza, że odrzucono dokładnie jedną z dwóch skrajnych par, lecz nie wskazuje której. Równość zaliczamy do późniejszego okna.

| Możliwa wersja audytu | Różnica znacznik minus granica |
| --- | --- |
| Wykluczono parę (+1, −1). | −4, −3, −2 lub −1 s. |
| Wykluczono parę (−1, +1). | −3, −2, −1 lub 0 s. |

**Zadanie:** czy przy nierozstrzygniętej wersji audytu można wykluczyć 0 s? Czy wartości −3, −2 i −1 s są jedynymi możliwymi?

**Klucz:** nie. To wartości dopuszczalne w obu wersjach, ale w rzeczywistości obowiązuje jedna z dwóch wersji. Trzeba zachować także −4 s z pierwszej wersji oraz 0 s z drugiej. Nie można potwierdzić, że znacznik był ściśle wcześniejszy; można potwierdzić, że nie był późniejszy od granicy. Wykluczenie obu skrajnych par odpowiadałoby silniejszej informacji, której tu nie ma.

Zobacz też: [Wykluczenie jednej pary a zmiana granic](1_4_wykluczenie_jednej_pary_a_granice.md).
