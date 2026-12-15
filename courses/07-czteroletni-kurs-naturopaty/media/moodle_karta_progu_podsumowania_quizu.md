# Moodle 4.1: próg komunikatu końcowego to nie próg zaliczenia

**Karta odbioru fikcyjnego quizu organizacyjnego.** Sprawdź kopię szkoleniową i zwykłą rolę uczestnika. Nie modyfikuj ocen kursu. Dla tej próby ustaw maksymalną ocenę 20 pkt, granicę podsumowania 60% i osobno próg zaliczenia 15 pkt (75%). W wybranym oknie przeglądu włącz podsumowanie całego quizu.

Według [MoodleDocs 4.1](https://docs.moodle.org/401/en/Quiz_settings#Overall_feedback) Moodle dobiera tekst podsumowania po zakończeniu próby według przedziałów ocen. Granicę można wpisać w procentach albo w punktach odpowiadających maksymalnej ocenie tego quizu. W tym przykładzie **60% odpowiada 12 pkt**, nie 60 pkt ani 15 pkt.

| Ocena fikcyjnej próby | Oczekiwany przedział podsumowania | Osobny próg zaliczenia |
| --- | --- | --- |
| 11/20 = 55% | Dolny: poniżej 60% | Nie osiągnięto 15 pkt |
| 12/20 = 60% | Górny: dokładnie na granicy | Nie osiągnięto 15 pkt |
| 15/20 = 75% | Górny | Osiągnięto 15 pkt |

**Tekst górnego przedziału:** „Sprawdź instrukcję następnego ćwiczenia i swój wynik w dzienniku”. Nie używaj tekstu „Zaliczone” dla całego tego przedziału, bo wynik 12 pkt jeszcze nie zalicza. Nie łącz próby z dostępnością innych aktywności, która może mieć własne reguły.

**Odbiór:** zanotuj maksymalną ocenę quizu, granicę komunikatu, osobny próg zaliczenia, okno podglądu i tekst faktycznie wyświetlony w trzech przypadkach. Sama karta nie jest wynikiem próby w Moodle.
