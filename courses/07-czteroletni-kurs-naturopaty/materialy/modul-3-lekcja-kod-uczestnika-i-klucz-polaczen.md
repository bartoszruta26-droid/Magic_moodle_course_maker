# Moduł 3, semestr I. Kod uczestnika to nie anonimowość

**Cel:** sprawdzisz, czy fikcyjny arkusz ćwiczeniowy nadal można powiązać z osobą, i dobierzesz zakres danych do celu zadania.

## Teoria

Usunięcie imienia z arkusza ogranicza to, co widać od razu. Jeżeli osobna lista pozwala przypisać kod do osoby, arkusz nadal można z nią połączyć. Rozdzielenie arkusza i klucza ogranicza dostęp, ale nie jest tym samym co anonimowość. Nawet bez klucza trzeba zapytać, czy ktoś mógłby rozpoznać osobę po innych cechach lub połączyć dwa zestawy danych. Najpierw ustal, czy w zadaniu w ogóle trzeba łączyć wyniki tej samej osoby.

## Przykład rozwiązany

Warsztat ma dwa cele: oddać uczestnikom prywatną informację zwrotną oraz opublikować łączną liczbę poprawnych odpowiedzi. Przy pierwszym celu prowadzący może połączyć kartę „K17” z odbiorcą przez oddzielny klucz. Określenie „arkusz anonimowy” byłoby mylące. Do drugiego celu wystarcza liczba, np. „14 z 20 odpowiedzi było poprawnych”; kod K17 i oddzielny klucz nie są potrzebne w podsumowaniu. Przykład zakłada, że grupa nie jest tak mała ani podzielona tak szczegółowo, by podsumowanie wskazywało konkretną osobę.

## Zadanie samodzielne

Zespół ma wykazać na fikcyjnych danych, ile osób wykonało oba etapy ćwiczenia. Do obliczeń dostał arkusz A z kodami i oznaczeniem etapu; opiekun osobno trzyma klucz kod → osoba. Odbiorcy końcowemu ktoś chce wysłać arkusz B: kod, oba etapy i dopisek „jedyna osoba z sobotniej grupy”. Wynik łączny to 18 z 24.

1. Czy A jest anonimowy dla zespołu organizującego ćwiczenie, który może użyć klucza?
2. Co może ujawniać B nawet bez klucza?
3. Co wysłać odbiorcy, który potrzebuje tylko łącznego wyniku?

## Odpowiedź i uzasadnienie

A pozostaje powiązywalny z osobą przez klucz. Dopisek w B wskazuje rzadką cechę grupy i może zdradzić osobę komuś, kto zna skład zajęć; usunięcie tabeli kodów nie usuwa tej możliwości. Do odbiorcy końcowego wystarczy informacja: „Oba etapy wykonało 18 z 24 osób”. Nie dołączamy kodów, dopisku ani klucza. Zachowanie kodu wewnątrz obliczenia nie oznacza, że trzeba go umieścić w raporcie.

Źródło pojęciowe: [ICO, Anonymisation: rozróżnienie anonimizacji i pseudonimizacji](https://ico.org.uk/media2/aahlfdke/anonymisation-all-1-0-21.pdf#page=13). To symulacja etyczna, nie wskazówka prawna dla konkretnej placówki.
