# Moduł 106. Lekcja: dobierz zakres dostępu do zadania

**Cel:** wybierzesz pola potrzebne do wykonania zadania organizacyjnego i wyjaśnisz, dlaczego odbiorca nie potrzebuje całego rejestru.

## Teoria

Zasada najmniejszych uprawnień oznacza przyznanie tylko takiego dostępu, jaki jest potrzebny do danego zadania. Sam fakt, że dane znajdują się razem w jednym rejestrze, nie oznacza, że trzeba udostępniać je razem. Przygotowując widok lub wyciąg, najpierw ustal zadanie odbiorcy, a następnie sprawdź każde pole: „Czy bez tej informacji można wykonać zadanie?”. Rozróżnij też odczyt od prawa do edycji.

## Przykład rozwiązany

Fikcyjny rejestr warsztatu zawiera kod spotkania, termin, numer sali, opis treści ćwiczenia i uwagi uczestnika. Osoba przygotowująca salę musi wiedzieć, kiedy i gdzie ją otworzyć. Wystarczą **termin i numer sali**; kod spotkania można dodać, jeśli dwa wpisy trzeba rozróżnić. Opis ćwiczenia i uwagi uczestnika nie są potrzebne. Nie trzeba też dawać prawa edycji rejestru.

## Ćwiczenie samodzielne

Fikcyjny arkusz zawiera kod zgłoszenia, datę, nazwę warsztatu, stan „potwierdzone/anulowane”, dane kontaktowe i notatkę z rozmowy.

- Odbiorca A ma policzyć, ile potwierdzonych zgłoszeń dotyczy każdego warsztatu w bieżącym tygodniu.
- Odbiorca B ma poprawić godzinę jednego warsztatu w **osobnym grafiku**, a nie w zgłoszeniach.

1. Co wystarczy przekazać A, jeśli może dostać gotowe zestawienie? Co musi widzieć, jeśli ma policzyć wyniki samodzielnie?
2. Do czego potrzebuje dostępu B? Czy potrzebuje danych kontaktowych z arkusza?
3. Wskaż jedną możliwą pomyłkę przy udostępnianiu i sposób uniknięcia jej.

## Odpowiedź i uzasadnienie

1. Gotowe zestawienie: **nazwa warsztatu i liczba potwierdzonych zgłoszeń w tygodniu**. Do samodzielnego liczenia wystarczą data, warsztat i stan, przy założeniu jednego wiersza na zgłoszenie. Dane kontaktowe ani notatki nie są potrzebne.
2. B potrzebuje możliwości zmiany **właściwego wpisu w grafiku**, nie dostępu do arkusza zgłoszeń. Dane kontaktowe nie są do tego potrzebne.
3. Przykład: przesłanie całego arkusza z ukrytymi kolumnami. Zamiast tego przygotuj osobne zestawienie z potrzebnymi polami i sprawdź, co rzeczywiście zawiera.

Ćwiczenie używa fikcyjnych danych i opisuje zasadę projektową, nie przesądza o wymaganiach prawnych konkretnego gabinetu.

- [Program kursu: moduł 106](../course.md)
- [NIST: definicja zasady najmniejszych uprawnień](https://csrc.nist.gov/Glossary/term/least_privilege)
