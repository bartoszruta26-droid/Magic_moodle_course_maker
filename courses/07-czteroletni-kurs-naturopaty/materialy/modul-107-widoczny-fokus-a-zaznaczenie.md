# Moduł 107. Gdzie jest fokus, a co jest zaznaczone?

**Cel:** sprawdzisz za pomocą klawiatury, czy wskaźnik wskazuje bieżący fokus przez cały czas, zamiast mylić go z zapisaną odpowiedzią albo z krótką animacją.

## Teoria

Fokus oznacza element, na który zadziała następne polecenie klawiatury. Zaznaczenie opisuje wartość: np. pole wyboru już jest włączone lub wyłączone. Fokus może przejść na inny element, a zaznaczenie pozostać. WCAG 2.2, kryterium 2.4.7 (AA), wymaga trybu, w którym fokus klawiatury jest widoczny; w tym trybie jego wskaźnik nie powinien znikać po czasie, gdy fokus nadal tam jest. Obramowanie jest jedną z możliwości, nie jedyną. [W3C: Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible).

## Przykład rozwiązany

W fikcyjnym formularzu zaznaczono „Pokaż przykład”. Naciśnięcie Tab przenosi fokus do „Pokaż odpowiedź”, ale znak zaznaczenia pozostaje przy przykładzie. Jeżeli obok drugiej opcji widać odrębne obramowanie przez cały czas pobytu na niej, można rozpoznać oba stany. Gdy po sekundzie wskaźnik znika, widoczny znak zaznaczenia pierwszej opcji nie zastępuje wskaźnika na drugiej.

## Ćwiczenie samodzielne

W fikcyjnej karcie projektu, po Tab, fokus przechodzi kolejno przez „Pobierz opis”, „Zobacz przykład” i „Wyślij pracę”. „Zobacz przykład” zachowuje stały znacznik „wcześniej otwarte”, niezależnie od fokusu. Na „Wyślij pracę” po Tab obramowanie świeci przez sekundę, potem znika, chociaż fokus pozostaje. Po Shift+Tab obramowanie przy „Zobacz przykład” jest trwałe, a znacznik pozostaje osobno.

1. Co widać po upływie dwóch sekund od przejścia na „Wyślij pracę”? Czy znacznik innego elementu pozwala przewidzieć, gdzie zadziała Enter?
2. Zaproponuj poprawkę do „Wyślij pracę” i opisz próbę ponownego odbioru. Nie wysyłaj pracy; w fikcyjnej próbie wystarczy Tab, odczekanie i Shift+Tab.
3. Czy brak ramki przy kliknięciu myszą sam przez się przesądza o niespełnieniu tego kryterium?

## Odpowiedź i uzasadnienie

1. Aktualny fokus nadal jest na „Wyślij pracę”, lecz nie da się go odczytać z interfejsu po zniknięciu obramowania. Znacznik „wcześniej otwarte” mówi o innym stanie innej kontrolki.
2. Przykład: pozostawić widoczne obramowanie, dopóki kontrolka ma fokus klawiatury. Po Tab sprawdzić wskaźnik od razu i po odczekaniu, a po Shift+Tab zweryfikować, że wskazuje już poprzedni element i nie myli się ze znacznikiem otwarcia. Odbiór dotyczy widoczności fokusu, nie zgodności całej strony.
3. **Nie.** Co najmniej jeden tryb pracy z klawiaturą musi zapewniać widoczny fokus. Zachowanie po użyciu myszy samo nie rozstrzyga tej próby.

Fikcyjna karta projektu, bez modyfikowania platformy Moodle. [Program kursu](../course.md).
