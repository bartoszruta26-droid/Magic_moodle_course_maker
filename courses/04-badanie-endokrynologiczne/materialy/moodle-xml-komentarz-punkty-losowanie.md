# Moodle XML: komentarz do odpowiedzi, punktacja i losowanie

**Cel:** porównywać trzy niezależne cechy pytania jednokrotnego wyboru w dwóch eksportach z fikcyjnego banku kursu endokrynologii. Przykład nie dotyczy wiedzy klinicznej ani konfiguracji działającego kursu.

Wersja wyjściowa: odpowiedź „Zapis A” ma `fraction="100"` i komentarz „Sprawdź pole A”; „Zapis B” ma `fraction="0"`. Pole `shuffleanswers` ma wartość `0`. W poniższych wersjach wszystko, czego nie podano w tabeli, pozostaje bez zmian.

| Wersja | Zmiana | Co odnotować w przeglądzie |
| --- | --- | --- |
| A | Komentarz do „Zapis A” brzmi „Porównaj oba pola”. | Zmieniła się treść informacji zwrotnej, nie punktacja ani ustawienie losowania. |
| B | `fraction` dla „Zapis A” zmienia się na 0, a dla „Zapis B” na 100. | Zmieniła się punktacja obu odpowiedzi. Zachowany komentarz nie potwierdza, że klucz pozostał taki sam. |
| C | `shuffleanswers` zmienia się na `1`. | Zmieniło się ustawienie mieszania w definicji pytania. Nie wynika z tego, jaką kolejność wyświetli pojedyncza próba. |

**Klucz (3 punkty):** po 1 punkcie za wskazanie zmienionej cechy w każdym wierszu, bez przypisywania zmiany pozostałym cechom. Przy porównywaniu dopasuj odpowiedzi po ich jednoznacznej treści, nie po literze albo pozycji. Jeśli treść jest identyczna dla dwóch opcji, zanotuj, że samo dopasowanie po tekście nie wystarcza.

**Próba w kopii testowej:** wyeksportuj pytanie przed zmianą i po niej, sprawdź `answer/@fraction`, `answer/feedback` i `shuffleanswers`. Podgląd w kopii służy do sprawdzenia prezentacji, a nie do wnioskowania o ustawieniu na podstawie jednej wylosowanej kolejności.

Źródło: [MoodleDocs 4.1: pytania wielokrotnego wyboru w Moodle XML](https://docs.moodle.org/401/en/Moodle_XML_format#Multiple_choice). Zgodność pól sprawdzono w dokumentacji; nie importowano pytań ani nie zmieniano Moodle.
