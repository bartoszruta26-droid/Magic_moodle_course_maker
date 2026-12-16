# Moodle 4.1: tag jako filtr wewnątrz zakresu kategorii

**Cel:** w fikcyjnej kopii quizu endokrynologii odróżnić rozszerzenie zakresu o podkategorie od zawężenia puli tagiem. W kategorii A są pytania P (tag „próba”) i Q (bez tagu). W podkategorii A1 są R (tag „próba”) i S (bez tagu). W niezależnej kategorii B jest T z tagiem „próba”. Wszystkie pytania są dostępne, a quiz losuje jedno.

| Ustawienie pozycji losowej | Pula do sprawdzenia |
| --- | --- |
| A bez podkategorii, bez tagu. | P i Q. |
| A z podkategoriami, bez tagu. | P, Q, R i S. |
| A z podkategoriami, tag „próba”. | P i R. T ma ten sam tag, ale jest poza zakresem. |
| A bez podkategorii, tag „próba”. | Tylko P. Tag nie dodaje pytań z podkategorii. |

**Klucz (5 punktów):** po 1 punkcie za każdą pulę. Dodatkowy punkt: wytłumacz, że pytanie musi pasować zarówno do zakresu kategorii, jak i do wybranego tagu. Jedno losowanie nie dowodzi kompletności puli. Sprawdź najpierw ustawienia pozycji i dane w banku.

Źródła: [MoodleDocs 4.1, Quiz question tags](https://docs.moodle.org/401/en/Building_Quiz#Quiz_question_tags) i [formularz pytań losowych Moodle 4.1](https://github.com/moodle/moodle/blob/MOODLE_401_STABLE/mod/quiz/addrandomform.php). To plan odbioru z dokumentacji i kodu, bez zmian banku i bez uruchamiania quizu.
