# Moodle 4.1: dostęp do strony z odnośnikiem a dostęp do zadania

**Cel:** osobno sprawdzić, czy uczestnik może otworzyć stronę z instrukcją, znaleźć na niej odnośnik oraz otworzyć samo zadanie. Ćwiczenie dotyczy fikcyjnego kursu pulmonologii i zwykłego konta uczestnika.

**Założenia:** zadania nie ma na liście kursu, ponieważ ustawiono je jako dostępne poza stroną kursu. Kurs obsługuje tę opcję. Wszystkie odnośniki są poprawne i nie ma innych ograniczeń niż opisane w przykładach.

| Przykład | Strona z instrukcją | Zadanie | Oczekiwany wynik |
| --- | --- | --- | --- |
| A | Dostępna | Bez dodatkowego warunku | Uczestnik otwiera stronę, znajduje odnośnik i otwiera zadanie. |
| B | Ograniczona dla tego uczestnika | Bez dodatkowego warunku | Nie znajdzie odnośnika na stronie, której nie może otworzyć. Poprawny adres zadania udostępniony inną drogą nadal prowadzi do zadania. |
| C | Dostępna | Warunek dostępu niespełniony | Uczestnik widzi odnośnik, ale nie może rozpocząć zadania. Użycie adresu bezpośrednio nie uchyla warunku. |

**Klucz (3 punkty):** po 1 punkcie za każdy wiersz, jeśli odpowiedź rozróżnia dotarcie do odnośnika i otwarcie zadania. W B nie utożsamiaj niedostępnej instrukcji z blokadą zadania; w C nie traktuj widocznego odnośnika jako przyznania dostępu.

**Sprawdzenie w kopii testowej:** jako uczestnik otwórz stronę z listy kursu, a potem sprawdź ten sam adres zadania bezpośrednio w tej samej sesji. Zapisz osobno dostęp do strony, widoczność odnośnika i możliwość rozpoczęcia zadania. Nie używaj konta nauczyciela jako dowodu dostępu uczestnika.

Źródła: [MoodleDocs: aktywności dostępne poza listą kursu](https://docs.moodle.org/401/en/Stealth_activities), [MoodleDocs: ograniczenia dostępu](https://docs.moodle.org/401/en/Restrict_access). Przykłady sprawdzono względem dokumentacji; nie uruchamiano kursu ani nie zmieniano Moodle.
