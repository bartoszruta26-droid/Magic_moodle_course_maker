# Moduł 107. Nie każdy komunikat powinien przerywać czytanie

**Cel:** wybierzesz sposób ogłoszenia zwykłego statusu i pilnego błędu w fikcyjnym formularzu projektu końcowego.

## Teoria

Krótki komunikat, który nie wymaga natychmiastowej reakcji, może być ogłoszony przez `role="status"`. Jest to spokojne powiadomienie, które nie powinno przerywać bieżącej wypowiedzi czytnika. `role="alert"` służy wyrazistemu, pilnemu komunikatowi i może przerwać odczyt. Nie trzeba na niego przenosić fokusu. Jeżeli błąd dotyczy konkretnego pola, trzeba również jasno wskazać to pole i sposób poprawy; sam alert tego nie zastąpi. Nie każdy błąd jest pilny i nie każdy komunikat błędu musi być alertem.

## Rozwiązany przykład

W fikcyjnym edytorze uczestnik nadaje pracy tytuł. „Zapisano szkic” to status. Przy wybraniu „Oddaj pracę” serwis informuje, że przesłanie nie powiodło się i wcześniej wpisany tekst zaraz przestanie być dostępny w tej sesji. W takiej fikcyjnej sytuacji pilny alert „Pracy nie oddano. Skopiuj tekst przed zamknięciem strony” pomaga uczestnikowi od razu zareagować. Tekst pozostaje widoczny, a fokus nie przenosi się sam do komunikatu.

## Ćwiczenie samodzielne

Zaproponuj treść i sposób ogłoszenia dwóch komunikatów:

1. Uczestnik nadal wypełnia formularz. Zapis roboczy kończy się powodzeniem w tle co kilka minut.
2. Uczestnik wybiera „Oddaj pracę”. System stwierdza, że pole tytułu jest puste; wszystkie wpisane dane pozostają dostępne. Nie ma pośpiechu, ale uczestnik musi poznać przyczynę niepowodzenia.

Jak sprawdzisz klawiaturą i czytnikiem, czy rozwiązanie pomaga, zamiast powtarzać ten sam tekst?

## Odpowiedź i uzasadnienie

1. „Zapisano szkic” w spokojnym statusie. Nie ma potrzeby ogłaszać co sekundę, przerywać odczytu ani zmieniać fokusu.
2. „Nie oddano pracy. Wpisz tytuł” w dostępnym komunikacie i widoczna wskazówka przy polu tytułu, powiązana z nim programowo. Można też kierować do pola w ramach świadomie zaprojektowanego podsumowania błędów; sam alert nie jest wymagany tylko dlatego, że zdarzył się błąd.
3. Sprawdź, czy status jest dostępny bez przerwania wpisywania. Po nieudanym oddaniu sprawdź, czy da się ustalić przyczynę, dojść do pola tytułu, poprawić wpis i ponowić bez utraty treści. Sprawdź odsłuch w używanej parze czytnik–przeglądarka, a nie samą obecność roli w kodzie.

**Źródła:** [W3C: WCAG 4.1.3, komunikaty o stanie](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html), [W3C: ARIA19, ogłaszanie błędów](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA19), [W3C: WCAG 3.3.1, identyfikacja błędu](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html).
