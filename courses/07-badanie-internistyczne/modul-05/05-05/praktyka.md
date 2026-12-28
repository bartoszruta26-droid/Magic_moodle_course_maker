# 5.5. Praktyka – czytanie papierowych reprezentacji cyfrowych

Każdy z arkuszy jest wymyślony i już przygotowany. Symulujemy jedynie odczyt opisów warstw. Nie korzystamy z komputerów, nie przetwarzamy plików i nie używamy osobistych dokumentów. Litery nie oznaczają osób, dokumentacji zdrowotnej, nazw instytucji lub danych identyfikacyjnych.

## Przykład rozwiązany

Karta K1 ma podane pochodzenie: odwzorowanie wcześniejszej kartki. O zawiera napis „M0”, w którym drugi znak jest cyfrą zero. T zawiera napis „MO”, w którym drugi znak jest literą O. S nie została opisana. Wyszukanie „MO” w hipotetycznej warstwie T nie zmienia widocznego tekstu O. Czytelny obraz nie zapewnia zgodności warstwy tekstowej, a zgodność warstwy tekstowej nie jest tu ustalona.

W polu P zapisujemy pochodzenie jako odwzorowanie wcześniejszego źródła, O i T jako odrębne zapisy, S jako nieustalone. Dobra odpowiedź brzmi: „Obraz i tekst zawierają różne znaki; na podstawie zadanej historii nie można potwierdzić kolejności odczytu”. Nie przypisujemy błędowi intencji, nie wiemy, jaki mechanizm wytworzył rozbieżność poza jawną legendą.

## Stacja 1. Identyczny wygląd, inne pochodzenie

| Karta | Opis historii | Widoczny napis | Informacja o tekście |
|---|---|---|---|
| A1 | Autor stworzył tekst w edytowanym źródle cyfrowym | P12 | P12 |
| A2 | Autor wykonał odwzorowanie wcześniejszej kartki | P12 | Nie podano |
| A3 | Historia niepodana | P12 | P12 |
| A4 | Autor odwzorował wcześniejszą kartkę i dodał osobny tekst | P12 | P12 |

**Zadania:** wypełnij pola P, O, T i S. Wskaż parę o takim samym wyglądzie i różnej historii. Czy A3 pozwala ustalić pochodzenie tylko dlatego, że zawiera tekst? Uzasadnij odpowiedź. Napisz dla A2 zdanie, które zachowuje informację o obrazie bez dokonywania nieuprawnionego wniosku o istnieniu warstwy T. Sporządź też podpis odróżniający A1 od A4. W obu przypadkach napisy są zgodne, więc różnica nie dotyczy samej treści.

Na drugiej kartce wpisz dwie możliwe historie A3 zgodne z dostępnymi faktami. Nie wybieraj, która jest bardziej prawdopodobna. Nie mamy informacji o czasie, źródle i ścieżce przekształcenia. W końcowym podpisie zachowaj P jako nieustalone.

## Stacja 2. Wyszukiwanie w warstwie tekstu

Katalog B zawiera trzy karty. Legenda określa hipotetyczne wyszukiwanie dosłowne tylko w podanej warstwie T, bez ujednolicania znaków. Nie wykonujemy wyszukiwania w rzeczywistym pliku.

| Karta | O – napis na obrazie | T – zapis tekstowy |
|---|---|---|
| B1 | Z0 | ZO |
| B2 | Q1 | Q1 |
| B3 | ZO | Z0 |

**Zadania:** ustal, w której karcie pojawiłby się ciąg „Z0” w warstwie T i w której na O. Zrób to samo dla „ZO”. Rozdziel cyfrę zero od litery O w podpisie odpowiedzi. Wyjaśnij różnicę między trafieniem w wyszukiwaniu i zgodnością z obrazem. Czy odnalezienie „Q1” w B2 rozstrzyga poprawność wszystkich innych pól, których w ogóle nie podano?

Wariant B4 ma sam O: „Z0”, a w polu T nie podano żadnego ciągu. W zadaniu nie można potwierdzić trafienia T. Czy oznacza to, że na obrazie nie ma „Z0”? Zapisz odrębnie, co ustalono o obrazie i czego nie ustalono o wyszukiwaniu. Nie twórz automatycznego mechanizmu naprawy tekstu.

## Stacja 3. Wszystkie znaki, inna struktura

Na obrazie tabeli C pokazano cztery pola:

| Oprawa | Znacznik |
|---|---|
| okrąg | m |
| kwadrat | n |

Dwie zadane reprezentacje tekstowe:
- T1: „Oprawa, Znacznik; okrąg, m; kwadrat, n”.
- T2: „Oprawa, okrąg, kwadrat; Znacznik, m, n”.

W zadaniu T1 ma przypisaną legendę „odczyt według wierszy”. T2 ma legendę „odczyt według kolumn”. Obie przedstawiają pary w sposób możliwy do zrozumienia, jeżeli zachowano umowę. W T3 podano ciąg z T2 bez legendy, bez nagłówków i bez wskazania granic kolumn.

