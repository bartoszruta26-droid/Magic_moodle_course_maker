# Moduł 107. Koniec sesji nie musi oznaczać utraty szkicu

**Cel:** sprawdzisz, czy fikcyjny formularz ostrzega o czasie bezczynności, po którym można stracić dane, i zaproponujesz zrozumiały komunikat.

## Teoria

WCAG 2.2, kryterium **2.2.6 (AAA)**, dotyczy limitu bezczynności, który może spowodować utratę danych. Gdy platforma kontroluje ten limit, uczestnik powinien znać jego długość, chyba że dane pozostają zachowane przez ponad 20 godzin bez działania użytkownika. Sam komunikat „sesja może wygasnąć” nie podaje, ile czasu jest do dyspozycji. Wygaśnięcie sesji i utrata szkicu to dwie różne rzeczy. Osobno sprawdza się, jak uczestnik może dostosować limit; to zadanie nie ocenia całego mechanizmu czasu.

## Przykład rozwiązany

Fikcyjna strona usuwa niezapisany tekst po 15 minutach bezczynności. Napis „Czas sesji jest ograniczony” nie informuje o czasie ani o skutku. Lepszy komunikat na początku: „Po 15 minutach bezczynności niezapisany tekst zostanie usunięty”. Jeżeli platforma oferuje zapis szkicu, można wskazać tę kontrolkę; nie obiecuj zapisu, którego nie potwierdzono.

## Zadanie samodzielne

- Formularz A wylogowuje po 10 minutach bezczynności. Po ponownym zalogowaniu uczestnik odzyskuje dokładnie ten sam szkic do 21 godzin bez dalszej aktywności.
- Formularz B usuwa niezapisane odpowiedzi po 25 minutach bezczynności. Na początku wyświetla „Dokończ w odpowiednim czasie”, bez danych o limicie.
- Formularz C ma stały termin oddania zadania o 18:00; w tej makiecie nie skraca on sesji na podstawie bezczynności.

Wskaż, gdzie podane liczby wymagają komunikatu o **utracie przy bezczynności** według omawianego kryterium. Napisz gotową treść dla B i opisz, jak sprawdzisz ją na fikcyjnym formularzu.

## Odpowiedź i uzasadnienie

A zachowuje szkic ponad 20 godzin, więc przy podanych założeniach spełnia wyjątek tego kryterium; nadal warto jasno opisać powrót po zalogowaniu. B potrzebuje konkretnego ostrzeżenia: „Po 25 minutach bezczynności niezapisane odpowiedzi zostaną usunięte”. W makiecie zacznij formularz od nowa i sprawdź, czy komunikat można przeczytać przed wpisaniem pierwszej odpowiedzi; następnie na danych ćwiczeniowych potwierdź zachowanie po upływie ustawionego czasu. C jest terminem kalendarzowym, nie limitem bezczynności z tego scenariusza. To test jednego kryterium, nie pełne potwierdzenie dostępności ani powód do dłuższego przechowywania prawdziwych danych.

Źródło: [W3C WAI, WCAG 2.2 — Timeouts](https://www.w3.org/WAI/WCAG22/Understanding/timeouts.html).
