# Semestr VIII · Moduł 107: etykieta pola a jego cel zapisany w kodzie

**Cel:** w fikcyjnej karcie zapisów odróżnisz widoczną nazwę pola, typ danych i cel, który przeglądarka może odczytać z kodu. Nie wpisuj rzeczywistych danych.

## Teoria

„Twój e-mail” to etykieta dla człowieka. `type="email"` mówi przeglądarce, jakiego rodzaju wartości oczekuje pole, ale nie mówi, czy chodzi o adres użytkownika, czy o adres innej osoby. Przy popularnych danych o osobie wypełniającej formularz, których cel jest ujęty w wykazie WCAG, kryterium 1.3.5 wymaga zapisania celu w sposób odczytywalny przez program, jeśli technologia to umożliwia. W HTML służą do tego standardowe wartości, np. `autocomplete="email"` dla własnego adresu e-mail i `autocomplete="given-name"` dla własnego imienia. Nadal zostaw czytelną etykietę. To, czy przeglądarka faktycznie wyświetli sugestię, zależy m.in. od jej ustawień i zapisanych danych; nie jest testem tego kryterium.

## Przykład rozwiązany

W fikcyjnym formularzu mamy „Twój e-mail” i „E-mail osoby, której polecasz warsztat”. Oba pola mogą mieć `type="email"`. W pierwszym dodaj `autocomplete="email"`. Drugie w opisanej makiecie dotyczy innej osoby, więc nie podlega temu samemu wymaganiu o rozpoznaniu celu danych użytkownika. Nie używaj tam tego znacznika jako sposobu na podstawienie adresu uczestnika. Sam napis „Twój e-mail” nie zastępuje oznaczenia w kodzie.

## Ćwiczenie samodzielne

Fikcyjna karta ma trzy pola: (A) „Twoje imię”, (B) „Twoje nazwisko”, (C) „Tytuł projektu”. W każdym ustawiono `type="text"`. Dopasuj potrzebne wartości `autocomplete`, wskaż pole poza zakresem opisanego wymagania i powiedz, czy brak podpowiedzi w czystym profilu przeglądarki oznacza niezgodność. Nie zmieniaj etykiet.

## Odpowiedź i uzasadnienie

A: `given-name`; B: `family-name`. Oba pola zbierają określone dane o uczestniku, lecz wspólny typ „tekst” nie rozróżnia ich celu. C: nie dobieraj znacznika danych osobowych do tytułu projektu; nie jest to jeden z wymienionych celów dla danych użytkownika. W czystym profilu może nie być nic do podpowiedzenia. W tej próbie sprawdź, czy kod ma poprawne wartości i czy odpowiadają temu, czego żąda widoczna etykieta. To sprawdzenie jednej cechy makiety, nie audyt całego formularza.

Źródło: [W3C, WCAG 2.2, wyjaśnienie kryterium 1.3.5](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html).
