# 4.1 — Wyświetlenie wyniku a później wykonana kontrola

**Cel:** rozdzielić potwierdzone wyświetlenie wersji wyniku, wykonanie następczej kontroli i zapis informacji o tej czynności. Czas: 10 minut.

## Teoria
Wyświetlenie wyniku jest jednym zdarzeniem; wykonanie kontroli oznaczeń lub jednostek jest innym. W FHIR R5 AuditEvent można osobno podać czas czynności (`occurred[x]`) i czas jej zarejestrowania (`recorded`), a także typ i wynik zdarzenia. W fikcyjnym dzienniku technicznym data wpisu o kontroli nie musi być datą jej wykonania. Aby obliczyć odstęp między dwiema czynnościami, potrzebujemy ich czasów, a nie tylko czasów zapisania informacji. Nie wyciągamy wniosków o działaniu klinicznym na podstawie otwarcia ekranu.

## Rozwiązany przykład
W symulacji uczestnik wyświetlił raport R v2 o 09:00. O 09:12 wykonał zadanie sprawdzenia zgodności jednostki z kartą źródłową i o 09:20 zapisano potwierdzenie. Od wyświetlenia do wykonania upłynęło 12 minut; od wykonania do zapisu 8 minut. 20 minut to czas od wyświetlenia do zapisu, nie czas wykonania. Zakładamy wspólny zegar i potwierdzoną wersję.

## Ćwiczenie samodzielne
Wszystkie trzy fikcyjne karty potwierdzają wyświetlenie R v2 o 10:00. Odczyty dotyczą tylko ćwiczenia kontroli jednostki, nie pacjentów.

| Karta | Czynność kontrolna | Zarejestrowanie |
|---|---|---|
| A | potwierdzono sprawdzenie R v2 o 10:08 | 10:15 |
| B | potwierdzono sprawdzenie R v2, czas czynności nieustalony | 10:15 |
| C | odnotowano otwarcie arkusza ćwiczenia o 10:08, nie odnotowano jego wypełnienia | 10:15 |

1. Dla każdej karty określ, czy potwierdzono wyświetlenie raportu, wykonanie sprawdzenia i moment wykonania.
2. Gdzie można obliczyć odstęp wyświetlenie → wykonanie, a gdzie tylko wyświetlenie → rejestracja informacji?
3. Oblicz oba odstępy dla A. Czy 15 minut w B albo C dowodzi czasu wykonania kontroli? 
4. Wskaż minimalny dodatkowy dowód potrzebny do uzupełnienia B oraz C.

## Odpowiedź i uzasadnienie
- A: trzy fakty potwierdzone. Od wyświetlenia do wykonania 8 minut, od wykonania do zapisu 7 minut, od wyświetlenia do zapisu 15 minut.
- B: wyświetlenie i wykonanie potwierdzone, dokładny czas wykonania nieznany. 15 minut dotyczy rejestracji, nie wykonania. Potrzeba wiarygodnego czasu czynności powiązanego z R v2.
- C: wyświetlenie i otwarcie arkusza potwierdzone, wykonanie nieustalone. 15 minut do zapisu o otwarciu nie informuje o skończonym sprawdzeniu. Potrzeba dowodu wykonania (np. rozwiązanej karty kontrolnej powiązanej z wersją i czasem).
- Brak potwierdzenia nie znaczy, że czynność na pewno się nie odbyła. Nie wpisuj czasu rejestracji jako czasu wykonania ani nie oceniaj decyzji medycznej na tej podstawie.

Źródło: [HL7 FHIR R5 — AuditEvent, definicje occurred i recorded](https://hl7.org/fhir/R5/auditevent-definitions.html), odczyt 23.12.2026. Tabele są fikcyjną symulacją i nie stanowią gotowych zasobów FHIR ani wskazówek klinicznych.
