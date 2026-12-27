# 1.5. Klucz samodzielny — błąd klasyczny i model Berksona

Materiał samodzielny, nieoceniany, bez progu. Rozwiązania dotyczą wyłącznie jawnych tabel fikcyjnych wartości. Nie mają zastosowania do rzeczywistych urządzeń, pomiarów, wyników, osób lub procedur medycznych. Nie wyznaczamy estymatorów ani korekcji błędów.

## 🔑 Stacja 1

| ID | E = X − B | F = B − X |
|---|---:|---:|
| C1 | −2 | 2 |
| C2 | 0 | 0 |
| C3 | 2 | −2 |
| C4 | −2 | 2 |
| C5 | 0 | 0 |
| C6 | 2 | −2 |

Grupa B = 8 zawiera C1, C2, C3, a grupa B = 12 zawiera C4, C5, C6. W obydwu E przyjmuje wartości −2, 0, 2 po jednym razie. Każda wartość ma równą częstość 1/3, a średnia warunkowa E wynosi zero. Rozkłady warunkowe E w obu grupach B są identyczne, zatem spełniony jest silniejszy warunek naszego zamkniętego modelu typu klasycznego.

| X | Karty | F | Średnia F |
|---:|---|---|---:|
| 6 | C1 | 2 | 2 |
| 8 | C2 | 0 | 0 |
| 10 | C3 C4 | −2, 2 | 0 |
| 12 | C5 | 0 | 0 |
| 14 | C6 | −2 | −2 |

Przy X = 10 mamy dwie karty z różnymi bazami 8 i 12, a średnia F jest równa zero. Natomiast w grupach X = 6 i 14 średnia warunkowa nie jest zerowa. Również rozkłady F w grupach X nie są identyczne: część ma jedną możliwą wartość, część dwie. Pełne średnie E i F są zerowe, ponieważ pełna suma każdej kolumny różnic wynosi zero. To ogólna równość pełnych sum, nie gwarancja każdego warunku. Przykładowy poprawny raport: „W grupach według B rozkład E jest taki sam; w grupach według X rozkłady F różnią się, a na krańcach niezerowe są także średnie warunkowe.” Podaj jawnie, że są to własności dokładnie sześciu kart.

## 🔑 Stacja 2

| ID | E | F |
|---|---:|---:|
| D1 | 2 | −2 |
| D2 | 0 | 0 |
| D3 | −2 | 2 |
| D4 | 2 | −2 |
| D5 | 0 | 0 |
| D6 | −2 | 2 |

Grupy X = 8 i X = 12 mają po trzy karty, odchylenia F −2, 0, 2 z częstością po 1/3 i średnią zero. Według naszej konstrukcji dyskretnej rozkład F w każdej grupie X jest identyczny. Jest to własność modelu typu Berksona w pełnym katalogu. Zobacz, że D1 i D3 mają B odpowiednio 6 i 10, a przypisana etykieta X = 8 jest wspólna.

| B | Karty | E | Średnia E |
|---:|---|---|---:|
| 6 | D1 | 2 | 2 |
| 8 | D2 | 0 | 0 |
| 10 | D3 D4 | −2, 2 | 0 |
| 12 | D5 | 0 | 0 |
| 14 | D6 | −2 | −2 |

W grupach B = 6 i B = 14 średnia E nie jest zerowa. Równość rozkładów E po B także nie zachodzi. W obu katalogach C i D wartości bezwzględnych odchyleń to cztery dwójki i dwa zera; pełne średnie E i F wynoszą zero. Typ własności warunkowej różni się zależnie od kierunku. Nie można zatem wnioskować o niej na podstawie równości łącznego zestawu różnic. Warto przy tym podać konkretny kontrprzykład: w C dla B = 8 rozkład E składa się z trzech wartości, natomiast w D przy B = 8 jedynie z zera i przy B = 6 z dwójki. Zwróć uwagę, że samo porównanie średnich obu pełnych tabel niczego w tym zakresie nie rozstrzyga.

## 🔑 Stacja 3

W E dla B = 5 odchylenia E = −1, 1, średnia zero. Dla B = 15 E = −3, 3, średnia zero. Rozkłady w grupach, liczone na podstawie dwóch równoważnych kart, są następujące.

| E | Częstość przy B = 5 | Częstość przy B = 15 |
|---:|---:|---:|
| −3 | 0 | 1/2 |
| −1 | 1/2 | 0 |
| 1 | 1/2 | 0 |
| 3 | 0 | 1/2 |

