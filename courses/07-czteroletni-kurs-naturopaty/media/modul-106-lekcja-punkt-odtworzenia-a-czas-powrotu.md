# Moduł 106. Punkt odtworzenia danych a czas powrotu do pracy

Rok IV · Semestry VII–VIII · Organizacja gabinetu naturopaty i działalności społecznie użytecznej  
[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Kopia a próba odtworzenia](modul-106-lekcja-kopia-a-proba-odtworzenia.md).

## Cel

Po lekcji porównasz z dwoma niezależnymi celami wynik próby odtworzenia fikcyjnego rejestru. Wskażesz, co jeszcze trzeba ustalić, gdy zapisano tylko jedną z potrzebnych godzin.

## Teoria

**RPO**, cel punktu odtworzenia, określa, jak blisko chwili awarii ma sięgać odzyskany stan danych. Gdy cel wyrażamy jako dopuszczalne opóźnienie w minutach, porównujemy chwilę awarii z chwilą, do której odzyskano dane. **RTO**, cel czasu odtworzenia, określa, ile może trwać powrót do uzgodnionego sposobu pracy. W tej symulacji mierzymy od chwili przerwania do udanego otwarcia rejestru i sprawdzenia wpisu kontrolnego. Samo uruchomienie programu nie oznacza tu gotowości.

Godzina wykonania kopii nie musi być godziną ostatniej odzyskanej zmiany. Do próby wpisujemy potwierdzony punkt odzyskanych danych, nie samą etykietę archiwum.

## Przykład rozwiązany

Fikcyjny rejestr zapisów warsztatowych przestał działać o **14:00**. Po odtworzeniu zweryfikowano dane do **13:40**, a rejestr z wpisem kontrolnym działał o **15:10**. Uzgodnione cele to RPO do **30 min** i RTO do **60 min**.

- Punkt odzyskanych danych jest **20 min** przed awarią: RPO spełniony.
- Przerwa trwała **70 min**: RTO przekroczony o 10 min.

Szybszy powrót nie naprawiłby sam w sobie brakującej historii, a świeższa kopia nie skróciłaby automatycznie procesu odtworzenia.

## Praktyka samodzielna

We wszystkich próbach przerwa zaczyna się o **09:00**, a cele to RPO do **15 min** i RTO do **45 min** włącznie.

| Próba | Potwierdzony punkt danych | Gotowość po kontroli wpisu |
|---|---|---|
| A | 08:40 | 09:30 |
| B | 08:45 | 09:45 |
| C | Nie zapisano; nazwa archiwum zawiera „08:55” | 09:38 |

1. Dla A i B oblicz obie różnice i oceń osobno każdy cel.
2. Co można potwierdzić w C? Jaką informację trzeba sprawdzić, by zamknąć ocenę próby?
3. Która próba pokazuje, że szybkie odtworzenie i odzyskanie wystarczająco świeżych danych to dwie różne rzeczy?

## Odpowiedzi z uzasadnieniem

1. **A:** 20 min utraconego okresu przekracza RPO; 30 min przerwy mieści się w RTO. **B:** odpowiednio 15 i 45 min; oba cele są spełnione dokładnie na granicy.
2. **C:** 38 min przerwy spełnia RTO. RPO pozostaje nieustalony. Trzeba zweryfikować punkt, do którego faktycznie są odzyskane dane, np. na podstawie wpisu kontrolnego z fikcyjnego rejestru. Sama nazwa archiwum tego nie rozstrzyga.
3. **A:** praca wróciła przed końcem limitu, ale odzyskany stan był zbyt stary względem celu.

Źródła terminologii: NIST CSRC, [Recovery Point Objective](https://csrc.nist.gov/glossary/term/recovery_point_objective) i [Recovery Time Objective](https://csrc.nist.gov/glossary/term/recovery_time_objective). Czasy są fikcyjnymi celami ćwiczenia, nie obowiązującymi wymaganiami dla gabinetu.
