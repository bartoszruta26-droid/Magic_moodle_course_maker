# Moduł 107. Licznik wyników a lista wyników

**Cel:** rozpoznaj, co w dynamicznym wyszukiwaniu jest komunikatem stanu według WCAG 4.1.3. Maksymalnie 8 punktów.

## Teoria

Komunikat stanu informuje m.in. o postępie lub rezultacie działania bez zmiany kontekstu. W interfejsie opartym na znacznikach technologie wspomagające powinny móc go rozpoznać bez przeniesienia fokusu. Krótki tekst „Znaleziono trzy wyniki” może być takim komunikatem; sama lista trzech wyników nie jest tym samym. Lista nadal musi być czytelna i dostępna, ale nie musi być w całości odczytana jako komunikat stanu.

## Rozwiązany przykład

Filtr biblioteki zmienia tekst „2 wyniki” i dwa odsyłacze, a fokus pozostaje w wyszukiwarce. Tekst licznika umieszczono w istniejącym elemencie `role="status"`. Po zastosowaniu filtra aktualizowany jest licznik w tym elemencie, a lista pozostaje poza nim. Uczestnik otrzymuje krótką informację i może sam przejść do listy.

## Zadanie

W fikcyjnym szukaniu materiałów kursowych napis „Wyszukiwanie…” zmienia się na „Brak wyników”, a w kolejnym wyszukiwaniu na „3 wyniki”. Fokus pozostaje w polu. W projekcie cała lista została oznaczona jako status, ale napisy o wyszukiwaniu i liczbie są zwykłymi, osobnymi akapitami. Wskaż komunikaty stanu, zaproponuj strukturę i opisz, jak sprawdzisz interfejs klawiaturą i technologią wspomagającą.

Źródło: [W3C, WCAG 2.2: 4.1.3 Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html).
