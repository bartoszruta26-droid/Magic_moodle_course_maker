# Moduł 107. Wielkość obszaru klikalnego a odstęp między kontrolkami

**Cel:** Na planie fikcyjnej lekcji ustalisz, czy małe przyciski spełniają warunek odstępu z WCAG 2.2, i zaproponujesz poprawkę.

Uzupełnienie [modułu 107](../course.md). Używamy kartki w kratkę. Jeden kwadrat oznacza jeden piksel CSS, nie fizyczny piksel ekranu.

## Teoria

Obszar klikalny to powierzchnia, na której można uruchomić przycisk. Może być większy niż widoczna ikona. Kryterium WCAG 2.2 2.5.8 przyjmuje co do zasady minimum 24 × 24 piksele CSS dla celu obsługi wskaźnikiem. Mały przycisk może spełnić wyjątek dotyczący odstępu, jeżeli sąsiednie cele nie leżą zbyt blisko.

Na ćwiczeniowym planie narysuj okrąg o średnicy 24 pikseli CSS wokół środka każdego zbyt małego celu. Sprawdź, czy obszar tego okręgu nie przecina innego celu lub okręgu innego małego celu. W ćwiczeniu nie rozpatrujemy innych wyjątków, np. odsyłaczy w zdaniu.

## Przykład rozwiązany

Dwa kwadratowe przyciski w pasku lekcji mają po 20 × 20 pikseli CSS. Ich środki są na tej samej wysokości i leżą 30 pikseli od siebie. Dwa okręgi o promieniu 12 mają między sobą 6 pikseli przerwy (30 − 24), więc nie zachodzą na siebie. Przy tych założeniach przyciski korzystają z wyjątku dotyczącego odstępu.

## Zrób samodzielnie

W każdym wariancie przyciski są kwadratowe, ich środki są na tej samej wysokości i nie ma innych kontrolek w pobliżu.

1. Przyciski mają po 20 × 20 pikseli CSS, a środki dzielą 22 piksele. Czy odstęp wystarcza?
2. Jeden przycisk ma 20 × 20 pikseli CSS, drugi 24 × 24. Środki dzieli 25 pikseli. Czy okrąg małego celu przecina większy przycisk? Co się zmieni, gdy środki będą oddalone o 23 piksele?
3. Zaproponuj zmianę wariantu 1, która nie wymaga powiększenia widocznej ikony.

## Odpowiedź i uzasadnienie

1. Nie. Okręgi o promieniach 12 zachodzą na siebie, bo 22 < 24.
2. Przy 25 pikselach bliższa krawędź większego przycisku jest 25 − 12 = 13 pikseli od środka mniejszego. Okrąg sięga 12, więc nie dochodzi do krawędzi. Przy 23 pikselach krawędź jest w odległości 11: okrąg przecina większy cel.
3. Można zwiększyć odstęp między środkami do 30 pikseli CSS. Można też powiększyć oba obszary klikalne do 24 × 24 i rozsunąć je tak, aby się nie nakładały, pozostawiając ikony bez zmian. To sprawdzenie jednego warunku, nie ocena całej strony.

**Źródło:** [W3C: Understanding WCAG 2.2 SC 2.5.8, Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
