# Moduł 34. Brak identyfikatora a rzeczywisty klucz 0

**Cel:** rozpoznasz, jak zastąpienie nieznanego klucza zerem może wytworzyć pozorne pary pomiarów i zmienić obliczenia. To ćwiczenie na papierowych próbach, bez danych pacjentów.

## Teoria

Nieznana etykieta nie jest konkretnym identyfikatorem. W PostgreSQL porównanie zwykłym operatorem równości z NULL nie daje prawdy. Predykat IS NOT DISTINCT FROM traktuje dwa NULL jako nieróżniące się, ale taka reguła techniczna nie potwierdza wspólnej tożsamości próbki. Rzeczywiste zero może być dopuszczalną, odrębną etykietą w schemacie, który tak definiuje identyfikatory. Przed obliczeniem różnic trzeba potwierdzić pary.

## Przykład

Pierwszy arkusz ma klucz 0 i odczyt 4 oraz próbę bez klucza z odczytem 6. Drugi arkusz ma wyłącznie klucz 0 i odczyt 9. Przy zadanej unikatowości kluczy potwierdzona różnica wynosi 9−4=5. Zastąpienie braku zerem tworzy drugą, pozorną różnicę 9−6=3. Średnia 4 z obu różnic nie opisuje potwierdzonych par.

## Ćwiczenie samodzielne

Schemat dopuszcza klucz 0. Identyfikatory podane jako liczby zostały zweryfikowane, wiersze z brakiem klucza nie mają innego dowodu dopasowania.

| Pierwszy odczyt: klucz | Wartość j.u. | Drugi odczyt: klucz | Wartość j.u. |
|---|---:|---|---:|
| 0 | 5 | 0 | 7 |
| 1 | 9 | 1 | 8 |
| NULL (nieznany) | 3 | NULL (nieznany) | 10 |

1. Ustal potwierdzone pary i ich różnice drugi minus pierwszy. Oblicz średnią różnic.
2. Ile wierszy zwróci mechaniczna reguła dopasowania IS NOT DISTINCT FROM, która uzna też dwa NULL za zgodne? Jaka byłaby średnia różnic?
3. Co się stanie, jeżeli oba nieznane klucze zastąpimy zerem i połączymy wszystkie równające się klucze? Wypisz wszystkie różnice i ich średnią.
4. Napisz krótkie podsumowanie, odróżniając brak klucza od rzeczywistego klucza 0.

## Odpowiedź i uzasadnienie

1. Dwie pary: 0: 7−5=2; 1: 8−9=−1. Średnia (2−1)/2=0,5 j.u.
2. Trzy wiersze, dołącza pozorna para 10−3=7. Średnia (2−1+7)/3=8/3≈2,67. Zgodność dwóch znaczników NULL nie potwierdza, że odczyty są powiązane.
3. Dwa klucze 0 po każdej stronie dają cztery dopasowania (2, 5, 4, 7); klucz 1 daje −1. Pięć wierszy, średnia (2+5+4+7−1)/5=17/5=3,4. Powstały wiersze techniczne, nie nowe pomiary.
4. Przykład raportu: „Dwie pary mają zweryfikowane identyfikatory; dwa wiersze bez klucza pozostają niesparowane. Klucz 0 jest poprawnym identyfikatorem, a średnia 0,5 dotyczy tylko dwóch potwierdzonych par”.

Źródło techniczne: [PostgreSQL 17 – Comparison Functions and Operators](https://www.postgresql.org/docs/17/functions-comparison.html). Przykłady to fikcyjna arytmetyka i kontrola jakości danych, nie instrukcja pracy z rzeczywistą dokumentacją medyczną.
