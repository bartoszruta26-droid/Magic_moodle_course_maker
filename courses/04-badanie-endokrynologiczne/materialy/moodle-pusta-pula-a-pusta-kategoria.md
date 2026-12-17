# Moodle 4.1: pusta pula po filtrowaniu nie oznacza pustej kategorii

**Cel:** w fikcyjnej kopii quizu endokrynologii ustalić, dlaczego pozycja losowa nie ma żadnego dostępnego pytania. Nie zakładamy dokładnego brzmienia komunikatu Moodle ani nie zmieniamy banku na żywo.

| Fikcyjna konfiguracja | Pula | Co należy rozróżnić? |
| --- | --- | --- |
| W kategorii A są pytania P i Q. Żadne nie ma tagu „próba”; pozycja losowa wymaga tego tagu. | 0 pytań. | Kategoria nie jest pusta. Zawiódł warunek tagu. |
| W kategorii B nie ma pytań ani podkategorii; nie ma filtra tagów. | 0 pytań. | W tym przypadku pusta jest sama kategoria. |
| W A nadal są P i Q; w podkategorii A1 jest R z tagiem „próba”. Pozycja wymaga tagu, ale nie obejmuje podkategorii. | 0 pytań. | Pasujące R istnieje, lecz jest poza zasięgiem. W sprawdzanej kopii włączenie A1 do zakresu zmieniłoby pulę na {R}. |

**Klucz (4 punkty):** po 1 punkcie za rozpoznanie przyczyny w każdym wierszu. Dodatkowy punkt: w izolowanej kopii sprawdź odrębnie kategorię, podkategorie i tag, zanim zmienisz ustawienia. Sam brak wyniku nie pozwala ustalić, który warunek odrzucił pytania.

Źródła: [MoodleDocs 4.1, budowanie quizu i tagi](https://docs.moodle.org/401/en/Building_Quiz#Quiz_question_tags) oraz [formularz pytań losowych Moodle 4.1](https://github.com/moodle/moodle/blob/MOODLE_401_STABLE/mod/quiz/addrandomform.php). To plan odbioru z dokumentacji i kodu, bez uruchamiania quizu i bez edycji banku.
