# Endokrynologia 4.12. Znak nierówności to część wyniku

**Cel:** przepisać wynik ilościowy bez utraty znaku i ustalić, czy dwa zapisy można jednoznacznie uporządkować. **Maksimum: 8 pkt.**

## Teoria i przykład rozwiązany

Gdy wynik ma postać „< 6”, liczba 6 jest granicą, a nie odczytem. W danych FHIR zapis `Quantity` może przechowywać osobno `value` i zmieniający jego znaczenie `comparator`. Wynik „< 6” nie jest równy 6, zeru ani brakowi wyniku. Na przykład w porównaniu z podanym wynikiem 7 wiadomo, że wartość „< 6” jest mniejsza. W porównaniu z podanym wynikiem 5 nie wiadomo: zarówno 4, jak i 5,5 spełniają warunek „< 6”.

## Zadanie

Kolejne wiersze pochodzą z fikcyjnego raportu szkoleniowego, dotyczą tej samej substancji i mają tę samą jednostkę umowną (j.u.). Porównaj znaczenie wpisów, nie próbując ustalać stanu osoby badanej ani uwzględniać niepodanej niepewności.

| Wpis | `value` | `comparator` |
| --- | ---: | --- |
| A | 8 | `<` |
| B | 8 | `<=` |
| C | 8 | brak pola |
| D | 7 | brak pola |

1. Przepisz wszystkie cztery wpisy w postaci czytelnej na ekranie. **(4 pkt)**
2. Czy A jest z pewnością niższy od C? Czy B jest z pewnością niższy od C? Uzasadnij każdą odpowiedź. **(2 pkt)**
3. Czy z A i D można ustalić, który wynik jest niższy? Podaj dwie wartości zgodne z A, pokazujące przeciwne kolejności. **(2 pkt)**

To ćwiczenie z odczytu danych, nie przedział odniesienia ani decyzja kliniczna.
