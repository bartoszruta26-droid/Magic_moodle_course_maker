# Moduł 107. Czy lekcja nadal działa przy powiększeniu tekstu?

**Cel:** sprawdzisz na makiecie, czy powiększenie tekstu pozwala przeczytać instrukcję i ukończyć ćwiczenie.

## Teoria

Osoba słabowidząca może powiększyć tekst w przeglądarce. Kryterium WCAG 2.2 **1.4.4 Zmiana rozmiaru tekstu** wymaga, aby dało się powiększyć tekst do 200% bez technologii asystującej i bez utraty treści lub funkcji (z wyjątkami dla napisów do materiałów i obrazów tekstu). Zmiana łamania wierszy nie jest utratą treści. Nie wystarczy natomiast, że litery się powiększą, jeśli część instrukcji przytnie się w ramce lub przycisk przestanie działać. Oddzielnie ocenia się dopasowanie układu do wąskiego widoku (1.4.10).

## Rozwiązany przykład

W fikcyjnej lekcji „Zaplanuj obserwację” przy 100% widać całe zdanie „Wybierz dwie cechy i zapisz wynik”. Po powiększeniu do 200% ramka o stałej wysokości pokazuje jedynie „Wybierz dwie cechy”; końcówki nie da się odsłonić. Utracono treść, nawet gdy przycisk „Zapisz” pozostał dostępny. Po zmianie ramka rośnie razem z zawartością: tekst zajmuje trzy wiersze, można odczytać całe polecenie i zapisać odpowiedź. To naprawia zaobserwowany problem, ale nie dowodzi dostępności całej lekcji.

## Zadanie

Porównaj dwie makiety. W A przy 150% i 200% przyciski zawijają się do kolejnego wiersza, zachowują pełne etykiety, a przesłanie odpowiedzi działa. W B przy 150% nagłówek przykrywa pole odpowiedzi, którego nie można użyć; przy 200% układ przeskakuje i pole znów działa. Która makieta przechodzi opisaną próbę? Podaj konkretną poprawkę i sposób ponownego sprawdzenia B.

## Odpowiedź i uzasadnienie

A przechodzi opisaną próbę: zmiana układu nie usunęła informacji ani funkcji. B nie przechodzi, bo w zakresie powiększeń aż do 200% traci się możliwość wykonania zadania przy 150%. Można usunąć nakładanie się nagłówka na pole, ustawiając nagłówek w zwykłym przepływie strony i pozwalając mu zwiększać wysokość. Ponów próbę przynajmniej przy 100%, 150% i 200%: odczytaj treść, wpisz odpowiedź i potwierdź jej zapis. Te trzy próby odtwarzają scenariusz, nie zastępują pełnego audytu.

Źródła: [W3C: WCAG 2.2, 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html), [W3C: WCAG 2.2, 1.4.10](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html).
