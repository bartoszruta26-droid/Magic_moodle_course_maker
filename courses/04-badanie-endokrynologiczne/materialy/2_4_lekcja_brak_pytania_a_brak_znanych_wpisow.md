# 2.4. Wywiad rodzinny: brak pytania to nie brak znanych wpisów

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Zakres wywiadu rodzinnego](2_4_lekcja_zakres_wywiadu_rodzinnego.md).

## Cel

Na fikcyjnych notatkach odróżnisz brak pytania, brak znanych wpisów po zebraniu wywiadu oraz brak informacji o konkretnej osobie.

## Teoria

Pusta rubryka mówi tylko, że nie ma w niej wpisu. Może pozostać pusta dlatego, że nikt o dany temat nie zapytał. Może też oznaczać, że po zebraniu informacji w ustalonym zakresie rozmówca nie podał żadnego znanego zdarzenia. To drugie opisuje **wiedzę rozmówcy**, nie dowodzi, że w rodzinie nie było chorób. Jeżeli rozmówca nie ma informacji tylko o jednej osobie, zapisz tę lukę osobno zamiast oceniać całą rodzinę.

HL7 FHIR R5 rozróżnia powód pustej listy wywiadu. Przykładowo `notasked` dotyczy sytuacji bez zebranego wywiadu; `nilknown` oznacza, że po zebraniu informacji nie ustalono znanych wpisów w całym zakresie danej listy. Brak wiadomości o pojedynczej osobie nie jest tym samym, co pustka całej listy. Ćwiczenie dotyczy sensu zapisu, nie konfiguracji systemu informatycznego.

## Rozwiązany przykład

Marta w pierwszej fikcyjnej rozmowie nie została zapytana o wywiad rodzinny. Bezpieczna notatka brzmi: „Wywiadu rodzinnego jeszcze nie zebrano”. Nie pisz „wywiad ujemny”.

Podczas drugiej rozmowy Marta podała: „U matki, ojca i rodzeństwa nie znam zdarzeń dotyczących tematu, o który pytasz. O zdrowiu babci nic nie wiem”. Zapis: „W odniesieniu do rodziców i rodzeństwa rozmówczyni nie zgłosiła znanych zdarzeń w omawianym zakresie; o babci brak informacji”. Wiadomość o babci nie unieważnia odpowiedzi o pozostałych osobach, ale odpowiedź o nich nie wypełnia luki o babci.

## Zadanie do samodzielnego wykonania

Dla każdej karty napisz jedno zdanie, które zachowuje zarówno treść, jak i zakres informacji.

1. W formularzu Igi rubrykę pominięto; pytanie nie padło.
2. Olek odpowiedział po zebraniu wywiadu: „W grupie, o którą zapytano, nie znam zdarzeń z tej kategorii”.
3. Sara podała: „O cioci po stronie matki nie mam wiadomości. W sprawie brata rozmawiałam z nim tylko o aktualnym stanie, nie o przeszłości”.

Czy w którymkolwiek przypadku można zanotować „w całej rodzinie nie ma chorób”?

## Odpowiedź i uzasadnienie

1. „Nie pytano o wywiad rodzinny”. Nie ma odpowiedzi, którą można by opisać jako przeczącą.
2. „Rozmówca nie zgłosił znanych zdarzeń z tej kategorii w zakresie zebranego wywiadu”. Nie rozszerzamy odpowiedzi na wszystkie zdarzenia ani wszystkie osoby.
3. „Brak wiadomości o cioci ze strony matki; relacja o bracie dotyczy wyłącznie obecnego stanu”. Nie wolno dopisać odpowiedzi o przeszłości.
4. **Nie.** Żadna karta nie zawiera takiego stwierdzenia ani danych, które by je potwierdzały.

Wszystkie opisy są fikcyjne. Lekcja uczy dokumentowania wywiadu, nie ustalania rozpoznania ani ryzyka klinicznego.

Źródło: [HL7 FHIR R5, FamilyMemberHistory, §9.4.3.4: powody braku danych i zakres stwierdzeń](https://www.hl7.org/fhir/R5/familymemberhistory.html).
