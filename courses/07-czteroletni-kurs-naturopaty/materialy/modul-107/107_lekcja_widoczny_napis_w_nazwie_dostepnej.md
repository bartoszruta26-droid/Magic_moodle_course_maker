# Moduł 107. Widoczny napis przycisku w jego nazwie dostępnej

**Cel:** sprawdzisz, czy przycisk w makiecie materiału edukacyjnego można rozpoznać po tym samym napisie wzrokowo i w informacjach udostępnianych technologiom wspomagającym.

## Teoria

Napis widoczny na przycisku i jego nazwa dostępna to dwie informacje, które mogą się różnić. Nazwę dostępną przeglądarka udostępnia m.in. narzędziom obsługi głosem. Jeżeli przycisk ma widoczny tekst, nazwa dostępna powinna go zawierać. Dobrym rozwiązaniem jest zacząć nazwę od widocznego tekstu, a dopiero potem dodać potrzebne doprecyzowanie. Opis pomocniczy nie zastępuje nazwy.

Porównuj widoczną etykietę z nazwą pokazaną w panelu dostępności przeglądarki. To sprawdza zgodność nazw; rozpoznawanie poleceń to osobna próba w narzędziu sterowania głosem.

Źródło: [W3C, WCAG 2.2, wyjaśnienie 2.5.3 „Label in Name”](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html).

## Rozwiązany przykład

W makiecie kursu przycisk pokazuje **Otwórz ćwiczenie**, lecz w panelu dostępności ma nazwę **Przejdź do zadania o etykietach**. Opisuje podobną czynność, ale nie zawiera napisu, który uczestnik widzi. Poprawiona nazwa **Otwórz ćwiczenie o etykietach** zachowuje cały widoczny napis na początku. To nie jest jeszcze dowód, że dany program rozpozna polecenie głosowe.

## Zadanie samodzielne

Porównaj trzy fikcyjne kontrolki tej samej makiety. Wskaż, które spełniają warunek zawarcia napisu w nazwie, którą poprawisz i jak zweryfikujesz zmianę bez modyfikowania prawdziwego kursu.

| Kontrolka | Widoczny napis | Nazwa dostępna | Dodatkowy opis |
|---|---|---|---|
| A | Pobierz kartę | Pobierz kartę do ćwiczenia 2 | Brak |
| B | Wróć do lekcji | Poprzedni ekran | Wróć do lekcji |
| C | Sprawdź odpowiedź | Po wykonaniu ćwiczenia: Sprawdź odpowiedź | Brak |

## Odpowiedź i uzasadnienie

A spełnia warunek i zaczyna się od widocznego napisu. B nie spełnia warunku: właściwe słowa są tylko w opisie. Zmień nazwę dostępną na **Wróć do lekcji** i odczytaj pole nazwy ponownie w makiecie. C zawiera pełny napis, więc spełnia kryterium w tym przykładzie. Dla wygody można użyć nazwy **Sprawdź odpowiedź**, a dodatkową wskazówkę przenieść do opisu. Jeśli testujesz obsługę głosem, osobno sprawdź, czy wypowiedzenie widocznej etykiety uruchamia zamierzony przycisk.
