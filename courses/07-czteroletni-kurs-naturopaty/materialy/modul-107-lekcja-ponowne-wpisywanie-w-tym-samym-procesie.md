# Moduł 107. Nie każ wpisywać drugi raz tej samej informacji

**Cel:** rozpoznasz zbędne powtórzenie w formularzu projektu końcowego i zaproponujesz sposób udostępnienia wcześniejszej odpowiedzi.

## Teoria

WCAG 2.2, kryterium 3.3.7 na poziomie A, dotyczy informacji już podanych przez użytkownika lub pokazanych mu, gdy ten sam proces znów wymaga ich wpisania. Formularz ma automatycznie uzupełnić dane albo umożliwić wybór wcześniejszej wartości. Kryterium ma wyjątki: gdy ponowne wpisanie jest niezbędne, potrzebne dla bezpieczeństwa treści lub poprzednia informacja nie jest już aktualna. Kolejny ekran nie oznacza jeszcze nowego procesu. Nie wynika z tego obowiązek przenoszenia danych między odrębnymi sesjami.

## Przykład rozwiązany

W fikcyjnym formularzu zgłoszenia projektu uczestnik wybiera temat „Czytelne wykresy”. Dwa ekrany dalej musi wpisać ten sam temat do podsumowania i nie może skopiować go z widocznej listy. Zastępujemy puste pole wartością wstępnie uzupełnioną z kroku pierwszego albo dajemy dostępny przycisk „Użyj wcześniej wybranego tematu”. Jeśli użytkownik zmieni temat na ostatnim ekranie, powinien widzieć, jaka wartość ostatecznie zostanie wysłana. Przycisk rzeczywiście wypełnia obowiązkowe pole; sam opis „podaj wcześniejszy temat” nie wystarcza.

## Ćwiczenie samodzielne

Zaznacz, gdzie trzeba udostępnić wcześniejszą wartość. W A uczestnik musi po raz drugi wpisać swój pseudonim w tym samym formularzu. W B system wcześniej pokazał kod warsztatu „P-17”, który trzeba ponownie podać w kolejnym kroku tego samego procesu; kod nadal jest ważny. W C wcześniej wybraną grupę zamknięto, więc trzeba wybrać nową. Dla A i B zaproponuj dwa różne rozwiązania i opisz, jak sprawdzisz je bez myszy.

## Odpowiedź i uzasadnienie

A oraz B są objęte kryterium: poprzednia wartość może pochodzić zarówno od uczestnika, jak i z systemu. W A uzupełnij pseudonim automatycznie i sprawdź klawiaturą, czy przed wysłaniem da się odczytać i skorygować wpis. W B daj dostępny klawiaturą wybór „Użyj P-17”; sprawdź, czy po aktywacji otrzymujesz P-17 bez ponownego pisania. C dotyczy nieaktualnej informacji: pokaż, dlaczego potrzebny jest nowy wybór, i nie podstawiaj zamkniętej grupy. To ćwiczenie o projektowaniu, nie potwierdzenie zgodności działającego kursu.

Źródło: [W3C WAI, Understanding WCAG 2.2 SC 3.3.7 Redundant Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry).
