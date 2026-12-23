# Moduł 107. Ta sama wysokość strony nie oznacza powrotu do tego samego miejsca w lekcji

**Cel:** sprawdzić, czy po ponownym otwarciu materiału uczestnik wraca do tej samej części lekcji, a nie tylko do tej samej pozycji przewinięcia.

## Teoria

Pozycja przewinięcia opisuje odległość od początku strony. Część lekcji można sprawdzić po nagłówku i jego stabilnym identyfikatorze, np. `#cwiczenie`. Gdy powiększy się tekst lub przed ćwiczeniem pojawi się dodatkowy akapit, nagłówek może przesunąć się w dół. Powrót do zapamiętanej odległości nie musi wtedy prowadzić do ćwiczenia. Ten sam identyfikator ułatwia sprawdzenie sekcji, lecz nie dowodzi, że jej tekst jest niezmieniony ani że sekcja dostała fokus klawiatury.

## Rozwiązany przykład

W fikcyjnej karcie przed przerwą u góry widoku był nagłówek „Ćwiczenie”, z identyfikatorem `#cwiczenie`, na wysokości 600 px od początku strony. Po dodaniu instrukcji zaczyna się na wysokości 760 px. Przywrócenie 600 px pokazuje teraz instrukcję. Powrót do nagłówka na wysokości 760 px potwierdza właściwą część, choć pozycja w pikselach jest inna.

## Ćwiczenie samodzielne

Przed zamknięciem na górze widoku był nagłówek „Klucz do ćwiczenia” (`#klucz`) na wysokości 900 px. Przy trzech ponownych otwarciach tester zanotował:

| Próba | Pozycja od góry | Nagłówek na górze widoku |
|---|---:|---|
| A | 900 px | „Ćwiczenie” (`#cwiczenie`) |
| B | 1150 px | „Klucz do ćwiczenia” (`#klucz`) |
| C | 900 px | „Klucz do ćwiczenia” (`#klucz-v2`) |

Które próby odtworzyły pozycję przewinięcia? W której potwierdzono powrót do tej samej części według identyfikatora? W której warto sprawdzić, czy nowy identyfikator oznacza ten sam fragment? Zaproponuj prosty test instrukcji „Wróć do klucza” na widoku z większym tekstem.

## Odpowiedź i uzasadnienie

A oraz C odtworzyły odległość od góry, ale tylko B ma potwierdzoną zgodność identyfikatora sekcji. W C sam tytuł nie przesądza, czy fragment jest ten sam. Może być potrzebny zapis mapowania identyfikatorów lub porównanie treści. Aby przetestować powrót, zanotuj identyfikator nagłówka, powiększ tekst, uruchom „Wróć do klucza” i sprawdź widoczny nagłówek. Odnotuj fokus osobno, jeśli instrukcja obiecuje także kontynuację z klawiatury.

Źródła: [WHATWG HTML, nawigacja do fragmentu](https://html.spec.whatwg.org/multipage/browsing-the-web.html#scroll-to-the-fragment) oraz [W3C WAI, opisowe nagłówki i etykiety](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html). Ćwiczenie nie potwierdza zachowania konkretnej instalacji Moodle ani zgodności całej strony z WCAG.
