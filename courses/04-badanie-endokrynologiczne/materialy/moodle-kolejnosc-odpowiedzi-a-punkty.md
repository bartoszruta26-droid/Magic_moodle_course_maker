# Moodle XML: kolejność wariantów a punktacja odpowiedzi

**Cel:** porównać dwa eksporty fikcyjnego pytania z banku endokrynologii nie tylko według kolejności wpisów `answer`. W tym ćwiczeniu skróty P i W oznaczają dwie rozłączne treści, „data pobrania” oraz „data wydania”. Liczba po dwukropku to atrybut `fraction` przy konkretnej odpowiedzi, a nie liczba punktów całego quizu.

| Przykład | Eksport A | Eksport B | Wniosek |
| --- | --- | --- | --- |
| A | P:100, W:0 | W:0, P:100 | Kolejność jest inna, ale punktacja przypisana każdej treści jest identyczna. |
| B | P:100, W:0 | P:0, W:100 | Nie zmieniła się kolejność; zmieniła się punktacja obu odpowiedzi. |
| C | P:100, W:0 | W:100, P:0 | Zmieniły się zarówno kolejność, jak i punktacja przypisana do treści. |

**Klucz (3 punkty):** po 1 punkcie za odrębną ocenę kolejności i punktacji w każdym wierszu. Nie porównuj tylko listy samych liczb. Przed uznaniem równoważności całego pytania sprawdź także format treści, informacje zwrotne i ustawienie mieszania odpowiedzi. Różnica samej kolejności nie dowodzi, że uczestnik zawsze zobaczy inną kolejność.

**Źródło:** [MoodleDocs 4.1, format Moodle XML](https://docs.moodle.org/401/en/Moodle_XML_format), znaczniki odpowiedzi oraz atrybut `fraction`. To karta porównawcza, nie plik do importu. Banku na żywo nie zmieniano.
