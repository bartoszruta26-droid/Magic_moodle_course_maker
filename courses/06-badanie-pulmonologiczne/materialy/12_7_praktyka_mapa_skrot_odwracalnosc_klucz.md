# 🔑 12.7 — Klucz i samoinformacja: Mapa odwracalna, skrót i utracona informacja

Niniejszy klucz jest materiałem formującym, nieocenianym; nie stanowi formalnej weryfikacji kwalifikacji ani progu zaliczenia. Przeznaczony jest do użycia po wykonaniu [pracowni](12_7_praktyka_mapa_skrot_odwracalnosc.md) na papierze. Każdy model jest fikcyjny i ma zamknięty alfabet znaków. Nie wolno przenosić zapisów na dane zdrowotne, obrazy, urządzenia, czynności medyczne ani interpretować ich jako instrukcji zabezpieczenia danych.

## 1. Dwie legendy dla jednej kartki

Dla L1 odtworzony ciąg to A B B A. Dla L2 to B A A B. W obu przypadkach odtworzenie jest jednoznaczne, gdy wiadomo, która z legend została użyta. Nie ma sprzeczności między tymi zdaniami. Jedno dotyczy mapy ze znaną legendą, drugie mówi o naszym braku informacji co do wyboru legendy. Z perspektywy osoby, która patrzy wyłącznie na kartkę X Y Y X, obie rekonstrukcje pozostają możliwe.

Przykładowy wpis do katalogu: „Widoczna jest sekwencja X Y Y X. Przy L1 odpowiada jej A B B A, a przy L2 B A A B; nie potwierdzono zastosowanej legendy”. Po dołączeniu karty potwierdzającej L2 można wpisać B A A B, nie zmieniając odczytu pośredniego. Dla X X Y wynik z L1 to A A B, z L2 B B A. Długość jest w obu sytuacjach równa trzem, pierwszy znak jest jednak odmienny. Nie wolno mówić, że nie wiemy niczego. Wiemy o długości i strukturze powtórzeń, lecz nie mamy jednej ustalonej etykiety źródłowej.

**Informacja zwrotna:** jeśli wskazałeś tylko jedno rozwiązanie bez zaznaczenia legendy, wróć do dwóch wierszy tabeli. Sformułuj warunkowe odpowiedzi, zamiast sztucznie wybierać bardziej prawdopodobną literę. Gdy zapisałeś obie poprawne rekonstrukcje, ale ogłosiłeś, że M nie może być odwrócone nawet po ustaleniu L, popraw zakres zdania. Niepewność wyboru legendy różni się od nieodwracalności określonej mapy.

## 2. Grupowanie powtórzeń

| Kartka | G | Liczba par |
|---|---|---:|
| P | 3A 2B 1C | 3 |
| Q | 1A 1B 1A 1B 1A 1B | 6 |
| R | 6C | 1 |
| S | 2A 1C 2A 1C | 4 |
| T | 1B 2C 1B 2C | 4 |

Każdy oryginał ma sześć elementów. P ma trzy pary, Q sześć, R jedną. Można je wszystkie odzyskać, przy założeniu poprawnego zapisu każdej pary i zachowania porządku par. Liczba pól zależy od występowania sąsiadujących powtórzeń, a nie od samej długości kartki. Liczba pól nie jest jeszcze długością zapisu mierzoną znakami; para zawiera przynajmniej liczbę i etykietę. W modelu porównujemy dokładnie zdefiniowaną wielkość, a nie rozmiar rzeczywistych plików.

Z 2B 1C 3A odzyskujemy B B C A A A. Po usunięciu etykiet zachowujemy ciąg długości grup; dla P jest to 3, 2, 1. Liczba symboli źródłowych pozostaje możliwa do obliczenia jako 3 + 2 + 1 = 6. Nie odtworzymy jednak symboli. Kartki A A A B B C oraz C C C A A B otrzymają taki sam ciąg liczb. To konkretna utrata rozróżnienia, a nie przypuszczenie wynikające z długości zapisu.

Również suma wystąpień poszczególnych symboli nie identyfikuje kolejności. Kartki A A B B A B oraz A B A B A B mają po trzy A i trzy B, ale inne rozmieszczenie grup. Po pierwszej zmianie formy G umożliwia odtworzenie obu kartek; po zastąpieniu G samą liczebnością już nie.

**Informacja zwrotna:** jeśli popełniłeś błąd w S, zaznacz kreską granicę pomiędzy C i kolejnym A. Reguła dotyczy sąsiedztwa, nie globalnej sumy. Jeśli uznałeś Q za nieodwracalną, ponieważ jest długim zapisem, spróbuj rozwinąć kolejno jej sześć par. Odkryjesz, że długość przedstawienia i odwracalność nie są tym samym. Zapis przydługi może być równie jednoznaczny jak zwięzły.

## 3. Skrót o wybranym celu

| Kartka | M3 |
|---|---|
| D1 | (2,4) |
| D2 | (2,4) |
| D3 | (2,4) |
| D4 | (0,4) |
| D5 | (4,4) |

Dla wyniku (2,4) wiadomo, że dwa znaki są A, a dwa nie są A. Nie wiadomo, czy występuje B, ponieważ D3 nie ma B, natomiast D1 i D2 mają po jednym B. Sąsiedztwo A nie jest ustalone: D1 ma dwa sąsiadujące A, D2 i D3 nie. Pierwszy znak również nie jest ustalony: D1 zaczyna się od A, D3 od C. Rozróżnienie konkretnej sekwencji od rodziny możliwych sekwencji jest tutaj głównym celem poznawczym.

