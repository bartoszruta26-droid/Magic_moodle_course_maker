# Moduł 107. Zadanie oceniane: kiedy ruch nie może być jedyną metodą

**Cel:** ocenić dwie niezależne wymagania WCAG 2.2, 2.5.4 dla funkcji uruchamianych ruchem: alternatywną kontrolkę i możliwość wyłączenia reakcji na ruch.

## Teoria i przykład

Jeżeli potrząśnięcie urządzeniem lub gest rozpoznany przez czujnik uruchamia funkcję interfejsu, funkcja powinna być dostępna także przez zwykły element interfejsu, a reakcja na ruch powinna dać się wyłączyć. Wyjątki obejmują ruch konieczny dla samego zadania lub obsługę przez interfejs wspierający dostępność w rozumieniu kryterium.

**Przykład rozwiązany:** kurs wyświetla następną kartę po przechyleniu telefonu. Dodano przycisk „Następna karta”, ale ruchu nie można wyłączyć. Przycisk zapewnia drugą drogę, lecz nie zapobiega przypadkowemu przełączaniu karty. Oba wymagania trzeba sprawdzić osobno.

## Zadanie (8 pkt)

W fikcyjnej aplikacji kursu potrząśnięcie losuje pytanie. Jest opcja „Wyłącz reakcje na ruch”, ale po jej włączeniu nie można wylosować pytania zwykłym elementem interfejsu. Osobne narzędzie pokazowe wyświetla na bieżąco faktyczny kąt przechylenia urządzenia. To obserwacja czujnika, a nie przełączanie stron.

1. Wskaż spełniony i niespełniony warunek dla losowania (2 pkt).
2. Zaproponuj poprawkę zachowującą całą funkcję także po wyłączeniu ruchu (2 pkt).
3. Wyjaśnij różnicę między losowaniem pytania a pomiarem rzeczywistego przechyłu w kontekście wyjątku (2 pkt).
4. Podaj dwie próby: potwierdzenie alternatywy i sprawdzenie, że wyłączenie ruchu faktycznie działa (2 pkt).

[W3C: objaśnienie kryterium 2.5.4](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation.html).
