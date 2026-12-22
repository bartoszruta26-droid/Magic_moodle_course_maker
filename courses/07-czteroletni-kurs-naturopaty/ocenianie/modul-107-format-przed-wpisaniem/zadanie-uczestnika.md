# Moduł 107. Nie każ zgadywać formatu wpisu

**Cel:** napisać etykietę i krótką instrukcję przed wpisaniem, a potem sprawdzić, czy instrukcja opisuje rzeczywiste wymagania. Zadanie pisemne, 8 pkt.

**Teoria i przykład:** kryterium WCAG 2.2 3.3.2 dotyczy informacji potrzebnych użytkownikowi podczas wprowadzania danych. Nazwa „Kod projektu” wyjaśnia cel pola, lecz nie zdradza, że formularz przyjmuje wyłącznie trzy litery i dwie cyfry. Etykieta z trwałą podpowiedzią „3 litery i 2 cyfry, np. ABC07” zapobiega zgadywaniu. Jeśli formularz uznaje wyłącznie wielkie litery, trzeba to podać. Późniejszy komunikat o błędzie jest przydatny, ale nie zastępuje instrukcji dostępnej od początku.

## Zadanie
Fikcyjne zgłoszenie projektu wymaga dwóch pól:

- Identyfikator grupy: dokładnie cztery cyfry, w tym początkowe zera, bez spacji. Pole obecnie ma tylko znikający przykład „0047”.
- Data oddania: pole dopuszcza wyłącznie zapis `RRRR-MM-DD` z zerami wiodącymi. Widoczna jest jedynie etykieta „Data”; prawidłowy format pokazuje się dopiero po błędzie.

1. Zaproponuj etykietę i trwałą podpowiedź dla każdego pola. Podaj po jednym prawidłowym przykładzie.
2. Oceń wpisy `47` i `2026-2-9`. Wyjaśnij, dlaczego samo wyświetlenie błędu nie rozwiązuje trudności przed wpisaniem.
3. Podaj jeden test, który po wpisaniu części wartości pokaże, czy użytkownik nadal może odczytać wymagany format.

[W3C: WCAG 2.2, etykiety lub instrukcje](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions).
