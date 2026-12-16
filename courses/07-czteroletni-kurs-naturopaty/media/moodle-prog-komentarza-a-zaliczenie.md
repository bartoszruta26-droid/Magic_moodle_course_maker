# Moodle 4.1: próg komentarza nie jest progiem zaliczenia

**Cel:** w fikcyjnej kopii quizu odróżnić granicę wyboru komunikatu od oceny wymaganej do zaliczenia. Quiz ma maksymalnie 10 punktów, próg zaliczenia to 6, a od 8 punktów wyświetlany jest osobny komentarz dla całego quizu. Dla niższych wyników występuje jeden wspólny komunikat. Zakładamy, że przegląd pozwala wyświetlać tę informację.

| Wariant | Wynik zaliczenia | Komunikat |
| --- | --- | --- |
| Wynik 7/10, ustawienia bez zmian. | Zaliczone. | Komunikat dla wyniku poniżej 8. |
| Wynik 7/10, granicę komentarza zmieniono z 8/10 na 7/10, a próg zaliczenia pozostawiono bez zmian. | Nadal zaliczone. | Komunikat dla wyższej grupy; 7/10 osiąga jej dolną granicę. |
| Wynik 7/10, granica komentarza pozostaje 8/10, ale próg zaliczenia podniesiono z 6/10 na 8/10. | Niezaliczone. | Nadal komunikat dla wyniku poniżej 8. |

**Klucz (3 punkty):** po 1 punkcie za odrębne ustalenie możliwości zaliczenia i komunikatu w każdym wierszu. Nie wnioskuj o zaliczeniu z samej treści wiadomości. W kopii testowej sprawdź oba ustawienia oraz wynik dokładnie na granicy.

Źródło: [MoodleDocs 4.1, ustawienia quizu: ocena potrzebna do zaliczenia i informacja zwrotna](https://docs.moodle.org/401/en/Quiz_settings). Nie uruchamiano quizu ani nie zmieniano Moodle.
