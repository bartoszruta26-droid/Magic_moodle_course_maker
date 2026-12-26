# 1.5 | Klucz formujący — ranking i remisy

Ten materiał służy wyłącznie samodzielnemu sprawdzeniu rozwiązania [warsztatu](1_5_praktyka_ranking_i_remisy.md). Nie wystawia ocen i nie dotyczy rzeczywistych badań. Wszystkie X/Y oznaczają klasy papierowych kart. Gdy w zadaniu konstruujesz inny hipotetyczny wariant, porównaj jego zgodność z założeniami, nie tylko konkretne cyfry wzorca.

## A. Zliczanie par różnoklasowych

| | Y1:1 | Y2:4 | Y3:6 | Suma |
|---|---:|---:|---:|---:|
| X1:2 | 1 | 0 | 0 | 1 |
| X2:4 | 1 | 1/2 | 0 | 1,5 |
| X3:4 | 1 | 1/2 | 0 | 1,5 |
| X4:8 | 1 | 1 | 1 | 3 |

**A1–A2.** Cztery karty X i trzy Y dają dwanaście par. Macierz zawiera sześć jedynek, dwa remisy i cztery zera. Sprawdzenie 6+2+4=12 potwierdza pełne pokrycie. Dwa identyczne wyniki X2 oraz X3 odnoszą się do dwóch różnych kart zdefiniowanych w zadaniu. Nie wolno ich łączyć na podstawie samej liczby. Gdyby oba wiersze dotyczyły kopii tego samego obiektu, sytuacja byłaby inna i trzeba byłoby to ustalić na podstawie identyfikatorów oraz pochodzenia.

**A3.** Suma punktów to 6+2/2=7. Średnia rankingowa wynosi 7/12, około 0,5833. Siedem kart nie jest zbiorem, po którym uśredniamy punkty. Punkty uzyskuje każda z dwunastu par. Dzielenie przez siedem dałoby wynik 1, co sugerowałoby maksymalny wynik, chociaż istnieją cztery pary niezgodne i dwie remisowe. To błąd zakresu mianownika; nie chodzi o niewłaściwe zaokrąglenie.

**A4.** Po odwróceniu kierunku zgodność Y > X otrzyma cztery pary, niezgodność sześć, remisy nadal dwa. Nowa suma to 4+2/2=5, średnia 5/12. Stary i nowy wynik sumują się do jedności. Każda para ściśle większa w jednym kierunku jest ściśle mniejsza w drugim; remis daje pół w obu konwencjach. Nie należy porównywać dwóch wyników bez sprawdzenia, który kierunek uznano za zgodny.

**A5.** Karty X2, X3 i Y2 mają wszystkie liczbę 4, więc każda odpowiednia para X/Y musi dać remis. Możemy uporządkować równą grupę w różny sposób wizualnie, ale przypisanie priorytetu jednej etykiecie w tej grupie zmieniłoby zadaną regułę, nie wartość punktacji ustalonej w zadaniu. Pół punktu za remis jest jawnie określoną konwencją. W porównaniu różnych źródeł warto zapisać tę regułę, nie domyślać się jej na podstawie końcowej liczby.

**A6.** Przykładowy opis: „Katalog P zawiera cztery różne X i trzy Y. Dwanaście porównań daje sześć zgodnych, dwa remisowe, cztery niezgodne, średnią 7/12. Karty współdzielą się pomiędzy parami i wynik dotyczy wyłącznie tej kolekcji”. Nie wnioskujemy, że sześć pojedynczych kart zostało poprawnie rozpoznanych. Jednostką punktacji jest para, nie karta.

## B. Monotoniczność i utrata rozróżnienia

| | Y1:2 | Y2:5 | Y3:7 |
|---|---:|---:|---:|
| X1:3 | 1 | 0 | 0 |
| X2:5 | 1 | 1/2 | 0 |
| X3:8 | 1 | 1 | 1 |

**B1.** Jest pięć par zgodnych, jeden remis, trzy niezgodne. Suma punktów 5,5 i średnia 5,5/9=11/18. Warto zachować całą macierz, żeby później można było wskazać konkretne zmienione komórki.

