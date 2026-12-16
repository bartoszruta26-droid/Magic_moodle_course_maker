# Moduł 109. Obcięcie a zaokrąglenie procentu

**Cel:** sprawdzić, jakie liczniki pasują do tej samej etykiety procentowej. Ćwiczenie do projektu końcowego ma fikcyjne dane o kartach warsztatowych; nie dotyczy wyników zdrowotnych.

Tablica pokazuje tylko całe procenty. Tryb **O** odrzuca część ułamkową, a tryb **Z** zaokrągla do najbliższej liczby całkowitej, podnosząc połówki. W obu trybach procent liczy się z całej podanej puli.

| Etykieta i pula | Tryb O: możliwy licznik | Tryb Z: możliwy licznik |
| --- | --- | --- |
| 33% z 300 kart | 99, 100, 101 | 98, 99, 100 |
| 100% z 400 kart | 400 | 398, 399, 400 |

## Zadanie i klucz

1. **33% z 300, tryb nieznany.** Możliwe są 98, 99, 100 i 101. Licznik 98 przechodzi tylko w Z, a 101 tylko w O. Nie wybieraj trybu bez dowodu.
2. **100% z 400, czy na pewno zebrano wszystkie karty?** W O tak. W Z nie: 398/400 to 99,5%, wyświetlane jako 100%. Przykład 397/400 daje 99,25%, więc odpada w obu trybach.
3. **Jak poprawić zapis w projekcie?** Obok etykiety podaj licznik, mianownik i regułę, np. „398/400 kart; 99,5%; po zaokrągleniu do pełnego procentu: 100%”. Jeśli nie masz licznika, nazwij etykietę wartością wyświetlaną i opisz jej ograniczenie.

Materiał poprzedzający: [Procent dokładny a zaokrąglony licznik](modul-109_procent_dokladny_a_zaokraglony_licznik.md).
