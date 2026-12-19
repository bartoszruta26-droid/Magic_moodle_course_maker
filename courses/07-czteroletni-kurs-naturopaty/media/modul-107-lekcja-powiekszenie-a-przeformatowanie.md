# Moduł 107. Większy tekst nie wystarcza, jeśli strona nie zmienia układu

**Cel:** rozpoznasz różnicę między powiększeniem tekstu a dostosowaniem układu strony i zaproponujesz poprawkę dla fikcyjnej lekcji online.

Uzupełnienie [modułu 107](../course.md). Nie testujemy działającego kursu; pracujemy na opisach papierowych makiet.

## Teoria

Powiększenie pomaga tylko wtedy, gdy nadal można przeczytać treść i użyć przycisków. Gdy widok się zwęża, akapity mogą zawinąć się do krótszych wierszy, a dwie kolumny przejść jedna pod drugą. Takie dostosowanie układu nazywa się **reflow**. Nie chodzi o to, by zmniejszyć czcionkę aż do zmieszczenia wszystkiego ani ukryć część lekcji.

[W3C: WCAG 2.2, 1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow) opisuje dla stron przewijanych pionowo widok o szerokości równoważnej 320 pikselom CSS. Tekst i funkcje mają pozostać dostępne bez konieczności przewijania strony w obie strony. Niektóre elementy, np. tabela wymagająca jednoczesnego widoku układu wierszy i kolumn, mogą wymagać dwóch wymiarów. Wyjątek nie obejmuje przez to akapitów ani przycisków wokół tabeli. Dodatkowo [kryterium 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text) dotyczy powiększania tekstu do 200% bez utraty treści i działania; spełnienie jednego kryterium nie dowodzi drugiego.

## Przykład rozwiązany

Makieta szeroka na 1 280 pikseli CSS ma instrukcję po lewej i przykład po prawej. W widoku odpowiadającym 320 pikselom oba bloki są wciąż obok siebie, więc każdą linię trzeba przewijać w prawo. Poprawka: wyświetl najpierw całą instrukcję, potem przykład i przycisk „Rozpocznij”, pozwalając zawijać tekst. Dzięki temu zwykły tekst czyta się w pionie, bez zgubienia kolejności i funkcji.

## Zrób samodzielnie

W każdej makiecie wskaż, co działa lub co trzeba poprawić na wąskim ekranie. Podaj krótki sposób sprawdzenia.

- **A:** akapity zawijają się, ale przycisk „Wyślij odpowiedź” znika przy powiększeniu.
- **B:** porównawcza tabela ma własny obszar przewijania w poziomie. Instrukcja przed tabelą, komentarz po niej i przycisk mieszczą się bez przewijania poziomego całej strony.
- **C:** strona nie ma poziomego przewijania, bo po zwężeniu część zdań jest obcięta i nie ma sposobu, by ją odczytać.

## Odpowiedź i uzasadnienie

- **A:** zawijanie działa dla akapitów, ale tracimy funkcję. Przenieś przycisk pod treść i sprawdź, czy można dokończyć wysłanie w wąskim widoku.
- **B:** to dobry kierunek dla tabeli, jeśli sens rzeczywiście zależy od dwóch wymiarów. Sprawdź, czy użytkownik może obsłużyć obszar tabeli klawiaturą i wrócić do przycisku; nie zakładaj zgodności całej strony na podstawie jednego elementu.
- **C:** brak przewijania nie wystarcza, bo tekst zniknął. Pozwól mu się zawijać i ponownie przeczytaj każdą linię po zmianie szerokości.

**Próba własna:** wybierz neutralną stronę ćwiczeniową. Zapisz, czy przy powiększeniu tekst nadal można przeczytać, czy przyciski pozostają używalne i czy ewentualne przewijanie poziome dotyczy wyłącznie uzasadnionego elementu. To sprawdzenie wybranego zachowania, nie pełny audyt dostępności.
