# 2.4. Powód wywiadu rodzinnego a stan krewnego

Moduł 2 · Wywiad rodzinny w endokrynologii · 10 minut  
[Wróć do programu](../course.md) · [Źródło informacji a opisywany krewny](2_4_lekcja_zrodlo_relacji_a_opisywany_krewny.md)

**Cel:** rozdzielisz powód zebrania wywiadu, stan przypisany krewnemu i informację o tym, czego nie udało się ustalić.

## Teoria

W HL7 FHIR R5 pole `FamilyMemberHistory.reason` odpowiada na pytanie „dlaczego zebrano wywiad?”. Może to być opis, pojęcie albo odwołanie do pasującego zasobu. `FamilyMemberHistory.condition.code` opisuje stan **krewnego**, jeśli utworzono wpis w sekcji `condition`. Powód wizyty osoby badanej nie staje się stanem krewnego, nawet jeśli oba zdania pojawiają się w tej samej notatce. Brak danych o stanie nie jest potwierdzeniem, że stan nie występował.

## Przykład rozwiązany

Fikcyjna notatka brzmi: „Wywiad uzupełniono z powodu rozbieżności w kwestionariuszu. Osoba badana podaje, że jej brat miał rozpoznaną chorobę tarczycy; nie zna dokładnej nazwy”. Rozbieżność jest **powodem zebrania wywiadu**. Relacja o chorobie dotyczy **brata**. Można zachować jej ogólne brzmienie i odnotować źródło, bez dopisywania konkretnego rozpoznania.

## Zrób samodzielnie

Przyporządkuj treść do powodu wywiadu, informacji o stanie krewnego albo braku informacji. Wskaż, o kim jest mowa.

1. „Wywiad o matce spisano przy uzupełnianiu ankiety. Osoba badana mówi, że matka miała rozpoznaną cukrzycę, ale nie zna jej typu”.
2. „Powodem zebrania wywiadu o dziadku był wpis osoby badanej o zmianie masy ciała. Rozmówca nie wie, czy dziadek miał chorobę endokrynologiczną”.
3. W drugim zapisie ktoś wpisał zmianę masy ciała w rubryce stanu dziadka. Jak poprawisz notatkę bez dopisywania nowej informacji?

**Odpowiedź:** 1. Uzupełnianie ankiety to powód; stan zgłoszony dotyczy matki, a typu nie ustalono. 2. Zmiana masy ciała dotyczy osoby badanej i wyjaśnia zebranie wywiadu. Stan dziadka jest nieznany. 3. Przenieś informację o zmianie masy ciała do opisu powodu, z zachowaniem tego, kogo dotyczy. Usuń błędne przypisanie stanu dziadkowi; brak informacji zapisz odrębnie, nie jako ujemny wywiad.

Przykłady uczą porządkowania dokumentacji, nie rozpoznawania chorób. Źródło: [HL7 FHIR R5, FamilyMemberHistory: definicje pól](https://hl7.org/fhir/R5/familymemberhistory-definitions.html).
