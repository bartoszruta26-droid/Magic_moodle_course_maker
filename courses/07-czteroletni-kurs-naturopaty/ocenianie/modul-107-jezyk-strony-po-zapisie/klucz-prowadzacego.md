# Moduł 107 · Klucz: języki po zapisaniu lekcji

## Rozwiązanie

1. „Wersja demonstracyjna” dziedziczy `en` z elementu `html`, choć jest po polsku. „Instrukcja” dziedziczy `es` z akapitu, choć też jest po polsku. Hiszpański znacznik jest potrzebny, ale został ustawiony na zbyt szerokim fragmencie.
2. Domyślny język ma być polski (`<html lang="pl">`), a zmiana na hiszpański powinna obejmować tylko cytat, np. `<p>Instrukcja: «<span lang="es">Abra la ficha</span>».</p>`. Równoważne oznaczenie cytatu także jest poprawne.
3. Po zapisie sprawdź wyrenderowany DOM: `html[lang=pl]` i `lang="es"` wyłącznie na cytacie. W przeglądarce z czytnikiem i głosami dla obu języków sprawdź polski wstęp, hiszpański cytat oraz powrót do polskiego tłumaczenia. Brak zmiany głosu to obserwacja z jednej konfiguracji. Sprawdź dostępne głosy i ustawienia; sama obserwacja nie dowodzi usunięcia poprawnego atrybutu.

## Kryteria (8 pkt)

- 2 pkt: po 1 pkt za poprawne wskazanie `en` dla pierwszego akapitu i `es` dla słowa „Instrukcja”.
- 1 pkt: poprawny język domyślny `pl`.
- 2 pkt: `es` ograniczony do hiszpańskiego cytatu (1 pkt) i zachowana polska treść i funkcja akapitu (1 pkt).
- 1 pkt: sprawdzenie faktycznego DOM po zapisie, nie tylko kodu przed zapisem.
- 1 pkt: próba odsłuchu w obu językach z powrotem do polskiego.
- 1 pkt: brak zmiany głosu nie jest sam w sobie dowodem błędu HTML; podano sprawdzenie ustawień lub głosów.

Nie przyznawaj punktu za samą kursywę zamiast oznaczenia języka. Oceniaj rozumienie zakresu oznaczenia, nie wybór konkretnej pary znaczników.

Źródła: [W3C: Language of Page](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html) i [Language of Parts](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html).
