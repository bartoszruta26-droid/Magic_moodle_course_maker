# Moduł 107. Język strony a język cytatu

**Cel:** dobierz oznaczenie języka głównego i obcojęzycznego fragmentu lekcji. Maksymalnie 8 punktów.

## Teoria

WCAG 2.2, 3.1.1 (A), wymaga, aby domyślny język strony był możliwy do ustalenia przez oprogramowanie. Kryterium 3.1.2 (AA) obejmuje też obcojęzyczne fragmenty. Są wyjątki, m.in. dla nazw własnych i terminów technicznych. W HTML domyślny język ustala zwykle atrybut `lang` na elemencie `html`, a zmianę języka oznacza się na elemencie zawierającym konkretny fragment. Widoczna etykieta „po angielsku” nie zastępuje oznaczenia, które technologia wspomagająca może odczytać.

## Rozwiązany przykład

Na polskiej stronie projektu pojawia się niemieckie zdanie „Bitte lesen Sie die Hinweise.” Domyślny język strony pozostaje `pl`. Oznaczenie `lang="de"` dodajemy do elementu zawierającego niemieckie zdanie, bez zmieniania języka dalszych polskich instrukcji.

## Zadanie

Na polskiej stronie kursu między polskimi instrukcjami są pełne angielskie zdanie „Check both observations before comparing them.” oraz osobna nazwa własna „North View Lab”. Wskaż (1) język strony; (2) oznaczenie angielskiego zdania; (3) czy nazwę własną trzeba osobno oznaczyć zgodnie z 3.1.2; (4) co sprawdzisz po zapisaniu lekcji w Moodle, jeśli edytor może zmienić znaczniki.

Źródła: [W3C: język strony](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html) i [W3C: język części](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html).
