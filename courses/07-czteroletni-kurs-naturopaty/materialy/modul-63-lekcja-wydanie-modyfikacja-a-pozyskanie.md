# Moduł 63. Data wydania, modyfikacji i pozyskania materiału

**Cel:** rozpoznasz trzy odrębne daty w metadanych i odtworzysz, co wiadomo o materiale w dniu zamknięcia przeglądu.

## Teoria

Data formalnego wydania materiału nie jest datą jego utworzenia ani ostatniej modyfikacji. DCMI Metadata Terms rozróżnia m.in. `created`, `issued`, `modified` i `available`. Data, w której zespół pozyskał konkretną kopię, odpowiada innemu zdarzeniu. Jeżeli przegląd materiałów zamknięto w danym dniu, późniejsze pobranie starszego wydania nie dowodzi, że zespół je wtedy uwzględnił. Późniejsza aktualizacja strony nie dowodzi, że obecna treść jest identyczna z wcześniej pozyskaną kopią.

## Rozwiązany przykład

Fikcyjna karta poradnika została utworzona 1 marca, formalnie wydana 5 marca, a zespół pozyskał ją 12 marca. W przeglądzie zamkniętym 10 marca można odnotować, że data wydania jest wcześniejsza od zamknięcia, ale udokumentowane pozyskanie nastąpiło później. Nie wpisujemy jej do listy materiałów faktycznie pozyskanych do 10 marca, choć wydanie mogło być wtedy dostępne. Ocena wartości merytorycznej wymaga odrębnej pracy.

## Zadanie

Termin zamknięcia fikcyjnego przeglądu: 10 marca (włącznie). Każdy materiał ma inny identyfikator. Daty w tabeli oznaczają celowo różne zdarzenia.

| Materiał | Utworzono | Formalnie wydano | Ostatnia znana modyfikacja | Zespół pozyskał kopię |
|---|---|---|---|---|
| A | 1 III | 12 III | 12 III | 13 III |
| B | 2 III | 5 III | 6 III | 12 III |
| C | 1 III | 4 III | 14 III | 8 III (zachowano kopię) |
| D | 3 III | brak danych | 8 III | 9 III |

1. Dla każdej pozycji rozstrzygnij, czy formalną datę wydania potwierdzono do terminu zamknięcia.
2. Które pozycje na pewno pozyskano do 10 III? Która z nich wymaga wyjaśnienia daty wydania?
3. Czy obecna wersja C nadaje się jako dowód dokładnej treści uwzględnionej 10 III? Co należałoby porównać?
4. Podaj dwa osobne liczniki: wydania potwierdzone do 10 III oraz pozyskane kopie do 10 III.

## Odpowiedź i uzasadnienie

A: wydano po terminie, choć utworzono wcześniej. B: wydano przed terminem, ale pozyskano po nim. C: wydano i pozyskano przed terminem, lecz późniejsza modyfikacja nie rozstrzyga zgodności obecnej treści z zachowaną kopią. D: pozyskano przed terminem; brak daty formalnego wydania, więc ta część pozostaje nieustalona. Wykaz wydań potwierdzonych przed terminem: B i C (2); pozyskane kopie przed terminem: C i D (2). Równa liczebność nie oznacza tych samych materiałów. Dla C należy niezależnie porównać zachowaną kopię lub oznaczoną wersję z aktualną treścią; nie utożsamiać daty modyfikacji z wynikiem tego porównania.

Źródło: [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/), hasła created, issued, modified, available. Fikcyjne metadane; ćwiczenie nie potwierdza skuteczności ani bezpieczeństwa jakiejkolwiek praktyki zdrowotnej.
