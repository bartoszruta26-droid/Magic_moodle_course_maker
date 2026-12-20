# Moduł 107. Większe odstępy tekstu bez utraty treści i działania

**Cel:** Obliczysz odstępy do próby WCAG i rozpoznasz różnicę między dodatkowym wierszem a utratą treści lub przycisku.

Zadanie na fikcyjnej karcie lekcji, **8 punktów**.

## Teoria i przykład

[WCAG 2.2, 1.4.12 Odstępy w tekście (AA)](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) wymaga, aby po jednoczesnej zmianie czterech odstępów nie zniknęła treść ani funkcja. Nie jest to nakaz, by strona miała takie ustawienia domyślnie. W próbie nie zmieniamy wielkości pisma ani innych stylów.

Dla pisma 16 px jednostkowe mnożniki **1,5; 2; 0,12; 0,16** dają minimalnie **24 px wysokości wiersza, 32 px po akapicie, 1,92 px między literami i 2,56 px między wyrazami**. Karta może zrobić się wyższa. Dodatkowy wiersz nie jest błędem, jeśli cała zawartość i kontrolki pozostają użyteczne.

## Zadanie

Karta ćwiczenia używa pisma 20 px. Po zmianie odstępów są trzy wyniki:

| Karta | Obserwacja |
| --- | --- |
| A | Opis zawija się na trzy wiersze; wszystko można przeczytać, a przycisk „Sprawdź” działa. |
| B | Ostatni wiersz znika pod dolną krawędzią pola o stałej wysokości. |
| C | Treść jest widoczna, ale dolny przycisk znajduje się poza obciętym kontenerem i nie da się go użyć. |

1. Oblicz cztery minimalne wartości do próby dla pisma 20 px. Podpisz każdą.
2. Oceń A, B i C oddzielnie. Wskaż, co dokładnie traci użytkownik, jeśli karta nie przechodzi próby.
3. Zaproponuj jedną zmianę układu, która może naprawić B i C bez zmniejszania odstępów.
4. Czy ta próba wymaga zmiany wartości domyślnych i dowodzi zgodności całego kursu?
