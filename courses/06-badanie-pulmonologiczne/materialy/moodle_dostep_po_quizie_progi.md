# Moodle: próg dostępu do zadania po quizie

Karta dla prowadzącego kurs badania pulmonologicznego. Sprawdzenie tylko na kopii z fikcyjnymi ocenami; podane liczby nie są wymaganiami rzeczywistego kursu.

**Założenie:** po quizie na skali 0–20 chcemy pokazać zadanie ćwiczeniowe osobom z oceną **poniżej 70%** i osobne zadanie kontynuacyjne osobom z oceną **od 70%**. Źródłem obu reguł jest ta sama pozycja dziennika. Nie dodano innych warunków.

| Ocena fikcyjna | Wartość procentowa | Ćwiczenie: mniej niż 70% | Kontynuacja: co najmniej 70% |
| --- | ---: | --- | --- |
| Brak oceny | Nieustalona | Nie spełnia | Nie spełnia |
| 0/20 | 0% | Spełnia | Nie spełnia |
| 13/20 | 65% | Spełnia | Nie spełnia |
| 14/20 | 70% | Nie spełnia | Spełnia |
| 15/20 | 75% | Nie spełnia | Spełnia |

## Odbiór na kopii

1. **Sprawdź zakres i jednostkę.** Próg w regule dostępu to 70%, a nie 14%. Przy skali użytej w tym ćwiczeniu 14 punktów stanowi dokładnie 70%. Warunek górny „mniej niż” nie obejmuje wartości granicznej.
2. **Sprawdź oceny 0, granicę i brak oceny.** Brak wpisu nie jest zerem. Przy dokładnie 70% ma spełniać się tylko warunek kontynuacji. Zapisz oczekiwany i zaobserwowany wynik dla każdego przypadku.
3. **Sprawdź widok uczestnika.** Rozróżnij brak dostępu od całkowitego ukrycia pozycji. Jeśli konfiguracja pokazuje powód blokady, komunikat powinien podać warunek bez mylenia go ze statusem ukończenia quizu.

**Warunek odbioru:** każda fikcyjna ocena liczbowa daje dokładnie jedną ścieżkę; puste pole nie odblokowuje żadnej. Osobno potwierdź dostęp po późniejszym wystawieniu oceny.

**Źródło:** [MoodleDocs 5.1, ograniczenia dostępu według procentu oceny](https://docs.moodle.org/501/en/restrict_access_settings).
