# Zadanie oceniane · Moduł 107. Komunikat błędu, po którym wiadomo, co poprawić

**Cel:** poprawisz komunikaty w fikcyjnym formularzu, tak aby lokalizowały błędy i opisywały je bez polegania na kolorze. **Punktacja: 8 pkt.**

## Przypomnienie teorii

Jeżeli formularz automatycznie wykrywa błąd, opis tekstowy powinien wskazywać, którego pola dotyczy i co jest niepoprawne. Czerwona ramka może pomagać, lecz nie zastępuje komunikatu. Nazwa pola w błędzie powinna odpowiadać etykiecie, którą widzi osoba uzupełniająca formularz. Gdy znamy prosty sposób poprawy, warto podać go w komunikacie.

## Rozwiązany przykład

Pole „Tytuł plakatu” jest obowiązkowe, ale puste. Zamiast „Błąd. Sprawdź czerwone pola” wystarczy „**Tytuł plakatu: wpisz tytuł pracy**”. Taki komunikat wskazuje pole oraz brakującą informację również bez widoku koloru.

## Zadanie

W fikcyjnym formularzu oddania projektu obowiązują następujące wymagania:

| Etykieta pola | Wymaganie | Wpis uczestnika |
| --- | --- | --- |
| Kod projektu | wymagany, dowolne cztery cyfry | 17 |
| Krótki opis | wymagany, do 120 znaków | 145 znaków |
| Załącznik | opcjonalny | pusty |

Aktualna strona rysuje czerwone ramki wokół wszystkich trzech pól i podaje „Nieprawidłowe dane”.

1. Napisz dwa komunikaty tekstowe, które pomogą poprawić pola z rzeczywistym błędem.
2. Co zrobić z pustym polem „Załącznik” i dlaczego?
3. Opisz jedną próbę sprawdzenia po poprawce. Powinna ujawnić, że komunikat nie zależy od koloru i prowadzi do właściwego pola.

## Klucz z uzasadnieniem

1. **Kod projektu: wpisz cztery cyfry; wpisano dwie.** **Krótki opis: skróć tekst do 120 znaków; obecnie ma 145.** Wystarczy równoważne sformułowanie wskazujące pole i problem.
2. Usunąć oznaczenie błędu przy załączniku. Jest opcjonalny, więc brak pliku nie narusza reguły.
3. Na przykład wysłać fikcyjne dane mając wyłączone kolory, odczytać oba komunikaty i odnaleźć pola po ich etykietach. Można także przejść formularz klawiaturą i sprawdzić, czy każdy komunikat jest dostępny przy odpowiednim polu. Samo stwierdzenie „ramki są widoczne” nie jest taką próbą.

| Kryterium | Punkty |
| --- | ---: |
| Komunikat dla kodu: właściwa etykieta, fakt i wskazówka | 2 |
| Komunikat dla opisu: właściwa etykieta, limit i wskazówka | 2 |
| Prawidłowe odróżnienie pola opcjonalnego od błędu wraz z uzasadnieniem | 2 |
| Próba niezależna od koloru, pozwalająca odnaleźć właściwe pole | 2 |

Zadanie nie wymaga wysyłania prawdziwych danych ani modyfikowania formularza kursu.

**Źródło:** [W3C WAI: WCAG 3.3.1 Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification).