**Zadania:** ustal pary oprawa/znacznik dla T1 i T2. Czy różna kolejność zawsze oznacza utratę informacji? Kiedy obydwa zapisy da się zinterpretować tak samo? W T3 wskaż, czego brakuje, aby wyprowadzić przypisanie. Napisz krótkie zdanie odróżniające kompletność znaków od kompletności relacji. Nie przypisuj takiemu tekstowi cechy zgodności z wymaganiami dostępności, ponieważ nie ma informacji o innych aspektach reprezentacji.

Wariant C4 zawiera wszystkie słowa, ale jawnie zamienia przypisania m i n między wierszami. Porównaj zmianę względem T1, mimo że liczba wystąpień poszczególnych znaków jest identyczna. Wyjaśnij na podstawie dwóch konkretnych par, dlaczego samo porównanie liczby liter nie rozpoznaje tej rozbieżności.

## Stacja 4. Zachowanie układu a możliwość odczytu

W arkuszu D przedstawiono trzy fikcyjne karty:

- D1 ma O z trzema polami, lecz nie ma jawnej warstwy T.
- D2 ma T z treścią trzech pól i logicznie opisane S; obraz O nie jest dostępny.
- D3 ma O i T, ale kolejność S jest nieustalona.

**Zadania:** dla każdej karty zaznacz, na które z trzech pytań można odpowiedzieć na podstawie dostępnych danych: „Jak wyglądał układ?”, „Jakie znaki wprowadzono w warstwie T?”, „Jakie jest przypisanie logiczne tekstu?”. Rozstrzygaj w zakresie zadania, nie domyślaj się informacji w plikach. W D1 zaznacz, że obraz może być czytelny wizualnie, nawet jeśli nie ustalono T. W D2 zaznacz, że zachowano treść i logiczną relację, ale nie odtwarza to automatycznie wyglądu.

Zapisz dwie różne definicje wierności: wobec wizualnego układu oraz wobec treści tekstowej. Czy można w zadaniu ocenić obie wierności jedną liczbą, jeśli w ogóle nie podano reguły? Zamiast tego przygotuj dwa krótkie, rozłączne podpisy o każdej karcie. Nie przeprowadzamy rzeczywistej oceny dostępności.

## Stacja 5. Historia warstw a funkcja karty

W fikcyjnym archiwum źródło E0 było kartką z napisem „Lista opraw”. E1 jest jego odwzorowaniem O. E2 ma O z E1 i dodatkowy tekst T. E3 jest innym dokumentem, tworzonym od początku cyfrowo, lecz używa tego samego tytułu.

**Zadania:** narysuj strzałki pochodzenia E0–E1–E2, nie łącz E3 z poprzednimi źródłami bez przesłanki. Wskaż, czy dodanie T w E2 zmienia pochodzenie E1, czy tworzy dodatkową reprezentację. Odpowiedz, co wynika o wspólnym tytule E2/E3, a czego nie można ustalić o pochodzeniu. Nie rozstrzygaj, który dokument jest prawnie ważny. W katalogu nie ma takich informacji.

Drugi wariant: E2 ma inny tekst T po zmianie fikcyjnego podpisu, O pozostaje ten sam. Zapisz dwie odrębne adnotacje: „zmiana dotyczy T” oraz „O według opisu bez zmiany”. Czy można z tego twierdzić, że całe źródło E0 zmieniło się fizycznie? Wyjaśnij, dlaczego zakres zmiany i historia pochodzenia są różnymi własnościami.

## Stacja 6. Redakcja katalogowej noty końcowej

Redaktor przygotował trzy błędne zdania:
1. „Skoro karta jest obrazem cyfrowym, wszystkie jej napisy mogą być automatycznie odczytane jako tekst”.
2. „Skoro tekst zawiera wszystkie znaki, zachowano wszystkie przypisania tabeli”.
3. „Skoro plik wygląda jak poprzedni, powstał w identyczny sposób”.

**Zadania:** w oparciu o A–E popraw każde zdanie z zachowaniem konkretnego zakresu. Wskaż po jednym kontrprzykładzie z poprzednich stacji. Następnie zapisz czteropolową notę O/T/S/P o karcie B1 i karcie A4. W obu przypadkach jawnie oznacz to, czego nie podano.

Wybierz z noty dwie informacje, które można przekazać samym tekstem, oraz jedną dotyczącą układu wizualnego, którą trzeba osobno opisać. Przygotuj krótką alternatywę tekstową dla tabeli C, zachowując obie pary oprawa/znacznik. Porównaj swój tekst z przykładem rozwiązanym. Nie wykonuj rzeczywistych zmian w pliku; wszystkie propozycje pozostają na papierze.

Na końcu zapisz miniwniosek: „Wyszukiwalność odpowiada na pytanie o warstwę T, układ na pytanie o O, relacje pól na pytanie o S, historia źródła na pytanie o P”. Uzupełnij go własnym kontrprzykładem, nie korzystając z danych ludzi.
