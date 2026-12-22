# 3.10. Odmowa lub brak odczytu nie jest wynikiem pomiaru

**Cel:** Zapisz poprawną notatkę, gdy szkolny system nie zwróci fikcyjnego rekordu z wynikiem.

## Teoria
Kod HTTP opisuje odpowiedź na żądanie, nie stan badanego. `403 Forbidden` oznacza odmowę wykonania żądania. `404 Not Found` może oznaczać brak bieżącej reprezentacji lub decyzję serwera, że jej istnienia nie ujawni. Sam 404 nie mówi, która sytuacja zaszła, ani czy brak jest trwały. W obu przypadkach nie uzyskano bieżącej treści wyniku.

## Przykład rozwiązany
W szkolnym systemie próba odczytu rekordu `Observation/demo-a` kończy się 403. W formularzu ćwiczenia wpisz „Odczyt odrzucony; bieżąca wartość niedostępna”. Nie wpisuj zera ani opisu „wynik prawidłowy”. Jeśli ćwiczenie wymaga rekordu, zgłoś problem prowadzącemu w przewidzianym trybie.

## Ćwiczenie samodzielne
Sprawdzasz dwa rekordy z symulatora. Dla B serwer zwraca 404; masz tylko wczorajszą kopię oznaczoną jako archiwalna. Dla C serwer zwraca 200 i nową odpowiedź zawierającą fikcyjną wartość 18 jednostek ćwiczeniowych. Kolega proponuje: „B usunięto; wpisz 0, C wpisz 18”. Zapisz poprawione dwa wiersze i uzasadnij różnicę.

## Odpowiedź i uzasadnienie
- **B:** „Brak bieżącego odczytu (404); istnieje wczorajsza kopia, niezweryfikowana jako bieżąca”. Ani 0, ani usunięcie nie wynikają z tej odpowiedzi. Jeśli zadanie dopuszcza przytoczenie kopii, oddziel ją od pola bieżącego i podaj jej datę.
- **C:** „Odczytano bieżącą odpowiedź: 18 jednostek ćwiczeniowych”. Liczba pochodzi z treści, nie z kodu 200. Nie wynika z niej wniosek kliniczny.

Źródła: [RFC 9110, §15.5.4–15.5.5](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), [HL7 FHIR R5: Read](https://hl7.org/fhir/R5/http.html#read).
