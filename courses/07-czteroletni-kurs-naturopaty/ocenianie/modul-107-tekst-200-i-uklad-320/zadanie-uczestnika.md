# Moduł 107. Odbiór czytelności formularza w dwóch różnych próbach

**Cel:** rozpoznaj, czy problem dotyczy powiększenia tekstu, dopasowania układu do wąskiego widoku czy obu, i zaproponuj próbę odbioru poprawki. Maksymalnie 8 pkt.

**Przypomnienie:** 1.4.4 dotyczy powiększania tekstu do 200% bez utraty treści i działania. 1.4.10 dla typowej strony przewijanej pionowo sprawdza m.in., czy przy szerokości 320 pikseli CSS można korzystać z treści bez przewijania całej strony w dwóch kierunkach. Wyjątek może dotyczyć fragmentu, którego użycie lub sens wymaga układu dwuwymiarowego.

**Rozwiązany przykład:** w szerokim widoku przy 200% odczytano wszystko i wysłano formularz. Przy 320 px CSS opis zadania mieści się w pionie, lecz przycisk wysłania jest poza ekranem i trzeba przesunąć całą stronę w bok. Zaobserwowany problem dotyczy dopasowania układu. Sam pozytywny wynik szerokiej próby nie rozstrzyga drugiej.

## Zadanie

W fikcyjnej karcie projektu „Notatnik obserwacji” tester zapisał:

- **A, szeroki widok, tekst 175%:** nazwę pola przykrywa sąsiednia ramka; bez zmiany rozmiaru nie można odczytać całej nazwy. Przy 200% nazwa znowu jest czytelna.
- **B, 320 px CSS:** zwykła instrukcja i formularz wymagają przewijania całej strony na boki; przycisk „Zapisz szkic” jest poza widokiem.
- **C, 320 px CSS po zmianie:** instrukcja i formularz mieszczą się, po stronie można przewijać tylko pionowo. Jedynie plansza z siatką położenia symboli ma lokalne przewijanie w dwóch kierunkach; w tej makiecie zadanie wymaga porównania pozycji i obu osi.

1. Przypisz problemy A i B do odpowiednich prób. Wyjaśnij, dlaczego poprawny wygląd przy 200% nie unieważnia obserwacji A. (3 pkt)
2. Zaproponuj po jednej konkretnej poprawce dla A i B. Podaj, co zrobisz po poprawkach, aby sprawdzić nie tylko wygląd, ale też działanie. (3 pkt)
3. Czy C automatycznie oblewa próbę 1.4.10 z powodu planszy? Uzasadnij, gdzie kończy się wyjątek. (2 pkt)

[W3C: Zmiana rozmiaru tekstu](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) · [W3C: Dopasowanie układu](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html).
