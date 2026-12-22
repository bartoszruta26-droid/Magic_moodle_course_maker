# Klucz prowadzącego: dwa błędy formularza (8 pkt)

1. „Nie oddano pracy: 2 błędy”. Linki: „Tytuł projektu: wpisz tytuł” i „Liczba stron: wpisz liczbę całkowitą od 1 do 8”. Każdy prowadzi do odpowiedniego pola.
2. Enter na drugim linku przenosi fokus do „Liczby stron”. Czytnik powinien mieć dostęp do etykiety, stanu niepoprawności oraz wskazówki; sam fokus nie wiąże opisu z polem. Przykład powiązania: `aria-describedby` wskazujące identyfikator tekstu błędu.
3. „Nie oddano pracy: 1 błąd” i tylko pierwszy link. Pole „Liczba stron” zachowuje 4 i nie ma już starego błędu; „Uzasadnienie” zachowuje cały poprawny tekst.
4. Klawiatura: Tab do drugiego linku i Enter; fokus jest w polu liczby i można od razu je edytować. Czytnik: po aktywacji linku sprawdzić, czy podczas odczytu pola można odczytać instrukcję „od 1 do 8”, a po poprawie i ponowieniu znika stary opis błędu.

## Kryteria
- 2 pkt: 1 pkt za nagłówek informujący o wyniku i liczbie błędów, 1 pkt za dwa nazwane linki z instrukcją, które prowadzą do właściwych pól.
- 2 pkt: 1 pkt za fokus na właściwym polu po Enter, 1 pkt za odróżnienie fokusu od programowo dostępnej wskazówki.
- 2 pkt: 1 pkt za aktualizację podsumowania i usunięcie nieaktualnego błędu, 1 pkt za zachowanie obu poprawnych pól.
- 2 pkt: po 1 pkt za próbę klawiaturą i czytnikiem z konkretnym przewidywanym rezultatem.

Akceptuj równoważne komunikaty. To zadanie sprawdza projekt i plan próby, nie potwierdza zgodności działającej witryny.
