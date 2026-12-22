# Moduł 107 · Zadanie: czy po zapisaniu lekcji języki pozostały czytelne?

**Cel:** rozpoznaj, co pozostało z oznaczeń języka w opublikowanym HTML, i zaproponuj najmniejszą potrzebną poprawkę.

**Zasada:** język domyślny określa język strony, a wewnętrzny element może zmienić go dla swojej treści. Brak oznaczenia cytatu nie jest naprawiany przez kursywę.

**Rozwiązany przykład:** strona ma `<html lang="pl">`. Akapit `<p>Przykład: <q lang="fr">Ouvrez le dossier.</q></p>` ma polski wstęp i francuski cytat. Jeśli przy odczycie widnieje tylko `<q>Ouvrez le dossier.</q>`, brakuje zmiany języka tego cytatu, nawet jeśli wygląd strony się nie zmienił.

## Przypadek do rozwiązania

W fikcyjnej karcie projektu większość treści jest po polsku. Po zapisaniu edytor wyświetla poniższy HTML:

```html
<html lang="en">
  <body>
    <p>Wersja demonstracyjna.</p>
    <p lang="es">Instrukcja: «Abra la ficha».</p>
    <p>Po polsku: Otwórz kartę.</p>
  </body>
</html>
```

1. Wskaż, jaki język z oznaczeń HTML dostaje akapit „Wersja demonstracyjna”, a jaki słowo „Instrukcja”. Dlaczego co najmniej jedno ustawienie trzeba poprawić nawet wtedy, gdy już widać hiszpański znacznik?
2. Pokaż poprawiony element `html` i poprawiony akapit z cytatem. Zostaw tę samą treść.
3. Podaj po jednym sprawdzeniu technicznym i praktycznym po ponownym zapisaniu strony. Co wolno stwierdzić, jeśli czytnik ekranu nie zmienia głosu, ale kod ma poprawne oznaczenia?

Oddaj krótki opis i dwa fragmenty HTML. Maksymalnie 8 pkt.

Źródła: [WCAG 2.2, 3.1.1](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html) i [3.1.2](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html).
