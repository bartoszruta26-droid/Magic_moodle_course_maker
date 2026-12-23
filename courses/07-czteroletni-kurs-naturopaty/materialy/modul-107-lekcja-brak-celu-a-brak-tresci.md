# Moduł 107. Nie działa odsyłacz do sekcji: czy zniknęła sama treść?

**Cel:** rozróżnić brak celu odsyłacza od braku treści w zaktualizowanym materiale edukacyjnym.

## Teoria

Odsyłacz do fragmentu strony, np. `#przyklad`, może prowadzić do elementu o takim identyfikatorze. Jeśli identyfikator zmieniono, stary odsyłacz może stracić swój cel mimo zachowania tekstu. Z kolei przy zachowanym identyfikatorze treść może zostać zastąpiona. Sprawdzając aktualizację lekcji, osobno zweryfikuj dostępność właściwej sekcji i poprawność dotychczasowego odsyłacza.

## Rozwiązany przykład

W fikcyjnej karcie P1 zadanie znajdowało się pod `#zadanie`. W P2 ten sam tekst i to samo zadanie przeniesiono pod `#praktyka`, bez zachowania dawnego celu. Można potwierdzić zachowanie treści, ale nie działanie wcześniejszego odsyłacza. Jeśli instrukcja dla uczestnika nadal podaje `#zadanie`, wymaga poprawy lub zapewnienia odpowiedniego odsyłacza do nowego miejsca.

## Ćwiczenie samodzielne

W wersji pierwotnej lekcji „Przykład” zawierał zdanie „Porównaj A i B” pod identyfikatorem `#przyklad`. Przejrzyj wyniki trzech odczytów po aktualizacji.

| Wersja | Odczyt sekcji |
|---|---|
| A | `#przyklad`: „Porównaj A i C” |
| B | `#przyklad-v2`: „Porównaj A i B”; brak starego identyfikatora |
| C | brak `#przyklad`; brak obserwacji pozostałych sekcji |

Wskaż, gdzie potwierdzono obecność starego celu, gdzie zachowanie pierwotnego zdania, a gdzie brakuje dowodu o występowaniu treści gdziekolwiek indziej. Jak sprawdzisz instrukcję dla uczestnika przed oddaniem materiału do użycia?

## Odpowiedź i uzasadnienie

A: stary cel istnieje, lecz zdanie jest zmienione. B: pierwotne zdanie pozostaje dostępne pod nowym identyfikatorem; dawny odsyłacz nie ma już swojego celu w opisywanej lekcji. C: stary cel nie istnieje, ale nie wiadomo, czy treść przeniesiono, czy usunięto. Przy kontroli otwórz stary odsyłacz w testowej kopii strony, odczytaj docelowy nagłówek i porównaj jego treść z oczekiwanym zadaniem. W przypadku zmiany identyfikatora sprawdź nowy odsyłacz; przy niepełnym odczycie nie zgłaszaj usunięcia treści bez potwierdzenia.

Źródło: [WHATWG HTML, nawigacja do fragmentu dokumentu](https://html.spec.whatwg.org/multipage/browsing-the-web.html#scroll-to-the-fragment). Ćwiczenie nie potwierdza zachowania żadnej rzeczywistej instalacji Moodle.
