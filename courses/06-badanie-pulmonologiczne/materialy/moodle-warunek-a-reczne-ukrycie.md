# Moodle 4.1: warunek dostępu a ręczne ukrycie aktywności

**Cel:** sprawdzić, dlaczego fikcyjny uczestnik nie może otworzyć zadania w kursie badania pulmonologicznego. Zakładamy zwykłe konto uczestnika, włączone ograniczenia dostępu i brak innych ograniczeń ze strony sekcji lub kursu.

| Przykład | Dostępność aktywności | Warunek ukończenia ćwiczenia wstępnego | Co powinno się stać? |
| --- | --- | --- | --- |
| A | Pokaż na stronie kursu | Niespełniony; ustawiono wyświetlanie pozycji z informacją o ograniczeniu | Pozycja jest widoczna, ale nie można jej otworzyć. |
| B | Ukryj przed uczestnikami | Spełniony | Ukończenie ćwiczenia nie uchyla ręcznego ukrycia. Uczestnik nie widzi aktywności. |
| C | Pokaż na stronie kursu | Spełniony | Przy podanych założeniach pozycja jest widoczna i dostępna. |

**Klucz (3 punkty):** po 1 punkcie za wskazanie ograniczenia dostępu w A, osobnego ustawienia ukrycia w B i spełnienia obu warunków w C. W symulacji sprawdź oba pola ustawień i przewidywany widok konta uczestnika. Widok nauczyciela nie jest dowodem; odpowiednia rola może widzieć aktywności ukryte. Nie zmieniaj aktywnej konfiguracji ani statusu ukończenia prawdziwego uczestnika.

**Źródła MoodleDocs 4.1:** [dostępność we wspólnych ustawieniach modułu](https://docs.moodle.org/401/en/Common_module_settings) i [ograniczenia dostępu](https://docs.moodle.org/401/en/Restrict_access). Wariant „dostępna, ale niewidoczna na stronie kursu” to odrębna opcja i nie został tu użyty. Nie testowano na działającej instancji.
