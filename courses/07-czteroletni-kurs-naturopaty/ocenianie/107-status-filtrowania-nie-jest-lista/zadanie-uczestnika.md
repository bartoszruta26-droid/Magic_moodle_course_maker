# Moduł 107. Co ogłosić po filtrowaniu? (8 pkt)

**Cel:** odróżnisz listę wyników od komunikatu o postępie i wyniku oraz dobierzesz zachowanie fokusu.

**Przypomnienie:** w dynamicznym widoku krótki komunikat o przebiegu działania powinien być dostępny dla technologii asystującej bez przenoszenia na niego fokusu (WCAG 4.1.3). Lista pozycji nie jest takim komunikatem.

**Rozwiązany przykład:** po wyszukaniu „oddech” pojawia się „Znaleziono 4 materiały: oddech”. To status zakończenia. Cztery tytuły tworzą osobną listę. Komunikat można ogłosić przez `role="status"`, zachowując możliwość dalszego pisania w polu.

## Twoje zadanie

W fikcyjnym katalogu kursu filtr działa bez przeładowania. Uczestnik zmienia „ruch” na „ruch wieczorem”. Widok podczas pobierania nadal pokazuje 6 starych kart, a po chwili nie ma żadnego nowego wyniku.

1. Zapisz krótki komunikat w trakcie pobierania i drugi po zakończeniu. Wyjaśnij, dlaczego sześć widocznych kart nie jest wynikiem nowego filtra. (2 pkt)
2. Wskaż, której części widoku nadać mechanizm ogłaszania statusu, a której nie. Uzasadnij wybór. (2 pkt)
3. Wersja A ogłasza dopisek, nie ruszając fokusu. Wersja B po zakończeniu przenosi fokus do napisu „0 wyników”. Wybierz wersję i opisz, co powinien móc zrobić uczestnik od razu po ogłoszeniu. (2 pkt)
4. Podaj dwa mierzalne oczekiwane wyniki próby klawiaturą i czytnikiem ekranu. Nie zakładaj, że sam kod poświadcza działanie. (2 pkt)

[W3C: WCAG 2.2, 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html).
