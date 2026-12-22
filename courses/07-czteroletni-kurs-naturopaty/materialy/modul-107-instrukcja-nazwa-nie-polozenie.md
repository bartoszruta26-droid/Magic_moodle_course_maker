# Moduł 107. Gdzie kliknąć, gdy „po prawej” nie pomaga?

**Cel:** przepisać instrukcję do kursu tak, by można było z niej skorzystać bez rozpoznawania wyglądu, miejsca lub dźwięku.

## Teoria
WCAG 2.2, kryterium 1.3.3, dotyczy instrukcji obsługi treści. Pozycja, kształt i dźwięk mogą być dodatkowymi wskazówkami, ale nie powinny być jedynym sposobem rozpoznania właściwego elementu lub momentu działania. Posłuż się nazwą, która naprawdę występuje w interfejsie, i nazwij krok lub stan tekstem. To, że przycisk ma dostępną nazwę, nie poprawia jeszcze instrukcji, która tej nazwy w ogóle nie podaje.

## Przykład rozwiązany
W fikcyjnej karcie projektu ekran zaczyna od dwóch działań: „Zapisz szkic” i „Wyślij do oceny”. Polecenie „Naciśnij okrągły przycisk po prawej” nie wystarcza: po zmianie szerokości przyciski układają się jeden pod drugim, a czytnik nie potrzebuje ich kształtu. Zastępuję je zdaniem „Jeśli chcesz później wrócić do pracy, wybierz «Zapisz szkic»”. Mogę dodać, gdzie przycisk jest na szerokim ekranie, ale samo zdanie działa bez tej wskazówki.

## Zadanie
W ćwiczeniu z fikcyjnym formularzem widnieje polecenie: „Po sygnale wybierz trójkąt po lewej”. Dźwięk oznacza ukończenie sprawdzenia, a ikonę kontrolki opisano tylko graficznie. Uczestnik ma przejść do listy uwag. Zmień instrukcję i wskaż, co trzeba dodać w interfejsie, by instrukcja była wykonalna także bez obrazu przycisku i bez dźwięku.

## Odpowiedź i uzasadnienie
Przykład: „Gdy pojawi się komunikat «Sprawdzenie zakończone», wybierz «Otwórz listę uwag»”. W interfejsie dodaj taki tekstowy stan i nazwij kontrolkę zgodnie z instrukcją, najlepiej widoczną etykietą, która jest też jej dostępną nazwą. Samo przepisanie zdania na „kliknij Otwórz listę uwag” nie wystarczy, jeśli w interfejsie nie ma tej nazwy. Sam dźwięk nadal nie mówi wszystkim, kiedy działać. Po zmianie sprawdź wykonanie kroku przy wyłączonym dźwięku, bez polegania na kolorze i po zmianie układu; osobno przetestuj, czy technologia asystująca otrzymuje nazwę i komunikat.

To ćwiczenie projektowe, nie potwierdzenie zgodności gotowego kursu. [W3C: WCAG 2.2, instrukcje niezależne od cech sensorycznych](https://www.w3.org/WAI/WCAG22/Understanding/sensory-characteristics.html).
