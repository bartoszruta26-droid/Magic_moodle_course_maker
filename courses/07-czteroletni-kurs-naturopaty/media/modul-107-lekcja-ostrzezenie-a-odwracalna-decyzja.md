# Moduł 107 · Ostrzeżenie a możliwość uniknięcia pomyłki

**Cel:** rozpoznaj, czy ekran pozwala rzeczywiście poprawić błąd przed nieodwracalną czynnością, a nie tylko o nim informuje.

## Teoria

WCAG 2.2, kryterium 3.3.4, przewiduje zabezpieczenie m.in. dla wysyłania odpowiedzi testowych i istotnego usuwania danych, którymi zarządza użytkownik. Można umożliwić cofnięcie działania, sprawdzić wprowadzane dane i dać szansę poprawy albo przed zatwierdzeniem umożliwić przegląd i korektę. Wystarczy odpowiedni mechanizm, nie wszystkie trzy naraz. To nie znaczy, że każdy zwykły zapis szkicu ma wymagać dodatkowego potwierdzenia.

## Rozwiązany przykład

W fikcyjnym teście przycisk „Zakończ” nieodwracalnie wysyła wszystkie odpowiedzi, a informacja „Wysłano” pokazuje się dopiero po kliknięciu. Sama informacja niczego nie zabezpiecza. W poprawionej wersji „Przejrzyj odpowiedzi” pokazuje odpowiedzi i puste pozycje, „Wróć do edycji” zachowuje pracę, a dopiero „Wyślij ostatecznie” kończy próbę. Uczestnik może wykryć i poprawić pomyłkę przed wysłaniem.

## Zadanie

Porównaj trzy ekrany fikcyjnej platformy kursowej:

1. „Zapisz szkic” zapisuje tekst, który można dalej swobodnie zmieniać.
2. „Usuń cały projekt” usuwa go od razu; po operacji widać komunikat „Projekt usunięty”. Nie ma kosza.
3. „Usuń cały projekt” przenosi go do kosza, gdzie użytkownik może przywrócić cały projekt wraz z plikami.

Wskaż, który ekran wymaga poprawy w opisanym zakresie. Zaproponuj zabezpieczenie inne niż kosz i wpisz tekst dwóch przycisków.

## Odpowiedź i uzasadnienie

Ekran 2 wymaga poprawy. Komunikat po operacji nie pozwala jej uniknąć. Można przed usunięciem pokazać nazwę i zawartość wybranego projektu oraz dwa jawne przyciski: „Wróć bez usuwania” i „Usuń projekt ostatecznie”. Powrót musi pozwalać poprawić wybór. W ekranie 3 zabezpieczeniem jest faktyczne przywrócenie kompletnych danych. Ekran 1 to zwykły, odwracalny zapis roboczy; nie dodajemy do niego zbędnego potwierdzenia.

Źródło: [W3C – WCAG 2.2, wyjaśnienie kryterium 3.3.4](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html). Ocena opisu nie zastępuje testu, czy widok, przyciski i powrót działają w rzeczywistym interfejsie.