Dla (4,4) wszystkie cztery symbole muszą być A. Otrzymujemy jedyny możliwy ciąg A A A A. To nie czyni M3 odwracalną na całej dziedzinie. Jeden wynik ma jeden dopuszczalny oryginał, inny wynik wiele. Globalna odwracalność wymaga jednoznaczności dla każdego możliwego wyniku. Nie wolno dobierać tylko przykładu potwierdzającego wygodną tezę.

Po dołączeniu liczby B nadal D1 i D2 dają identyczny wynik (2,4,1), lecz różną kolejność. Zyskujemy informację o składzie: pozostały znak musi być C. Nie zyskujemy informacji o kolejności. Praktyczne znaczenie skrótu zależy od pytania zdefiniowanego przed odczytem. Do odnalezienia kartek z dwoma A wystarcza pierwszy składnik; do odtworzenia ułożenia potrzeba więcej.

**Informacja zwrotna:** jeśli napisałeś, że zawsze można odtworzyć ciąg, bo dla D5 jest to możliwe, spróbuj odtworzyć D1 i D2 z samego (2,4). Jeżeli uznałeś, że skrót jest bezużyteczny, wskaż pytanie o liczbę A. Nie jest potrzebna pełna rekonstrukcja, aby udzielić odpowiedzi na pytanie o zachowaną właściwość. 

## 4. Złożenie map

| Oryginał | Pierwsza mapa | Druga mapa |
|---|---|---|
| A C B | X Z Y | koło, trójkąt, koło |
| B C A | Y Z X | koło, trójkąt, koło |
| A A C | X X Z | koło, koło, trójkąt |
| B B C | Y Y Z | koło, koło, trójkąt |
| C A C | Z X Z | trójkąt, koło, trójkąt |

Pierwsze dwa wiersze zlewają się po drugiej mapie. Trzeci i czwarty także. Wcześniejsza mapa X, Y, Z zachowuje odrębne etykiety, więc przy znanej legendzie można ją odwrócić. Druga mapa scala dwie etykiety do jednego koła, a zatem nie pozwala rozróżnić A od B. Dla koło, trójkąt, koło istnieją nawet cztery możliwe oryginały: A C A, A C B, B C A i B C B. Zadanie prosiło o dwa, jednak warto zauważyć całą rodzinę.

Trzecia mapa zmienia jedynie oznaczenia: P T P. Oryginały A C B i B C A nadal mają ten sam wynik. Poprawione, czytelniejsze przedstawienie nie przywraca uprzednio usuniętych rozróżnień. Dodatkowy oryginał O pozwala odzyskać O po prostu dlatego, że jest dostępny. Nie dowodzi to odwracalności samego skrótu M. Przykład zdania: „W kolekcji zachowano oryginalną kartkę oraz jej skrót; ze skrótu odzyskamy wyłącznie cechy wymienione w jego legendzie, a pełny zapis odczytamy z odrębnego oryginału”.

**Informacja zwrotna:** jeśli postać P T P wydaje Ci się bardziej informacyjna, zapisz ją obok równoważnego zapisu koło, trójkąt, koło. Dodatkowe znaczenie wynikałoby dopiero z nowej, niezależnej informacji, której w tym przykładzie nie mamy.

## 5. Katalog i sprostowania

Przykładowa karta G: zakres to wszystkie ciągi z podanego alfabetu, reguła opisuje kolejne grupy i ich znaki, zachowane są liczby oraz kolejność symboli, a pełny oryginał można odtworzyć przy znanej poprawnej legendzie. Przykładowa karta M3: zakres to sekwencje czteroelementowe, reguła zachowuje liczbę A i długość, zaś w ogólności gubi kolejność oraz rozkład innych liter. Są to przykłady, nie jedyne dopuszczalne sformułowania.

Pierwsza błędna wypowiedź myli liczbę pól z pełnością treści. Kontrprzykład stanowią D1 i D2. Druga wypowiedź bezpodstawnie utożsamia zastosowanie liczby z utratą kolejności. W G każde pole pozostaje na określonym miejscu w szeregu, więc można rozwinąć pary w tej samej kolejności. Własny trzeci błąd może brzmieć: „Ponieważ dwie legendy zawierają te same litery, ich wyniki są identyczne”. Poprawka powinna zauważyć odmienne przyporządkowanie, nie sam zbiór liter.

## ✅ Samoocena bez progu

- **3 pkt:** poprawne dwie rekonstrukcje oraz oddzielne wskazanie znaczenia legendy.
- **3 pkt:** poprawne grupowanie G, liczba par i kontrprzykład dla utraty etykiet.
- **3 pkt:** wskazanie zachowanych/utraconych właściwości M3, w tym szczególnego wyniku (4,4).
- **3 pkt:** wykazanie utraty informacji w złożeniu map i zredagowanie ograniczonego, rzetelnego opisu.

Punkty są pomocą do autorefleksji. Zamiast podsumowania oceną, zapisz własny przykład i jedno rozróżnienie do powtórki. Po przerwie rozwiąż ponownie tylko kartę, dla której nie potrafiłeś uzasadnić swojego wyniku. Sprawdź, czy wprowadzenie różnych legend zmienia Twój wniosek o możliwości rekonstrukcji. Nie trzeba importować pliku ani wykonywać ćwiczenia w serwisie, aby korzystać z informacji zwrotnej.

[12 pytań samosprawdzenia z informacją zwrotną w formacie GIFT](12_7_praktyka_mapa_skrot_odwracalnosc.gift). Format sprawdzony statycznie, bez importu do Moodle i bez tworzenia formalnego banku ocen. 
