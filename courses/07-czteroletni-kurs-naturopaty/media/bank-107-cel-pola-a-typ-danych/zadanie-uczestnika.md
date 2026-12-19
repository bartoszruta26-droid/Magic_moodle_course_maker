# Moduł 107. Typ danych a cel pola formularza

**Cel:** sprawdzić, czy formularz szkoleniowy przekazuje oprogramowaniu przeznaczenie pól dotyczących osoby, która go wypełnia.

## Teoria

Widoczna etykieta pomaga człowiekowi. Typ pola informuje o rodzaju danych, ale nie zawsze o tym, czyje to dane i czemu służą. WCAG 2.2, kryterium 1.3.5 (AA), dotyczy pól o użytkowniku, których przeznaczenie jest na liście standardu, gdy technologia je obsługuje. W HTML odpowiednia wartość `autocomplete` może przekazać to znaczenie. Nie oceniamy, czy dana przeglądarka faktycznie wyświetliła podpowiedź do uzupełnienia.

## Rozwiązany przykład

Pole „Twoje nazwisko” ma powiązaną etykietę oraz typ `text`, ale nie deklaruje standardowego celu. W tej prostej makiecie dodanie `autocomplete="family-name"` wskazuje, że chodzi o nazwisko osoby wypełniającej formularz. Etykieta nadal powinna pozostać. Nie wpisujemy żadnego prawdziwego nazwiska.

## Samodzielne zadanie (8 pkt)

W fikcyjnej karcie zapisów na lekcję każde pole ma powiązaną, widoczną etykietę. W tabeli podano jedyne metadane istotne dla tego ćwiczenia.

| Pole | Treść etykiety | Metadane |
|---|---|---|
| A | Twój adres e-mail | `type="email"`, bez oznaczenia celu; przeglądarka próbna coś podpowiada |
| B | Twoje imię | `type="text" autocomplete="given-name"`; przeglądarka próbna nic nie podpowiada |
| C | Telefon osoby, którą zgłaszasz (nie twój) | `type="tel"`, bez oznaczenia celu |
| D | Twój numer telefonu | `type="tel" autocomplete="email"` |

1. Dla każdego pola napisz: cel określony poprawnie, cel nieokreślony lub błędny, albo poza zakresem 1.3.5 w tej makiecie. Uzasadnij.
2. Podaj minimalną zmianę znaczników dla A i D, zachowując etykiety.
3. Wyjaśnij wyniki A i B mimo zachowania przeglądarki. Wskaż jedną praktyczną próbę bez wpisywania danych.

**Źródło:** [W3C WAI, WCAG 2.2, kryterium 1.3.5](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html).
