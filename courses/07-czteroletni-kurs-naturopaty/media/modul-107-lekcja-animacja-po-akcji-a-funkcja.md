# Moduł 107. Treść po kliknięciu nie wymaga dekoracyjnego ruchu

**Cel:** Na podstawie makiet rozpoznasz animację wywołaną działaniem użytkownika i zaprojektujesz wersję bez zbędnego ruchu, zachowującą działanie kontrolki.

Uzupełnienie [modułu 107](../course.md). To ćwiczenie projektowe na papierze, bez uruchamiania animacji i bez zmian w Moodle.

## Teoria

Po przewinięciu strony albo wybraniu przycisku treść może się zmienić. Nie każdy ruch jest jednak potrzebny do tej zmiany. Kryterium **WCAG 2.2, 2.3.3 Animacja po interakcji (AAA)** dotyczy możliwości wyłączenia animacji ruchowej wywołanej przez użytkownika, chyba że ruch jest istotny dla działania lub przekazywanej informacji. Można całkiem zrezygnować z dekoracyjnej animacji, dodać przełącznik albo uwzględnić ustawienie systemowe ograniczające ruch.

Zwykłe przesuwanie treści razem z przewijaniem jest potrzebne, żeby dotrzeć do dalszej części strony. Dodatkowe przesuwanie ozdobnego tła w innym kierunku nie jest tym samym. Animacje zaczynające się automatycznie, bez interakcji, wymagają osobnej oceny, np. według 2.2.2.

## Przykład rozwiązany

Po wyborze „Pokaż przykład” karta obraca się i przelatuje z boku ekranu. Po wyłączeniu animacji może od razu pojawić się w tym samym miejscu, z identycznym tekstem, nagłówkiem i przyciskiem „Zwiń przykład”. Zadanie kursanta działa tak samo; usunięto tylko ruch dekoracyjny.

## Zrób samodzielnie

1. Na makiecie A przewijanie odsłania dalszy tekst, a ozdobna ikona jednocześnie przesuwa się w bok. Co powinno pozostać bez zmian, a co można wyłączyć?
2. Na makiecie B przycisk „Pokaż odpowiedź” wywołuje zbliżenie i odsłania tekst. Opisz, co ma zobaczyć osoba po wyłączeniu ruchu.
3. Na makiecie C uczestnik dobrowolnie uruchamia podgląd własnej animacji, żeby ocenić jej ruch. Czy sam ruch podglądu jest zbędny? Co dałoby się wyłączyć niezależnie od podglądu?

## Odpowiedź i uzasadnienie

1. Pozostaw **zwykłe przewijanie treści**. Wyłącz **boczne przesunięcie ikony**, które nie przekazuje informacji.
2. Odpowiedź pojawia się **bez zbliżenia**, z tą samą treścią i możliwością ponownego zwinięcia. Nie wyłączamy przycisku ani nie ukrywamy odpowiedzi.
3. **Nie, jeśli celem podglądu jest ocena właśnie tego ruchu.** Dekoracyjne przesuwanie przycisków lub tła wokół podglądu nie jest do tego konieczne. Wyjątku nie rozszerzamy na cały ekran.

Źródło: [W3C WAI, objaśnienie 2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html). Ćwiczenie nie stanowi oceny całego kursu.
