# 3.10. Wynik wstępny, sprostowanie i nowy pomiar

**Cel:** rozpoznaj w fikcyjnej karcie pomiaru, kiedy zmienia się status tego samego wyniku, a kiedy potrzebny jest odrębny zapis.

## Teoria

W HL7 FHIR R5 pole `Observation.status` opisuje etap pracy z wynikiem, a nie to, czy jest on prawidłowy klinicznie. `preliminary` oznacza wynik wstępny, który może nie być jeszcze zweryfikowany; `final` oznacza zakończony zapis. Po zakończeniu `amended` obejmuje zmianę lub uzupełnienie, a dokładniejszy kod `corrected` wskazuje sprostowanie błędu wyniku. Sprostowanie nie oznacza, że procedurę wykonano drugi raz. Nowy pomiar nie jest także automatycznie sprostowaniem starego.

## Rozwiązany przykład

W szkolnej makiecie odczyt o 10:00 wpisano wstępnie jako 17, a potem zapis zakończono. Podczas kontroli przeniesienia cyfr stwierdzono, że odczyt z tego samego wykonania wynosił 19. Zapis sprostowano: `corrected`. O 10:20 wykonano drugi odczyt i również otrzymano 19. To nowa obserwacja, mimo identycznej liczby. Nie ma podstaw, aby zastąpić nią sprostowanie odczytu z 10:00.

## Zadanie

W fikcyjnej karcie trzy niezależne sytuacje opisano jednym słowem „zmieniono”. Zastąp je informacją, którą można przekazać kolejnej osobie:

1. Zapis z 11:10 pokazuje roboczą liczbę i czeka na sprawdzenie.
2. Do zakończonego zapisu z 11:30 dołączono objaśnienie sposobu odczytu, bez błędu w wartości.
3. Po zakończeniu zapisu z 12:00 poprawiono pomyłkę przy przepisywaniu, a o 12:15 wykonano ponowny odczyt.

## Odpowiedź i uzasadnienie

1. **Wstępny** (`preliminary`): obecność liczby nie oznacza zakończenia sprawdzania.
2. **Uzupełniony po zakończeniu** (`amended`): dopisano informację; nie było błędu wyniku do sprostowania.
3. **Sprostowany** (`corrected`) dla wyniku z 12:00 oraz **osobny zapis** dla wykonania z 12:15. Status nowego zapisu zależy od jego własnego etapu, którego nie podano.

Źródło: [HL7 FHIR R5: Observation Status](https://hl7.org/fhir/R5/codesystem-observation-status.html). Przykłady uczą dokumentacji na makietach, nie oceny zdrowia ani decyzji klinicznych.
