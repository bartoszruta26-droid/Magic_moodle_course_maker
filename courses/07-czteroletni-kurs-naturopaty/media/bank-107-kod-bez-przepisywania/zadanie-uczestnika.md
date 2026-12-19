# Moduł 107. Czy kursant musi przepisywać kod, żeby wejść na kurs?

**Cel:** sprawdzisz oba kroki logowania do fikcyjnego portalu kursowego i wskażesz, jak ograniczyć obciążenie pamięci bez rezygnowania z weryfikacji dostępu. Maksimum: **8 pkt**.

## Teoria

WCAG 2.2, kryterium 3.3.8 (AA), dotyczy uwierzytelniania istniejącego użytkownika. Jeśli krok wymaga np. przypomnienia hasła lub przepisania kodu, jednym ze sposobów spełnienia kryterium jest mechanizm, który pomaga wykonać ten krok (np. menedżer haseł albo możliwość wklejenia). Innym jest alternatywna droga uwierzytelnienia bez takiej próby. W tym zadaniu nie analizujemy wyjątków dotyczących rozpoznawania obiektów ani własnych treści nietekstowych. Przy kilku krokach trzeba ocenić całą drogę do kursu.

## Rozwiązany przykład

Plan demonstracyjny pozwala wypełnić login i hasło menedżerem haseł, a w drugim kroku wkleić cały fikcyjny kod do pola. Oba kroki oferują w tym scenariuszu mechanizm pomocy. Kod nadal podlega zwykłej weryfikacji; wklejenie nie omija uwierzytelnienia. Wniosek dotyczy kryterium w opisanym scenariuszu, nie pełnej dostępności portalu.

## Zadanie

W fikcyjnym portalu pierwszy krok obsługuje menedżer haseł. W drugim kod przychodzi jako tekst, ale sześć osobnych pól przyjmuje tylko pojedyncze cyfry wpisane ręcznie. Wklejanie całego kodu i autouzupełnienie są zablokowane; nie ma alternatywnej ścieżki.

1. Oceń osobno oba kroki i całą ścieżkę pod kątem podanego kryterium. **3 pkt**
2. Zaproponuj zmianę drugiego kroku bez likwidowania kontroli kodu. Wyjaśnij różnicę między umożliwieniem wklejenia a pominięciem sprawdzenia kodu. **3 pkt**
3. Opisz dwie próby odbioru na koncie demonstracyjnym: jedną z poprawnym kodem po wklejeniu i drugą z celowo błędnym kodem. Podaj oczekiwany wynik każdej. **2 pkt**

Nie używaj rzeczywistego konta ani prawdziwych danych logowania. [Źródło: objaśnienie WCAG 2.2, kryterium 3.3.8, W3C](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html).
