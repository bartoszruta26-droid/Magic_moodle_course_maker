# Moduł 107: dwa błędy formularza (8 pkt)

**Cel:** Zaprojektuj ścieżkę poprawiania kilku błędów tak, żeby można było z niej skorzystać klawiaturą i z czytnikiem ekranu.

## Teoria
Podsumowanie wyjaśnia, dlaczego formularz nie został przyjęty, i prowadzi do pól. Wskazówka przy polu pomaga po dotarciu do niego. Widoczne pole, jego etykieta i tekst błędu powinny być powiązane także programowo, nie tylko przez układ czy kolor.

## Przykład rozwiązany
W formularzu fikcyjnego warsztatu nie wybrano formatu pracy. Po próbie oddania podsumowanie „Nie oddano pracy: 1 błąd” zawiera link „Format pracy: wybierz format”. Enter prowadzi do pola „Format pracy”; jego opis zawiera tę samą instrukcję. Wpisany wcześniej temat pozostaje. Po zmianie formatu i udanym ponowieniu wyświetla się potwierdzenie, nie dawny komunikat o błędzie.

## Zadanie
W innym formularzu „Tytuł projektu” jest pusty, a w polu „Liczba stron” wpisano `zero`; dopuszczalne są liczby całkowite od 1 do 8. Pole „Uzasadnienie” zawiera poprawny tekst. Nie twórz rzeczywistego formularza; przygotuj tekst i scenariusz próby.

1. Zapisz nagłówek podsumowania po nieudanym oddaniu oraz dwa komunikaty z konkretnymi linkami do pól.
2. Zapisz oczekiwany efekt naciśnięcia Enter na drugim linku oraz to, co czytnik powinien móc przekazać przy polu; odróżnij dotarcie do pola od udostępnienia opisu.
3. Osoba poprawia liczbę na 4 i ponawia oddanie, nie uzupełniając tytułu. Zapisz podsumowanie w tym stanie i oczekiwane zachowanie poprawnych danych.
4. Podaj po jednym sprawdzalnym kroku dla klawiatury i czytnika: czynność i oczekiwany skutek.

Źródło: [W3C WAI, User Notification](https://www.w3.org/WAI/tutorials/forms/notifications/#listing-errors).
