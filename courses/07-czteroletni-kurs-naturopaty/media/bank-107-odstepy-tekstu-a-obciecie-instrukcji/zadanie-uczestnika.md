# Moduł 107. Odstępy użytkownika a obcięta instrukcja

**Cel:** sprawdzić, czy polska strona ćwiczenia zachowuje treść i działanie po zmianie odstępów tekstu. Zadanie: 8 punktów.

## Teoria

WCAG 2.2, kryterium 1.4.12 (AA), nie nakazuje ustawiania wszystkim tych samych domyślnych odstępów. Sprawdza zachowanie treści przy jednoczesnym ustawieniu odstępu między liniami na co najmniej 1,5 wielkości pisma, odstępu po akapitach na 2, odstępu liter na 0,12 i odstępu wyrazów na 0,16 wielkości pisma, bez zmiany innych właściwości stylu. Zawinięcie tekstu nie jest utratą treści, jeśli wszystko pozostaje czytelne i działa.

## Rozwiązany przykład

Karta „Jak oddać odpowiedź” pokazuje domyślnie całą instrukcję. Po ustawieniu czterech odstępów tekst zajmuje trzy wiersze zamiast dwóch. Karta rośnie, ostatnie zdanie nadal widać, a przycisk działa. Ta karta przechodzi opisaną próbę; nie dowodzi to zgodności całej strony.

## Zadanie

W fikcyjnym formularzu użyto pisma **20 px**. Po jednoczesnym ustawieniu minimalnych odstępów z testu:

- **A:** nagłówek przechodzi do następnego wiersza, ale jest w całości widoczny.
- **B:** karta instrukcji ma sztywną wysokość; znika końcówka „dołącz tylko jeden plik”.
- **C:** tekst przycisku „Oddaj odpowiedź” jest widoczny, lecz przycisk zasłania przycisk sąsiedni, którego nie można nacisnąć.

1. Oblicz cztery wartości testowe w pikselach i przypisz każdą do odpowiedniego odstępu.
2. Oceń A, B i C. Rozróżnij zmianę wyglądu, utratę treści i utratę działania.
3. Zaproponuj poprawkę B i C, bez cofania zwiększonych odstępów.
4. Opisz jeden test powtórny: jak sprawdzisz pełną instrukcję i działanie obu przycisków po poprawce?
