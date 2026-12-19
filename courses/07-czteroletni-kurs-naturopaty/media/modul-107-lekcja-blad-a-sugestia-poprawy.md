# Moduł 107 · Rozpoznanie błędu a podpowiedź, jak go poprawić

**Cel:** po lekcji napiszesz komunikat, który wskazuje odrzucone pole i podaje znany, bezpieczny sposób poprawy.

## Teoria

„Nie przyjęto daty” mówi, co poszło nie tak, ale nie mówi, jak wpisać datę poprawnie. W formularzu są to dwa odrębne zadania: opis błędu oraz sugestia jego naprawy. Zgodnie z WCAG 2.2 (3.3.3, poziom AA), gdy formularz automatycznie wykryje błąd danych wejściowych i zna sposób poprawy, podaje go, chyba że podpowiedź naruszyłaby bezpieczeństwo lub cel treści. Nie trzeba zgadywać intencji uczestnika. Można pokazać dopuszczalny zakres, format albo dostępne opcje i zostawić wybór użytkownikowi.

## Rozwiązany przykład

W fikcyjnym formularzu warsztatów pole „Liczba osób” dopuszcza liczby całkowite od 1 do 6. System odrzucił `2,5`. Sam tekst „Liczba osób: wpis niepoprawny” nie mówi, jaki wpis przejdzie. Komunikat „Liczba osób musi być liczbą całkowitą od 1 do 6, np. 2” opisuje regułę. Przykład nie oznacza, że formularz ma sam zastąpić 2,5 liczbą 2.

## Zadanie do samodzielnego wykonania

W ćwiczebnym formularzu organizacyjnym pole „Godzina sesji” przyjmuje czas w 24-godzinnym formacie HH:MM. System odrzucił `9.30`. Osobne pole „Grupa” przyjmuje wyłącznie nazwy „Poranna” i „Popołudniowa”, a system odrzucił wpis „Weekend”. Napisz po jednym komunikacie dla każdego pola. Sprawdź, czy podpowiedź nie przypisuje uczestnika do wybranej za niego grupy.

## Odpowiedź i uzasadnienie

- „Godzina sesji: użyj formatu HH:MM, np. 09:30 zamiast 9.30.” W tym przypadku zmiana zapisu nie zmienia godziny.
- „Grupa: wybierz Poranna albo Popołudniowa. Wpis Weekend nie jest dostępny.” Obie opcje są znane, ale nie wiadomo, której chciał uczestnik.

To ćwiczenie ocenia treść komunikatu. Nie potwierdza jeszcze, że w działającym formularzu komunikat jest powiązany z polem i dostępny dla technologii wspomagających.

Źródła: [W3C – WCAG 2.2, 3.3.3 Error Suggestion](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html) oraz [3.3.1 Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html).
