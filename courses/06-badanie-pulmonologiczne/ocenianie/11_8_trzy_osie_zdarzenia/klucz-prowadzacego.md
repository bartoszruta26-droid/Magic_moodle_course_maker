# 11.8. Klucz prowadzącego: trzy osie raportu zdarzenia

> 🔒 Oddzielny klucz do zadania „Atlas”. Nie zawiera danych rzeczywistych ani instrukcji klasyfikacji klinicznej. Udostępniać po złożeniu pracy; prowadzący ocenia wyjaśnienia, nie tylko liczby.

## A–C. Rozwiązanie z kontrolą danych

Zakres R obejmuje E1, E2, E3, E4, E5 i E7. Mianownik zdarzeń to sześć. Kopia E1 pozostaje źródłem tego samego zdarzenia; E2 v1 jest historią zastąpioną jawnie v2; E6 należy do innego okresu. Nie deduplikujemy jedynie po identyczności wartości, ponieważ dwa różne zdarzenia mogą mieć takie same kategorie. Identyfikator i powiązanie wersji rozstrzygają w modelu. Żaden wiersz nie zawiera identyfikatora osoby, więc nie można obliczyć liczby osób ani częstości zdarzeń u osób.

| Zdarzenie R | S | P | C | Kompletne |
|---|---|---|---|---|
| E1 | A | Z | N | tak |
| E2 v2 | B | I | T | tak |
| E3 | BD | Z | N | nie |
| E4 | B | BD | BD | nie |
| E5 | A | I | T | tak |
| E7 v1 | A | Z | BD | nie |

Pokrycie S: 5/6 (brak E3). Pokrycie P: 5/6 (brak E4). Pokrycie C: 4/6 (brak E4 i E7). Kompletne rekordy: 3/6. Wypełnione pola: 14/18; mianownik stanowi iloczyn sześciu zdarzeń i trzech osi. Kategoria Z występuje u E1, E3, E7, zatem zarówno wskaźnik 3/6 w całym zbiorze R, jak 3/5 wśród rekordów o znanej wartości P są poprawne w swoich odrębnych zakresach. Nie oznaczają tego samego i nie są częstością klinicznej przyczyny ani ryzykiem w kohorcie ekspozycji. Pierwszy zachowuje brak jako część mianownika, drugi warunkuje na dostępności informacji.

Twierdzenie o niezbędnym S=B przy C=T obala E5 (S=A, C=T). Twierdzenie, że S=B pociąga P=Z, obala E2 (S=B, P=I). Twierdzenie o równoważności P=BD i P=I jest semantycznie fałszywe; karta E4 zawiera BD i nie pozwala określić P. Nie wnioskujemy przy tym, że jedna symboliczna kategoria jest klinicznie lepsza od innej. Model celowo nie definiuje kategorii przez rzeczywiste objawy.

Po aktualizacji E7 v2 istnieje nadal sześć zdarzeń. Pokrycie C to 5/6, kompletne rekordy 4/6, wypełnione pola 15/18. Pokrycia S i P nadal 5/6 i 5/6, a udział Z nadal 3/6 albo 3/5 zależnie od mianownika. Braki to S w E3 oraz P i C w E4. Zapisano wartość brakującą wcześniej; z tego nie wynika, że zmieniło się zdarzenie, jego intensywność, stan kliniczny czy skutek terapii. Zmieniła się kompletność dokumentacji. E7 v1 pozostaje zapisem historycznym.

## D–E. Wzorcowy przekaz i refleksja

„Zestaw fikcyjny Atlas obejmuje sześć odrębnych zdarzeń okresu R po deduplikacji i zastąpieniu E2 oraz E7 właściwymi wersjami. Cztery rekordy są kompletne na trzech niezależnych osiach. Brakuje S dla E3 oraz P i C dla E4, tj. trzy niewypełnione pola spośród osiemnastu. Kody nasilenia, formalnej powagi oraz przypisania pozostają niezależnymi danymi z kart; zestaw nie dokumentuje liczby osób ani ryzyka klinicznego. Proszę fikcyjnego autora o wyjaśnienie statusu P i C przy E4 oraz o wskazanie celu i wersji słownika dla zestawu”. Nie używamy zwrotu „cztery potwierdzone działania terapii”, gdyż cztery oznacza kompletność pól. Nie zmieniamy treści raportu, aby ułatwić obliczenia.

Odpowiedź E powinna wskazać, że cel CTCAE obejmuje spójność terminologii i stopniowania w badaniach, ale sama rejestracja i stopień nie dowodzą związku przyczynowego. Formalne kryterium powagi ma własną definicję. System nadzoru EMA i źródła URPL opisują zgłaszanie i ocenę podejrzeń dotyczących produktów. Zgłoszenie jest materiałem informacyjnym dla dalszej oceny, a nie gwarancją, że produkt wywołał zdarzenie. Licznik raportów może obejmować powiązane aktualizacje, nierówne prawdopodobieństwo zgłoszenia, brak populacji narażonej i zróżnicowane źródła. Nie wolno automatycznie porównywać ryzyka przy pomocy takich liczników. Zgłoszenie do systemu nadzoru nie jest interwencją ratunkową; w realnym zagrożeniu priorytet ma kompetentna pomoc. Materiał NCI wideo dotyczy analiz PRO, a nie bezpośredniego rozpoznania działania niepożądanego. Wystarcza powiązanie publicznych metadanych z rozróżnieniem raportu osoby od oceny specjalisty, bez twierdzenia o treści nieobejrzanych fragmentów.

## Rubryka (12 punktów)

Każde kryterium oceniaj w skali 0–2. Pełna odpowiedź uzasadniona otrzymuje 2, częściowa 1, niepoprawna lub brak odpowiedzi 0.

| Kryterium | 2 punkty | 1 punkt |
|---|---|---|
| Jednostka i zakres | poprawne sześć zdarzeń, wersje/kopia/okres i brak liczby osób | poprawny zbiór bez pełnego uzasadnienia |
| Pokrycie osi | 5/6, 5/6, 4/6 z właściwymi brakami | częściowo poprawne liczniki |
| Kompletność i mianownik Z | 3/6, 14/18, 3/6 i 3/5 z odrębnymi znaczeniami | większość liczb bez rozróżnienia |
| Niezależność kategorii | oba kontrprzykłady i brak BD nie równa się I | jeden poprawny kontrprzykład lub poprawny opis BD |
| Aktualizacja | 5/6, 4/6, 15/18; brak zmiany liczby zdarzeń i osi S/P | poprawna część rachunku |
| Notatka i krytyka źródeł | jasny zakres, dwa pytania, granice raportu i źródeł | poprawne główne rozróżnienie, brak jednego elementu |

Zaliczenie dydaktyczne pozostaje odrębne od wyniku testu GIFT. Jeżeli uczestnik proponuje samodzielne przypisywanie rzeczywistych stopni klinicznych, leczenie, odstawienie terapii, zgłoszenie syntetycznego zdarzenia jako rzeczywistego lub ujawnienie danych, zatrzymaj ćwiczenie i wymagaj korekty niezależnie od punktacji. Nie wywodź uprawnień zawodowych z oceny. Nie dokonano importu ani testu Moodle na żywym systemie.
