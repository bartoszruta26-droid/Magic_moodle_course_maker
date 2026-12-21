# Moduł 107. Czy menu zachowuje względną kolejność?

**Cel:** oceń powtarzalną nawigację według WCAG 2.2, kryterium 3.2.3 (AA). Zadanie ma 8 pkt. Kurs i strony są fikcyjne.

## Teoria i przykład

Kryterium dotyczy względnej kolejności powtarzanych elementów nawigacyjnych w ramach jednego zestawu stron. Porównujemy np. czy „Spis” nadal jest przed „Pomocą”, a nie czy zajmuje ten sam numer miejsca. Zmiana kolejności zainicjowana przez użytkownika jest wyjątkiem (np. ustawienie preferowanego układu).

W dwóch widokach powtarzają się „Start → Spis → Pomoc”. W drugim między Spisem i Pomocą dodano odsyłacz „Materiały tej lekcji”. Wspólne trzy elementy nadal występują w tej samej kolejności, więc sam dodany odsyłacz nie narusza 3.2.3.

## Zadanie

Kurs ma powtarzane odsyłacze: „Spis”, „Szukaj”, „Pomoc”. Przyjmij, że tabela podaje faktyczną kolejność tych elementów na stronie, a nie tylko ich współrzędne na ekranie.

| Widok | Kolejność |
|---|---|
| A, domyślny | Spis → Szukaj → Pomoc |
| B, domyślny | Spis → Glosariusz tej lekcji → Szukaj → Pomoc |
| C, domyślny | Pomoc → Spis → Szukaj |
| D, po zmianie preferencji | Szukaj → Spis → Pomoc |

„Glosariusz tej lekcji” pojawia się tylko w B. Zmiana w C następuje sama, przy przejściu na inną stronę. W D uczestnik wybrał wcześniej „Szukaj na początku”.

1. Oceń B, C i D względem A. Wskaż, co się stało z kolejnością elementów wspólnych i jakie znaczenie ma preferencja.
2. Zaproponuj najmniejszą poprawkę C i próbę odbiorczą, która rozdziela domyślne zachowanie od zmiany użytkownika.

Źródło: [W3C WAI, WCAG 2.2, kryterium 3.2.3](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation.html).
