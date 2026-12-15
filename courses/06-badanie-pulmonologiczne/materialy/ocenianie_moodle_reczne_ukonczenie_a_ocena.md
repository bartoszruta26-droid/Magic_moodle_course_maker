# Moodle 4.1: ręczne ukończenie ćwiczenia a ocena za ćwiczenie

**Cel:** sprawdzić, czy raport ukończenia i dziennik ocen pokazują różne informacje, gdy prowadzący ręcznie oznaczy aktywność jako ukończoną. Użyj wyłącznie kopii testowej i fikcyjnego konta.

**Ustawienie testowe:** Ćwiczenie ma śledzenie ukończenia i osobną pozycję oceny. Dwa testowe zasoby mają rozłączne reguły dostępu: pierwszy tylko „ćwiczenie ukończone”, drugi tylko „ocena co najmniej 70%”. Bez dodatkowych warunków. Nie są to reguły działającego kursu.

| Krok | Raport ukończenia | Pozycja oceny | Oczekiwany dostęp |
| --- | --- | --- | --- |
| Przed zmianą | Nieukończone | Brak oceny | Żaden z dwóch zasobów |
| Po ręcznym oznaczeniu przez uprawnionego prowadzącego | Ukończone ręcznie | Nadal brak oceny | Tylko zasób zależny od ukończenia |
| Po odrębnym wpisaniu fikcyjnej oceny 80% przy zachowaniu ukończenia | Ukończone | 80% | Oba zasoby |

## Próba odbiorowa

1. Sprawdź, czy w kopii działa śledzenie ukończenia i czy konto prowadzącego ma uprawnienie do zmiany statusu. Odczytaj pierwotny stan trzech miejsc: raportu ukończenia, dziennika i widoku uczestnika.
2. Zmień tylko status ukończenia. W raporcie Moodle 4.1 ręczna zmiana ma wyróżnienie; zanotuj je osobno od odczytu oceny.
3. Na fikcyjnym koncie uczestnika sprawdź oba zasoby. Jeżeli wynik się różni, zanotuj typ ograniczenia i jego źródło, zamiast uzupełniać ocenę domysłem.
4. W oddzielnym kroku wpisz testową ocenę. Nie przedstawiaj ręcznego statusu jako wyniku sprawdzianu ani potwierdzenia wiedzy. Po próbie przywróć stan kopii lub ją usuń zgodnie z jej przeznaczeniem.

**Warunek odbioru:** oznaczenie ukończenia zmienia stan ukończenia, nie wystawia samo oceny. Wynik opisz osobno dla obu reguł dostępu; brak dostępu niekoniecznie oznacza ukrycie pozycji.

**Źródła:** [MoodleDocs 4.1: raport ukończenia](https://docs.moodle.org/401/en/Activity_completion_report) oraz [MoodleDocs 4.1: reguły dostępu według ukończenia i oceny](https://docs.moodle.org/401/en/Restrict_access_settings). To plan odbioru, nie zapis wykonanej próby w Moodle.
