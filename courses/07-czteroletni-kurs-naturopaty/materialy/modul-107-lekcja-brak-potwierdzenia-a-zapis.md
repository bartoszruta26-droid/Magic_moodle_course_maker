# Moduł 107. Nie ma potwierdzenia: czy szkic został zapisany?

**Cel:** Zaprojektujesz komunikat, który nie myli braku potwierdzenia z udanym zapisem ani z potwierdzoną odmową.

## Teoria

Po kliknięciu „Zapisz szkic” tekst widoczny w formularzu nie dowodzi, że zapisano go na serwerze. Rozróżnij trzy stany: usługa potwierdziła zapis, usługa potwierdziła brak zapisu albo wynik nie jest znany, bo nie dotarła odpowiedź. Brak odpowiedzi sam nie oznacza błędu wpisanej treści. Nie oznaczaj pola jako błędnego i nie ogłaszaj sukcesu na tej podstawie. Jeżeli komunikat jest aktualizowany na tej samej stronie i nie otrzymuje fokusu, niech ma programowo rozpoznawalną rolę statusu. Oddziel możliwość sprawdzenia stanu od ponownego wysłania.

## Przykład rozwiązany

W fikcyjnej redakcji projektu „Karta zajęć” formularz nadal pokazuje tekst po utracie łączności. Aplikacja nie wie, czy zapis doszedł do skutku. Komunikat: „Nie mamy potwierdzenia zapisu. Tekst jest nadal w otwartym formularzu. Sprawdź stan szkicu”. Sprawdzenie odczytuje stan, nie zapisuje ponownie. Gdy porównanie potwierdza właśnie tę wersję, można napisać „Zapisano tę wersję szkicu”. Sama obecność starszego szkicu nie wystarcza do takiego wniosku.

## Ćwiczenie samodzielne

Zaprojektuj dwa komunikaty do makiety projektu końcowego. W obu przypadkach tekst pozostaje na ekranie. W A usługa zwróciła jednoznaczną informację, że odmówiła zapisu z powodu przerwy technicznej. W B odpowiedź nie dotarła, a przycisk „Sprawdź stan” działa tylko do odczytu. Do każdego komunikatu dobierz następne działanie. W B sprawdzenie wskazuje wersję 4, lecz wysyłano wersję 5. Co można potwierdzić? Opisz też jedną próbę klawiaturą i jedną z czytnikiem.

## Odpowiedź i uzasadnienie

- **A:** „Nie zapisano tej wersji z powodu przerwy technicznej. Tekst jest nadal w formularzu”. Jeśli usługa już działa, można udostępnić jawne ponowienie zapisu, bez prośby o zmianę treści.
- **B:** „Nie mamy potwierdzenia zapisu tej wersji. Sprawdź stan szkicu”. Odczyt potwierdza widoczną wersję 4, nie przyjęcie wersji 5. Jeśli odczyt nie rozstrzyga stanu wersji 5, nadal nie oznaczaj jej jako zapisanej ani odrzuconej.
- **Klawiatura:** przycisk sprawdzenia osiągalny klawiszem Tab i uruchamiany klawiaturą; sprawdzenie nie przenosi do pola ani nie wywołuje nowego zapisu. **Czytnik:** zmiana statusu jest ogłaszana bez przenoszenia fokusu i bez komunikatu o niepoprawnym polu. To oczekiwane wyniki prób makiety, nie wykonane testy.

Źródła: [W3C WAI, WCAG 2.2: komunikaty statusu](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) i [GOV.UK Design System: błąd usługi](https://design-system.service.gov.uk/patterns/problem-with-the-service-pages/). Przypadek jest fikcyjny, bez danych osobowych.