**B2.** U nadaje X wartości 7,11,17, Y wartości 5,11,15. Każdą komórkę można sprawdzić: np. X1/Y1 wcześniej 3>2, teraz 7>5; X2/Y2 wcześniej 5=5, teraz 11=11; X2/Y3 wcześniej 5<7, teraz 11<15. Z punktu widzenia porządku wszystkie dziewięć par pozostaje niezmienionych, a nowe liczby nie są stare. Ściśle rosnąca reguła zachowuje relacje, niekoniecznie odstępy. Zauważmy, że zmiana skali musi być identyczna dla obu klas. Gdyby jednej klasie dodać inną liczbę, nie byłoby tej gwarancji.

**B3.** Stara różnica X1−Y1 wynosi 1, nowa 2. Punktacja wspólnej pary zawsze 1. Ten przykład wystarcza do wykazania, że zgodność rankingu nie opisuje wielkości różnic liczbowych. Aby twierdzić, że wartość ma poprawny sens ilościowy, trzeba znać definicję skali i odpowiednią podstawę odniesienia; sama kolejność nie wystarcza. Nie wyciągamy z tego przykładu wniosków o jakiejkolwiek wielkości mierzonej klinicznie.

**B4–B5.** Po V karty X mają kategorie A,B,C; Y również A,B,C. Macierz:

| | Y1:A | Y2:B | Y3:C |
|---|---:|---:|---:|
| X1:A | 1/2 | 0 | 0 |
| X2:B | 1 | 1/2 | 0 |
| X3:C | 1 | 1 | 1/2 |

Zgodne wcześniej pary X1/Y1 i X3/Y3 stały się remisami. Nie powstały nowe pary ściśle niezgodne, ponieważ grupowanie zachowało porządek kategorii. Wynik to trzy zgodne, trzy remisowe i trzy niezgodne, suma 4,5, średnia 1/2. Tym razem grupowanie obniżyło wynik, ponieważ zamieniło dwie jedynki w połówki. W innym zbiorze, gdyby zamieniło zero w połówkę, wynik mógłby wzrosnąć. Można to zobaczyć na dwóch kartach: X ma 2, Y 3, przed grupowaniem wynik 0, po połączeniu obu w A wynik 1/2. Nie oznacza to, że poprawiono źródłową liczbę. Zmieniono tylko przedstawienie.

**B6.** Dobra odpowiedź: „Wynik rankingowy opisuje porządek między dwiema klasami w danym zbiorze. Brakuje informacji o zgodności wartości z przyjętą skalą oraz o ich różnicach liczbowych wobec określonej podstawy odniesienia. Identyczny ranking może wystąpić przy wielu różnych skalach”. Odpowiedź nie powinna proponować zastosowania tej miary jako progu dla pojedynczej karty lub rzeczywistej decyzji.

## C. Skład kolekcji

| Blok porównań | Liczba par | Zgodne | Średnia |
|---|---:|---:|---:|
| X/U z Y/U | 4 | 4 | 1 |
| X/U z Y/V | 4 | 4 | 1 |
| X/V z Y/U | 4 | 4 | 1 |
| X/V z Y/V | 4 | 0 | 0 |
| Razem | 16 | 12 | 3/4 |

**C1.** W U obie X (8,9) są większe niż obie Y (1,2), wszystkie cztery pary są zgodne. W V obie X (3,4) są mniejsze niż obie Y (5,6), wszystkie cztery niezgodne. Nie ma remisów. U oraz V mają identyczne liczebności, ale ich wyniki są skrajnie różne w tym sztucznym modelu. Nie wolno zamienić opisania tej różnicy w twierdzenie o jakiejkolwiek rzeczywistej grupie ludzi.

**C2–C3.** Po połączeniu mamy szesnaście par. Dwa krzyżowe bloki zawierają osiem nowych porównań, wszystkie zgodne. Te porównania nie należały ani do oddzielnego wyniku U, ani do oddzielnego V, ponieważ zestawiają karty różnych rodzin. Średnia dwóch wyników wewnątrz grup to (1+0)/2=1/2, inna niż 12/16=3/4 po połączeniu. Nawet przy równych liczebnościach grup te dwa pytania nie muszą mieć tej samej odpowiedzi. Porównanie rodzin wewnętrznie i porównanie całej kolekcji par to nieidentyczne zbiory par.

**C4.** W R2 pozostają dwie X (8,9) i cztery Y (1,2,5,6). Wszystkie osiem par jest zgodnych, średnia 1. Nie zmieniono reguły przypisywania liczb. Zmieniono zestaw kart, usuwając X z grupy V. Wynik opisuje uboższą kolekcję; nie dowodzi poprawy porządkującej reguły. Dodatkowo brak X/V oznacza, że nie można już w tej podgrupie wyznaczyć jej własnego wyniku, nawet jeśli Y/V nadal są dostępne.

