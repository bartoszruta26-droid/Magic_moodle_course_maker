# Moduł 107. Czy słaby fragment obrysu można doliczyć do fokusu?

**Cel:** sprawdzić wskaźnik fokusu w fikcyjnym formularzu kursu, stosując właściwe porównanie kontrastu i pole zmiany.

## Teoria i rozwiązany przykład

W [WCAG 2.2, 2.4.13 Focus Appearance (AAA)](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html) liczy się pole wskaźnika, na którym zmiana pomiędzy tymi samymi pikselami przed i po uzyskaniu fokusu ma kontrast co najmniej 3:1. To pole porównuje się z polem obwodu referencyjnego o grubości 2 pikseli CSS. Makieta zakłada wskaźniki i tło skonfigurowane przez autora, bez wyjątków od kryterium.

Przykład: pole odniesienia to 120 px² CSS. Fragmenty o zmianie 3,2:1 i 4:1 mają 75 oraz 50 px². Dodatkowy fragment 30 px² zmienia się z kontrastem 2:1 i nie liczy się. Kwalifikuje się 125 px²: w takim uproszczeniu spełniono oba warunki.

## Zadanie (8 pkt)

Dla trzech wariantów kontrolki pole obwodu odniesienia to **160 px² CSS**. Obszary w tabeli są rozłączne.

| Wariant | Rozkład pola | Uwagi |
|---|---|---|
| A | 160 px² przy 3:1; 25 px² przy 2:1 | Kontrasty względem tych samych współrzędnych przed fokusem. |
| B | 180 px² przy 2,5:1 | Obrys ma po uzyskaniu fokusu 5:1 względem sąsiedniego tła. |
| C | 85 px² przy 4:1; 80 px² przy 3,2:1 | Oba pola to części tego samego wskaźnika i pomiary tych samych współrzędnych w obu stanach. |

1. Oblicz kwalifikujące się pole dla A i oceń granicę.
2. Oceń B. Czy wartość 5:1 może zastąpić pomiar 2,5:1?
3. Oblicz kwalifikujące się pole w C i oceń warunek.
4. Zaproponuj poprawkę B i wyjaśnij, czy zgodność tej jednej kontrolki wystarcza do zadeklarowania zgodności całego kursu z WCAG.

Nie trzeba edytować strony Moodle ani uruchamiać narzędzi przeglądarki.
