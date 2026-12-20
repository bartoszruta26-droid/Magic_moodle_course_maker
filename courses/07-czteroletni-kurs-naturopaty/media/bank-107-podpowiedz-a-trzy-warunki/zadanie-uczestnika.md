# Moduł 107. Czy podpowiedź umie zaczekać i ustąpić?

**Cel:** sprawdź, czy podpowiedź pojawiająca się po najechaniu lub uzyskaniu fokusu jest dostępna na podstawie zachowania, nie wyglądu.

## Przypomnienie

WCAG 2.2, 1.4.13 (AA), rozróżnia trzy warunki. Podpowiedź, która zasłania lub zastępuje istotną treść i nie jest komunikatem o błędzie pola, trzeba móc zamknąć bez przesuwania wskaźnika lub fokusu. Jeżeli podpowiedź pojawia się po najechaniu, wskaźnik musi dać się przesunąć na jej treść bez zniknięcia. Podpowiedź ma pozostać do ustania wyzwalacza, zamknięcia przez użytkownika lub utraty aktualności.

## Rozwiązany przykład

Podpowiedź „Skróty pracy z arkuszem” wyświetla się obok kontrolki i nie zasłania żadnej treści. Nie ma przycisku zamykania, ale pozostaje widoczna po przesunięciu wskaźnika na jej treść i nie wygasa, gdy jest używana. W tym przykładzie brak zamykania nie obala kryterium, bo nie zasłania treści. Dwa pozostałe warunki trzeba sprawdzić niezależnie.

## Zadanie (8 pkt)

W trzech fikcyjnych widokach kursu są podpowiedzi dodane przez autora strony, nie przez przeglądarkę. Żadna nie jest komunikatem o błędzie pola.

| Widok | Zaobserwowane zachowanie |
| --- | --- |
| A | Podpowiedź zasłania instrukcję. Esc ją zamyka bez zmiany fokusu. Znika, gdy wskaźnik przechodzi z kontrolki na podpowiedź. Poza tym nie ma limitu czasu. |
| B | Podpowiedź zasłania instrukcję. Można na nią najechać, nie wygasa samoczynnie, ale zamyka się dopiero po odsunięciu wskaźnika lub przeniesieniu fokusu. |
| C | Podpowiedź nie zasłania ani nie zastępuje niczego. Można na nią najechać, ale po 3 sekundach znika, mimo że wskaźnik nie odszedł, a informacja jest aktualna. |

W każdym widoku nazwij niespełniony warunek i wskaż poprawkę. Dla B opisz próbę klawiaturą, która sprawdzi zmianę.
