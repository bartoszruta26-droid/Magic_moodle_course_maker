# Zadanie 107. Przewijanie między kartami a czytanie jednej karty

**Cel:** zastosujesz WCAG 2.2, kryterium 1.4.10 (AA), do przewijanych poziomo kart na stronie projektu końcowego. Maksymalnie **8 punktów**.

## Przypomnienie i przykład

Na stronie przewijanej pionowo sprawdź układ przy szerokości 320 pikseli CSS. Osobno oceń przejście do następnej karty i czytanie treści już wybranej karty. Przykład: przesuwasz pasek kart do „Tygodnia 2”; po ustawieniu tej karty na ekranie cały tekst zawija się i można go przeczytać bez kolejnego ruchu w bok. To może spełniać warunek przeformatowania w tym fragmencie.

## Zadanie

W fikcyjnym projekcie edukacyjnym strona ma zwykłe pionowe przewijanie, a trzy panele z ćwiczeniami znajdują się w poziomo przewijanym pasku. Testujesz okno o szerokości dokładnie 320 pikseli CSS.

1. **A:** panel zajmuje 320 pikseli CSS łącznie z obramowaniem i odstępami. Po ustawieniu na ekranie widzisz cały wiersz; wszystkie zdania i przyciski pozostają dostępne. Do kolejnego panelu przesuwasz pasek w bok. Czy w tym fragmencie ruch w bok oznacza naruszenie 1.4.10? Wyjaśnij. **(2 pkt)**
2. **B:** właściwa treść panelu ma 320 pikseli CSS, a panel ma dodatkowo po 12 pikseli odstępu wewnętrznego po obu stronach. Tekst nie mieści się w oknie po ustawieniu panelu na początku; aby przeczytać niektóre wiersze, trzeba przesuwać w bok. Oblicz łączną szerokość bez obramowania i zaproponuj poprawkę bez ukrywania treści. **(4 pkt)**
3. **C:** twórca pozostawił szeroki panel, ale zablokował jego dalsze przewijanie. Ostatnie słowa instrukcji są ucięte i nie ma ich w innym miejscu. Oceń poprawkę. **(2 pkt)**
