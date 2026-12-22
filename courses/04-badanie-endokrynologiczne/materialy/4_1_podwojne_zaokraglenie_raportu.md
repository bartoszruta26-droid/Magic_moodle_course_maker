# 4.1. Dwa zaokrąglenia mogą dać inną liczbę niż jedno

**Cel:** porównasz raport obliczony bezpośrednio z zapisu źródłowego i raport przeliczony z już zaokrąglonego wydruku.

## Teoria

Zaokrąglenie do jednej cyfry po przecinku z wartości źródłowej nie jest zawsze równoważne zaokrągleniu tej wartości najpierw do setnych, a potem do dziesiątych. Pierwsze zaokrąglenie może utworzyć dokładny remis, którego w źródle nie było. W tym ćwiczeniu przy remisie zachowujemy parzystą ostatnią cyfrę. Reguła dotyczy zapisu dziesiętnego, nie niepewności metody pomiarowej.

## Rozwiązany przykład

W fikcyjnym źródle jest **4,451**. Bezpośrednio do dziesiątych: **4,5**, bo 4,451 jest powyżej połowy 4,45. Pośrednio: 4,451 → **4,45** → **4,4**. Ostatni krok widzi dokładny remis, a 4 w zapisie 4,4 jest parzyste. Jeśli dostępny pozostaje tylko pośredni raport 4,45, nie da się ustalić, po której stronie połowy był odczyt źródłowy.

## Ćwiczenie samodzielne

Pierwotnie zapisano **7,349**. Przygotuj raport do dziesiątych bezpośrednio oraz na podstawie wersji pośredniej do setnych. Wyjaśnij różnicę. Następnie zapisz, co wolno stwierdzić, gdy zachowano jedynie raport **7,35**, a oryginału nie ma.

## Odpowiedź i uzasadnienie

Bezpośrednio **7,3**: liczba leży poniżej 7,35. Pośrednio **7,349 → 7,35 → 7,4**: dokładny remis rozstrzygamy na rzecz parzystej 4. Raport 7,35 nie odtwarza źródła: zarówno 7,349, jak i 7,351 zaokrąglają się do niego, a bezpośrednio do dziesiątych dają różne wyniki. Zapisz: „Odczyt do dziesiątych powstał z raportu do setnych; brak pierwotnej wartości”. Gdy pierwotny zapis jest dostępny i zamierzony format to dziesiąte, wykonaj jedno zaokrąglenie bezpośrednio z tego zapisu.

**Źródło reguły:** [NIST SP 811, dodatek B.7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors). Ćwiczenie wykorzystuje fikcyjne liczby, bez progów klinicznych.
