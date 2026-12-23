# 4.1. Taka sama suma na ekranie, różna informacja (8 pkt)

**Cel:** oceń, czy pole „suma” dostarcza informacji o źródłowych odczytach, czy jedynie powtarza rachunek możliwy do wykonania z wyświetlonych wierszy.

## Teoria i przykład

Suma policzona z wyświetlonych liczb nie dodaje informacji o utraconych cyfrach. Suma policzona ze źródła i potem zaokrąglona może zawęzić wniosek. Suma ze źródła zapisana dokładnie pozwala obliczyć dokładną średnią dwóch zapisanych liczb, ale nie każdą z nich osobno. „Dokładnie” oznacza tu bez dodatkowego zaokrąglenia w raporcie, nie bez błędu pomiaru.

**Przykład:** liczby źródłowe 2,24 i 2,34 są wyświetlone jako 2,2 i 2,3. Dodanie wierszy daje 4,5. Dodanie wartości źródłowych daje 4,58, czyli po zaokrągleniu 4,6. Różne podsumowania nie wymagają wykonania dodatkowego pomiaru.

## Zadanie

Makieta ma dwa fikcyjne odczyty źródłowe w setnych. Pokazuje wiersze **3,4 i 3,5** oraz pole „suma” **6,9**. Każde zaokrąglenie w tym zadaniu jest do dziesiątych, z remisem do parzystej cyfry dziesiątych. Rozważ trzy możliwe instrukcje eksportu:

- **A:** dodaj dwie wyświetlone liczby.
- **B:** dodaj dwie liczby źródłowe i zaokrąglij sumę.
- **C:** wpisz dokładną sumę źródłową bez zaokrąglenia (końcowe zero może być niewyświetlone).

1. Dla par **P = (3,35; 3,46)**, **Q = (3,42; 3,51)** i **R = (3,40; 3,50)** oblicz sumy źródłowe i ustal, z którymi instrukcjami każda para jest zgodna. Najpierw sprawdź, czy pary dają widoczne wiersze. **(5 pkt)**
2. Czy w którejś instrukcji można z danych raportu wywnioskować, że średnia źródłowa wynosi dokładnie 3,45? Uzasadnij. **(2 pkt)**
3. Jeśli instrukcji eksportu nie podano, napisz, o jaką jedną informację poprosisz przed użyciem sumy do wnioskowania o źródle. **(1 pkt)**

Źródło reguły zaokrąglania: [NIST SP 811, dodatek B.7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors). Ćwiczenie nie dotyczy progów klinicznych ani decyzji o leczeniu.
