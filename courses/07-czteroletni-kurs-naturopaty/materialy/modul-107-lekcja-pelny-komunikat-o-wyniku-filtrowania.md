# Moduł 107. Czy wynik filtrowania dotarł do uczestnika?

**Cel:** uczestnik odróżnia dynamiczny komunikat o wyniku od samej listy wyników i potrafi zaplanować próbę z klawiaturą i czytnikiem ekranu.

## Teoria

Po użyciu filtra lista może zmienić się bez przeładowania strony i bez przeniesienia fokusu. Sama lista nie jest komunikatem o stanie. Krótka informacja o tym, że wyszukiwanie trwa, zakończyło się lub nic nie znalazło, jest takim komunikatem, o ile nie powoduje zmiany kontekstu. Kryterium WCAG 2.2 4.1.3 (AA) wymaga, aby technologia asystująca mogła przedstawić tę informację bez nadawania jej fokusu. W HTML jednym ze sposobów jest aktualizowanie całej frazy w już istniejącym obszarze z `role="status"`. Nie trzeba zmuszać użytkownika do przeskakiwania do licznika.

## Przykład rozwiązany

W fikcyjnym katalogu ćwiczeń filtr „Pomiary” zwraca cztery pozycje, a filtr „Brak przypisania” nie zwraca żadnej. Jeżeli obok opisu „Wyniki filtrowania” zmienia się wyłącznie liczba, usłyszenie samego „0” bez kontekstu nie wyjaśnia wyniku. Projekt A odświeża wyłącznie liczbę, a potem przestawia fokus na pustą listę. Projekt B pozostawia fokus na przycisku „Filtruj” i podaje kolejno „Znaleziono 4 ćwiczenia” oraz „Nie znaleziono ćwiczeń”. Projekt B realizuje cel przykładu: przekazuje znaczenie wyniku, także zera, bez przerywania nawigacji. Same pozycje są nadal dostępne jako zwykła lista.

## Praktyka samodzielna

Oceń trzy zapisy z odbioru fikcyjnych prototypów. Który zapis pozwala zaliczyć próbę i dlaczego?

1. Na ekranie widać „Nie znaleziono ćwiczeń”. Fokus pozostaje na przycisku, ale czytnik niczego nie ogłasza.
2. Czytnik oznajmia „Znaleziono 3 ćwiczenia” oraz „Nie znaleziono ćwiczeń” po dwóch kolejnych filtrowaniach. Fokus pozostaje na przycisku.
3. Po filtrowaniu czytnik mówi „3”. Po drugim filtrowaniu nie ma komunikatu i pojawia się pusta lista. Fokus pozostaje na przycisku.

Dopisz do projektu końcowego próbę z dwoma filtrami: jednym dającym wyniki, drugim dającym zero. W protokole zapisz zestaw przeglądarka–czytnik, słyszaną treść i miejsce fokusu przed oraz po każdej aktualizacji.

## Odpowiedź i uzasadnienie

Tylko zapis **2** potwierdza w tej próbie komunikat z kontekstem dla obu stanów bez przejęcia fokusu. Zapis **1** potwierdza tekst widoczny, ale nie jego ogłoszenie. Zapis **3** potwierdza jedynie odczyt liczby bez znaczenia i nie sprawdza skutecznego przekazania pustego wyniku. Próba nie dowodzi zgodności całego kursu; obejmuje dwa wyniki w określonym środowisku.

Źródło: [W3C, Understanding Success Criterion 4.1.3: Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html).
