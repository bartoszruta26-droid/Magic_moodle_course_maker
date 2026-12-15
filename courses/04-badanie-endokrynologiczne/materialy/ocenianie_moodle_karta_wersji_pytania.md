# Ocenianie w Moodle: karta wersji pytania i próby

Dodatek do [konspektu kursu](../course.md). Karta odbioru odizolowanego quizu, nie instrukcja edytowania ocen uczestników. Przykład źródłowy: pytanie `ENDO_08_10_01` z [pliku GIFT](../question-bank/8_10.gift). W symulacji używa się kopii i fikcyjnego konta ucznia.

## Trzy identyfikatory, których nie należy mylić

1. **Nazwa pytania w GIFT** pozwala je odszukać w pliku źródłowym.
2. **Wersja elementu banku w Moodle** wskazuje konkretną redakcję pytania.
3. **Próba quizu** dokumentuje, co faktycznie wyświetliło się uczestnikowi i jak oceniono odpowiedź.

Taka sama nazwa w pliku nie dowodzi, że dwa quizy użyły tej samej wersji lub tych samych ustawień oceny.

## Próby do wykonania wyłącznie w kopii testowej

| Próba | Konfiguracja | Oczekiwany ślad do zapisania |
| --- | --- | --- |
| A | Quiz z konkretną wersją pytania wskazaną w ustawieniu pozycji. W banku testowym zapisano nową wersję z inną etykietą kontrolną, bez zmiany klucza. | Nowa próba powinna nadal pokazać etykietę przypiętej wersji. Zapisz wersję i etykietę. |
| B | Kopia quizu ustawiona na „Always latest”; w banku testowym dostępna jest nowsza dopuszczona wersja. | Rozpocznij nową próbę, nie wznawiaj starego podglądu. Porównaj etykietę pokazaną uczniowi z wersją oczekiwaną w banku. |
| C | Istniejąca zakończona próba, bez przeliczania ocen. | Odczytaj ją oddzielnie i odnotuj widoczną wersję, tekst i punktację. Nie wnioskuj o historii próby z wyniku świeżego podglądu. |

**Rejestr:** wersja Moodle · nazwa pytania z GIFT · SHA pliku źródłowego · wersja wybrana w quizie · etykieta w próbie · wynik · zaliczone / niezaliczone / nie sprawdzono.

Jeżeli korekta dotyczy klucza lub punktacji, to dodatkowa decyzja oceniającego. Nie przeliczaj ocen uczestników na podstawie tej karty. Sprawdź najpierw, czy pytanie nie jest współdzielone przez kilka quizów.

**Stan tej karty:** odczytano pozycję GIFT i dokumentację wersji. Nie importowano pliku, nie tworzono prób w Moodle i nie zmieniano ocen.

## Źródła

- [MoodleDocs: wersje pytań i wybór wersji w quizie](https://docs.moodle.org/501/en/question/edit).
- [MoodleDocs: podgląd od nowa i ostrożność po rozpoczęciu prób](https://docs.moodle.org/502/en/Building_Quiz).
