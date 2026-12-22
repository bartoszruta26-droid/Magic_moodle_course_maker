# Moduł 107 · Rozpoznaj tę samą funkcję po zmianie strony

**Cel:** oceń, czy nazwa powtarzanej kontrolki pozwala przewidzieć jej działanie w różnych częściach projektu.

## Teoria

WCAG 2.2, kryterium 3.2.4, wymaga spójnej identyfikacji powtarzanych elementów, które pełnią tę samą funkcję w zestawie stron. Użytkownik ma rozpoznać, że trafił na znane działanie. Najprościej utrzymać tę samą etykietę lub wspólny wzorzec, jeśli zmienia się tylko kontekst. To inne zagadnienie niż kolejność menu. Nie trzeba nazywać tak samo kontrolek, które tylko podobnie wyglądają, lecz wykonują różne czynności.

## Rozwiązany przykład

W projekcie kursu ta sama powtarzana kontrolka zapisuje bieżącą pracę roboczo, bez przekazywania jej prowadzącemu. Na jednej stronie ma nazwę „Zapisz szkic”, na drugiej „Zatwierdź pracę”. Druga nazwa sugeruje inny skutek. Poprawka: w obu miejscach użyj „Zapisz szkic”, także w nazwie odczytywanej przez technologie asystujące. Oddzielny przycisk, który faktycznie przekazuje pracę, nazwij „Wyślij do oceny”.

## Samodzielna praktyka

| Na stronie | Widoczna etykieta | Rzeczywiste działanie |
|---|---|---|
| Lekcja 1 | Pobierz kartę: ćwiczenie 1 | Zapisuje plik karty na urządzeniu |
| Lekcja 2 | Pobierz kartę: ćwiczenie 2 | Zapisuje plik karty na urządzeniu |
| Lekcja 3 | Otwórz dokument | Ten sam powtarzany element pobiera kartę lekcji |
| Podgląd | Otwórz podgląd | Pokazuje treść w przeglądarce bez pobierania pliku |

Wskaż, które napisy nie muszą być identyczne, gdzie poprawić etykietę i czego nie ujednolicać. Opisz, jak sprawdzisz wynik na fikcyjnych plikach.

### Odpowiedź i uzasadnienie

„Pobierz kartę: ćwiczenie 1” i „Pobierz kartę: ćwiczenie 2” zachowują czytelny wzorzec; nazwa rozróżnia tylko treść. W lekcji 3 proponowana nazwa to „Pobierz kartę: ćwiczenie 3”. „Otwórz podgląd” pozostaw odrębne, bo wykonuje inną czynność. W kopii testowej porównaj widoczne etykiety, nazwy w drzewie dostępności i skutek aktywacji na dwóch stronach. Sprawdź osobno, że podgląd nie pobiera pliku. Zgodność jednego elementu nie jest pełnym audytem dostępności.

Źródło: [W3C, WCAG 2.2: 3.2.4 Consistent Identification](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification.html). Wszystkie strony i działania w ćwiczeniu są fikcyjne.