Zgodnie z pełną definicją niezależności odchylenia i grupy rozkłady musiałyby być jednakowe. Nie są, dlatego nie wykazaliśmy niezależności E od B. Warunek zerowej średniej E w każdej grupie B jest natomiast spełniony. Można to nazwać słabszą własnością warunkową. Jeżeli przyjęlibyśmy bardziej rozbudowany model, dopuszczający różną wariancję odchylenia w zależności od bazy, konieczne byłoby oddzielne jawne założenie o takim modelu. Nie przedstawiamy żadnej korekcji lub propozycji zastosowania do rzeczywistych danych.

W F dla X = 5 mamy F = −1, 1, średnia zero; dla X = 15 mamy F = −3, 3, średnia zero. Tabela rozkładów ma analogiczne wartości i częstości, lecz kolumny grupowania oznaczają teraz X = 5 i X = 15. Osiągnięcie średniej zerowej nie wystarcza do równości rozkładów F w grupach X. Oba przykłady spełniają słabszą własność w odpowiednim kierunku; oba nie spełniają silniejszej własności. Zamiast „błąd jest zerowy” poprawny opis brzmi: „Średnia odchylenia w każdej z dwóch grup jest zerowa, lecz odchylenia jednostkowe nie są zerowe i mają różne rozkłady warunkowe.” Nie wnioskujemy z samego średniego zera o dokładności lub jakości rzeczywistej informacji.

## 🔑 Stacja 4

G: we wszystkich trzech kartach E = F = 0. Każda grupa B oraz X ma jeden element o odchyleniu zero, z pełną wagą 1. Rozkłady w każdym kierunku są jednakowe i średnie zerowe. Obie formalne własności zachodzą jednocześnie w tym skrajnym przypadku braku odchylenia. To dowodzi, że podział modeli nie musi być identyfikowalny na podstawie samych par wartości. Nie ustalamy, jak powstały etykiety, czy były w ogóle zapisywane z bazy, czy przypisywano je grupie. Brak takiej dodatkowej informacji pozostawia proces nierozstrzygnięty.

H: dla B = 10 mamy E = −1, 1 oraz średnią zero i rozkład 1/2, 1/2. Po przyjęciu jawnego nagłówka jako zapowiedzi drugiej grupy nie mamy żadnych obserwacji dla B = 20. Nie obliczamy średniej z pustej listy. Nie możemy też porównać rozkładów obu grup, bo drugi nie został określony. H2 po dopisaniu dwóch par podaje E = −1, 1 przy B = 20, czyli średnią zero i analogiczny rozkład. W tej nowej wersji można porównać obie grupy. W notatce zachowujemy informację, że poprzednia wersja nie miała danych o drugiej grupie, zamiast przepisywać dawny brak jako potwierdzone zero. Nie twierdzimy, że nowa wersja dotyczy rzeczywistego miernika.

## 🔑 Stacja 5

W J przy B = 10 odchylenia E mają wartości −2, 2; przy B = 12 także −2, 2. Rozkłady identyczne, średnie zero. Przy X = 8, 12, 10, 14 powstają cztery jednoelementowe grupy F odpowiednio 2, −2, 2, −2. Żadna z tych średnich warunkowych nie jest zerowa. Tabela spełnia zatem własność klasycznego kierunku, a nie analogiczny warunek w kierunku Berksona. Drugi nagłówek nie zmienia tych faktów.

Przykładowy raport: „Dla obu ustalonych B zapis X = B + E daje odchylenia −2 i 2 o równych wagach. Przekształcenie B = X − E zachowuje algebraiczną równość, lecz po grupowaniu według X średnie −E nie zerują się w każdej grupie. Wynik dotyczy tylko fikcyjnego katalogu; nie pozwala interpretować rzeczywistego błędu ani wyników zdrowotnych.” Strzałka między B i E lub X i F oznacza wybór warunku grupowania, nie strzałkę przyczyny. Nie określono rzeczywistego procesu generowania danych.

## 🧭 Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawna tabela E/F i grupowanie C według B.
- **2 pkt:** prawidłowe grupowanie C według X i rozróżnienie średniej pełnej od warunkowych.
- **2 pkt:** prawidłowe grupy i listy w D oraz konkretne porównanie z C.
- **2 pkt:** rozróżnienie zerowej średniej od identyczności rozkładów warunkowych w E/F.
- **2 pkt:** wspólna własność G i zachowanie N przy brakującej grupie H przed H2.
- **2 pkt:** poprawna analiza J i raport rozdzielający algebrę, kierunek warunkowania i brak danych medycznych.

Nie stosuj punktów do oceny ludzi, kwalifikacji ani kompetencji klinicznych. Są wyłącznie informacją, które zadania warto przeczytać ponownie. [12 pytań samosprawdzenia](1_5_praktyka_klasyczny_berkson.gift) z informacją zwrotną oraz [H5P](../h5p/1_5_praktyka_klasyczny_berkson.h5p) powtarzają rozróżnienia, bez konieczności oglądania animacji.
