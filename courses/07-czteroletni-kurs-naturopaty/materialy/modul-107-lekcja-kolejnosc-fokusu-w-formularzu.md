# Moduł 107: Test klawiszem Tab to nie test kolejności tekstu

**Cel:** sprawdzisz, czy kolejność fokusu pozwala wykonać zadanie bez myszy, nawet jeśli tekst na stronie kursu czyta się poprawnie.

## Teoria

WCAG 2.2, kryterium 2.4.3, dotyczy kolejności przechodzenia między elementami interaktywnymi, jeśli ta kolejność wpływa na sens lub obsługę. W zwykłym formularzu naciśnij Tab, aby przejść do następnego elementu, a Shift+Tab, by się cofnąć. Akapity nie muszą dostawać fokusu. Na stronie mogą istnieć różne poprawne kolejności, np. dla dwóch niezależnych odsyłaczy. Liczy się to, czy kolejne kroki da się zrozumiale i sprawnie wykonać klawiaturą.

## Rozwiązany przykład

W fikcyjnej karcie projektu tekst wyjaśnia: „Wybierz temat, a następnie przejdź do podsumowania”. Przyciski są wizualnie we właściwych miejscach, lecz Tab zatrzymuje się najpierw na „Przejdź do podsumowania”, potem na stopce, a dopiero później na polu „Temat”. Uczestnik mija krok niezbędny do podsumowania i musi wracać z końca strony. Naprawa: umieścić pole i przycisk obok siebie również w strukturze dokumentu, w kolejności „Temat → Przejdź do podsumowania”, a stopkę po karcie. Sprawdzić tę trasę bez myszy, w obie strony. Nie wystarczy przeczytać same instrukcje.

## Samodzielna praktyka

W innej makiecie tekst polecenia czyta się normalnie. Tab przechodzi kolejno przez „Pobierz wzór”, „Wyślij plik”, „Kontakt”, „Wybierz plik”. „Pobierz wzór” i „Kontakt” są niezależnymi odsyłaczami. Pozycja przycisku „Wyślij plik” nie zmienia się po wyborze pliku. Zapisz poprawną kolejność dla pary zależnych kontrolek i zaproponuj dwa kroki sprawdzenia. Czy sama zamiana kolejności dwóch niezależnych odsyłaczy dowodzi błędu?

## Odpowiedź i uzasadnienie

„Wybierz plik” musi pojawić się w logicznej sekwencji przed „Wyślij plik”; stopka nie powinna rozdzielać tych kroków. W makiecie najpierw przejdź Tabem od pola pliku do przycisku wysłania, a potem wróć Shift+Tab do pola. Test wykonuj na fikcyjnym pliku w podglądzie, bez wysyłania prawdziwych danych. Sama zmiana kolejności dwóch samodzielnych odsyłaczy nie dowodzi błędu, jeżeli oba pozostają zrozumiałe i łatwo dostępne. Osobno sprawdza się kolejność odczytu treści oraz widoczność fokusu.

Źródło: [W3C WCAG 2.2, Understanding 2.4.3 Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html). Makiety służą do nauki jednego kryterium, nie do stwierdzenia pełnej zgodności kursu.