**C5–C6.** Rzetelny raport: U 2X i 2Y, 4 pary, 1; V 2X i 2Y, 4 pary, 0; R 4X i 4Y, 16 par, 3/4; R2 2X i 4Y po wyłączeniu dwóch X/V, 8 par, 1. Nie ukrywamy kryterium ani zakresu wyłączenia. To także wystarczający kontrprzykład dla twierdzenia o identyczności średnich wewnętrznych i połączonej: 1/2 różni się od 3/4. Wyjaśnienie nie polega na stwierdzeniu „średnia jest błędna”. Obie są prawidłowe przy swoich odrębnych definicjach par.

## D. Skończone możliwości i duplikat

| | Y1:2 | Y2:5 |
|---|---:|---:|
| X1:7 | 1 | 1 |
| X2:3 | 1 | 0 |
| X3:? | ? | ? |

**D1–D2.** Znane są dwie X oraz dwie Y, cztery możliwe do oceny pary. W całym planowanym zbiorze jest sześć par, w tym dwie z nieznanym X3. Obecna suma punktów wynosi 3 i średnia 3/4, ale dotyczy tylko czterech znanych par. Nie wiadomo, jaką punktację przyniosą porównania brakującego wiersza. Wstawienie zera w nieznane komórki byłoby konkretnym wyborem modelowym, nie stwierdzeniem faktu.

**D3.** Jeśli X3 ma 1, przegra z obiema Y, daje 0. Jeśli ma 8, wygrywa obie, daje 2. Obie liczby są dopuszczalne w regule gry. Suma całej macierzy może być od 3 do 5, średnia od 1/2 do 5/6. To zakres możliwości przy znanym ograniczeniu. Nie jest to przedział ufności ani twierdzenie o prawdopodobieństwie, że rzeczywisty wynik będzie w określonym miejscu przedziału. W grze wartości pomiędzy skrajnościami są dyskretne i zależą od dopuszczalnych punktacji.

**D4.** Gdy X3 hipotetycznie ma 5, uzyskuje jeden punkt w parze z Y1 i pół w remisie z Y2. Suma 4,5, pełna średnia warunkowa 4,5/6=3/4. Wartość liczbowa przypadkowo pokrywa się ze średnią znanych par, lecz jej podstawa jest inna: 3/4 pochodzi z czterech porównań, 4,5/6 z czterech znanych i dwóch założonych. Równość tych liczb nie dowodzi, że uzupełnienie jest prawidłowe.

**D5.** Kopia X1 dodaje dwa punkty i dwa wierszowe porównania do naiwnego zestawienia. Suma 5, liczba komórek 6, średnia 5/6. Istnieją nadal dwie różne znane X; kopia nadała jednej z nich większą wagę w rachunku, nie utworzyła nowego niezależnego obiektu. Nie jest to taki sam katalog jak w D3 z rzeczywiście trzecim, lecz nieznanym X3. To ważne rozróżnienie między brakującą informacją o osobnym obiekcie a powieleniem informacji o obiekcie już znanym.

**D6.** „W S planowano sześć par, obecnie cztery mają obie liczby i dają wynik 3/4. Przy dozwolonych liczbach od 1 do 8 pełna średnia może wynosić od 1/2 do 5/6; nie ustalono brakującego wiersza. Kopia X1 w innym slajdzie nie poszerza zbioru różniących się obiektów”. Opis wskazuje granice, nie przedstawia hipotetycznej wartości jako zaobserwowanej.

## 🧭 Samoocena bez punktów

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Macierz par | Liczę wszystkie różnoklasowe pary raz | Mylę pary z kartami | A1–A4 |
| Skala i remisy | Wykazuję zachowanie lub utratę porządku | Nie umiem wskazać zmienionej pary | B2–B5 |
| Skład zbioru | Rozróżniam pary wewnętrzne i krzyżowe | Porównuję liczby bez zakresu | C1–C6 |
| Brak i kopia | Obliczam granice modelu i odróżniam powielenie | Wstawiam nieznaną liczbę jako fakt | D1–D6 |

Nie sumuj kategorii samooceny. Wybierz trudniejszą stację i utwórz nową małą kolekcję. Zmierz ponownie porządek przez macierz par i dopiero potem przeczytaj własną adnotację o zakresie. Utrwalaj interpretację statystycznego opisu, nie zasady decyzji medycznej.
