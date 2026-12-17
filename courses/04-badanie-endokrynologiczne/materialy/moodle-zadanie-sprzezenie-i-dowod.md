# Zadanie do Moodle: opóźnienie czy brak odpowiedzi?

**Powiązanie:** moduł 1.3, ujemne sprzężenie zwrotne. **Cel:** wyjaśnić zasadę sprzężenia oraz dobrać odczyt, który rozróżnia dwie hipotezy. Czas: 10 minut. Materiał do zadania z odpowiedzią tekstową, na fikcyjnych danych, bez wniosków klinicznych.

## Dla uczestnika

Papierowy regulator ma utrzymać licznik na poziomie 5. Na początku kroku 0 widzi 3 i wysyła polecenie +1. Na końcu kroku 0 licznik nadal pokazuje 3. W kroku 1 operator wstrzymuje wysyłanie **nowych** poleceń, ale nie anuluje polecenia z kroku 0. Nie ma innych zmian licznika.

Rozpatrz dwa modele: **A** – polecenie działa po jednym kroku; **B** – polecenie zostało zapisane, ale mechanizm wykonawczy go nie wykonuje.

1. Wyjaśnij, dlaczego polecenie +1 przy wartości 3 jest przykładem ujemnego sprzężenia zwrotnego, choć ma znak plus.
2. Czy odczyt 3 na końcu kroku 0 pozwala wybrać A albo B? Uzasadnij.
3. Wskaż moment jednego dodatkowego odczytu. Podaj przewidywany wynik w każdym modelu i wyjaśnij, dlaczego ten odczyt pomaga.
4. Co możesz zapisać we wniosku, jeżeli dodatkowy odczyt nie został wykonany?

## Klucz i punktacja dla prowadzącego

- **1 pkt — teoria:** dodatnie polecenie zmniejsza odchylenie poniżej wartości docelowej. „Ujemne” określa kierunek odpowiedzi względem odchylenia, a nie znak samego polecenia.
- **1 pkt — ocena dowodu:** koniec kroku 0 daje 3 w obu modelach. Zapis polecenia nie jest dowodem jego wykonania.
- **2 pkt — zastosowanie:** 1 pkt za odczyt na końcu kroku 1; 1 pkt za poprawne przewidywania i uzasadnienie: A → 4, bo działa wcześniejsze +1; B → 3, bo mechanizm nie wykonał polecenia. W granicach tych dwóch modeli odczyt różnicuje hipotezy.
- **1 pkt — granica wniosku:** bez odczytu z kroku 1 nie da się ustalić, który model pasuje. Nie wpisuj „brak reakcji w kroku 1” zamiast „brak odczytu”.

**Informacja zwrotna:** Jeśli uznałeś odczyt 3 w kroku 0 za dowód awarii, wypisz przewidywania A i B obok siebie. Dobry test to taki, dla którego hipotezy przewidują różne wyniki.
