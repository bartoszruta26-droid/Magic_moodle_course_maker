# Moduł 109. Odtwórz tabelę z właściwej wersji danych

**Cel:** w projekcie końcowym wskazać konkretną wersję zbioru i zapisać regułę, bez której identyfikator nie wystarczy do odtworzenia wyniku.

## Teoria i rozwiązany przykład

W Zenodo DOI konkretnej wersji pozwala odnieść się do tej wersji rekordu. DOI całej kolekcji prowadzi do najnowszej wersji. Nawet przy odsyłaczu do odpowiedniej wersji pliku trzeba zapisać regułę analizy: te same wiersze można policzyć na różne sposoby. [Zenodo: wersjonowanie DOI](https://support.zenodo.org/help/en-gb/1-upload-deposit/97-what-is-doi-versioning).

Przykład: w pliku z wersji A jest 12 zaproszeń i 9 odpowiedzi. Sześć odpowiedzi spełnia warunek ćwiczenia. Liczba 6/9 = 66,7% opisuje odpowiedzi, a 6/12 = 50% opisuje wszystkie zaproszenia. Zapis „wersja A, plik z odpowiedziami” nie mówi jeszcze, który mianownik zastosowano.

## Zadanie (8 pkt)

W raporcie dyplomowym widnieje tabela „odsetek poprawnych kart wśród oddanych”. Poniższe identyfikatory są fikcyjnymi symbolami.

| Identyfikator | Co oznacza | Rozdane karty | Oddane karty | Poprawne wśród oddanych |
|---|---|---:|---:|---:|
| DOI-X | wersja użyta w raporcie | 30 | 24 | 18 |
| DOI-Y | najnowsza wersja | 40 | 32 | 20 |
| DOI-Z | kolekcja wersji | — | — | — |

1. Podaj identyfikator i wzór, który odtwarza tabelę raportu. Przyjmij fikcyjną nazwę pliku `karty.csv`.
2. Oblicz odsetek poprawnych kart wśród wszystkich rozdanych dla tej samej wersji. Czy odpowiada na pytanie z nagłówka tabeli?
3. Oblicz odsetek poprawnych wśród oddanych w wersji najnowszej i wyjaśnij, dlaczego jego inna wartość nie dowodzi błędu starej tabeli.
4. Wybierz odsyłacz do aktualizowanej kolekcji dla czytelnika, który chce znaleźć najnowszy plik, i wyjaśnij, dlaczego nie zastępuje odsyłacza z pkt 1.
