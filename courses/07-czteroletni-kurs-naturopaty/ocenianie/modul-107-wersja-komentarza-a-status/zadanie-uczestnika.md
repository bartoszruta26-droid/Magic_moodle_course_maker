# Moduł 107. Czy uczestnik widzi najnowszy komentarz? (8 pkt)

**Cel:** odróżnić stan udostępnienia oceny od wersji komentarza rzeczywiście odczytanej przez uczestnika.

## Teoria i przykład rozwiązany

Gdy w Moodle jest włączony obieg oceniania zadania, stan `Released` (udostępniono) oznacza etap umożliwiający uczestnikowi dostęp do oceny i informacji zwrotnej. Sama etykieta nie identyfikuje wersji komentarza odczytanej w danym momencie. W fikcyjnym przykładzie prowadzący zapisał zdanie „Uzupełnij przykład”, a po ponownym otwarciu widoku uczestnika odczytano nadal poprzednie „Uzupełnij temat”. Można potwierdzić zapis komentarza po stronie prowadzącego i odczyt starszego komentarza po stronie uczestnika. Nie znamy przyczyny rozbieżności.

## Zadanie

Poniższe obserwacje pochodzą z fikcyjnego dziennika prób. W żadnej próbie nie zmieniono oceny punktowej. Wersje v1–v2 identyfikują tekst komentarza w tym ćwiczeniu, nie są polami Moodle.

| Praca | Odczyt w widoku prowadzącego po korekcie | Stan widoczny u prowadzącego | Odczyt uczestnika po korekcie |
|---|---|---|---|
| A | v2: „Dodaj jeden przykład” | Released | otwarto ponownie i odczytano v1: „Dodaj definicję” |
| B | v2: „Opisz sposób sprawdzenia” | Released | otwarto ponownie i odczytano v2: „Opisz sposób sprawdzenia” |
| C | v2: „Uzasadnij wybór kryterium” | Released | brak obserwacji po korekcie |

1. Co potwierdzono o wersji widocznej dla A? Podaj wersję i dowód.
2. Co potwierdzono dla B? Czy potrzebna jest zmiana oceny punktowej, aby rozpoznać, że to nowy komentarz?
3. Czego nadal nie wiadomo dla C? Wyjaśnij, dlaczego etykieta Released nie zastępuje odczytu.
4. Zaproponuj bezpieczną próbę sprawdzenia C bez zmiany oceny ani wysyłania powiadomienia i nazwij dane, które trzeba porównać.

Źródło: [MoodleDocs 5.1, Assignment settings, Marking workflow](https://docs.moodle.org/501/en/Assignment_settings).
