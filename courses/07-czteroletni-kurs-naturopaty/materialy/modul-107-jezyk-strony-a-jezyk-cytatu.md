# Moduł 107 · Język strony a język cytatu

**Cel:** w projekcie końcowym oznaczysz dominujący język strony oraz język obcojęzycznych fragmentów, nie zmieniając języka polskich objaśnień.

## Teoria

Strona może być po polsku, choć zawiera instrukcję w innym języku. W HTML `lang` na elemencie `html` oznacza język domyślny, a `lang` na elemencie wokół fragmentu pozwala go zmienić tylko w tym miejscu. Dzięki temu przeglądarka i oprogramowanie wspomagające mogą rozpoznać, kiedy zastosować inną wymowę. Kursywa nie oznacza języka. WCAG 2.2 rozróżnia język strony (3.1.1) i język fragmentów (3.1.2). Drugie kryterium przewiduje wyjątki m.in. dla nazw własnych, terminów technicznych i wyrazów przyswojonych przez język otaczającego tekstu.

## Rozwiązany przykład

Na polskiej stronie projektu widnieje angielska instrukcja „Open the worksheet and write your answer.” Zostaw `<html lang="pl">`, a cytat zapisz jako:

```html
<p>Instrukcja w oryginale: <q lang="en">Open the worksheet and write your answer.</q></p>
<p>Po polsku: Otwórz kartę pracy i zapisz odpowiedź.</p>
```

Polski wstęp i tłumaczenie zachowują język domyślny. Oznaczenie całego pierwszego akapitu jako angielskiego objęłoby niepotrzebnie także polski wstęp.

## Zadanie

Karta szkoleniowa jest po polsku, ale przy nazwie własnej „Fundacja Przykład” zawiera kursywą niemieckie zdanie „Lesen Sie die Anleitung.”, po którym następuje polskie tłumaczenie. Ustal język strony i fragmentu. Czy sama kursywa wystarczy? Czy trzeba oznaczyć osobno nazwę fundacji? Podaj jeden sposób kontroli po opublikowaniu w szkoleniowym środowisku testowym.

## Odpowiedź i uzasadnienie

Ustaw `lang="pl"` dla strony, a `lang="de"` na elemencie obejmującym tylko niemieckie zdanie, np. `<q lang="de">Lesen Sie die Anleitung.</q>`. Polska treść przed cytatem i po nim dziedziczy polski. Kursywę można zostawić jako wygląd, ale nie zastępuje oznaczenia języka. W tej sytuacji polska nazwa fundacji nie potrzebuje osobnego znacznika. W środowisku testowym sprawdź wygenerowany HTML po zapisaniu lekcji: czy edytor zachował oba atrybuty we właściwych miejscach? Jeśli masz czytnik ekranu z odpowiednimi głosami, dodatkowo odsłuchaj przejście polski → niemiecki → polski. Sam brak zmiany głosu nie rozstrzyga przyczyny.

Źródła: [W3C: Language of Page (3.1.1)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html) i [W3C: Language of Parts (3.1.2)](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html). Przykłady uczą kontroli dokumentu, nie potwierdzają zgodności konkretnego kursu ani jego edytora.
