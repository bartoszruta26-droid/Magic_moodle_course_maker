# 2.7 · Zlecono, wydano czy zgłoszono przyjęcie?

**Cel:** zapiszesz trzy różne źródła informacji o fikcyjnym preparacie, nie zmieniając ich w niepotwierdzoną informację o przyjęciu.

## Teoria

Zlecenie mówi o tym, co zamierzono podać lub udostępnić. Zapis wydania mówi, że preparat przekazano do późniejszego użycia. Relacja z wywiadu mówi, co dana osoba lub inny informator zgłosił; nawet gdy jest dokładna, pozostaje relacją. Żaden z pierwszych dwóch zapisów sam w sobie nie jest dowodem przyjęcia. Przy rozbieżności zachowaj źródło, datę i informację, czego jeszcze nie wiadomo. Takie rozróżnienie opisuje [HL7 FHIR R5: relacje między zapisami o lekach](https://hl7.org/fhir/R5/medicationrequest.html#bnr). Nie musisz znać technicznego formatu FHIR, żeby zrobić ćwiczenie.

## Przykład rozwiązany

Fikcyjny preparat S wpisano w zleceniu 4 maja i wydano 6 maja. W rozmowie 8 maja osoba mówi: „Jeszcze nie zaczęłam”. Zapis: „Zlecenie 4 maja, wydanie 6 maja; według relacji z 8 maja stosowania nie rozpoczęto”. To nie jest twierdzenie o tym, co nastąpi po rozmowie, ani polecenie rozpoczęcia przyjmowania.

## Samodzielna praktyka

W materiałach symulacji o preparacie T znajdują się:

- zlecenie z 10 czerwca;
- zapis wydania z 12 czerwca;
- notatka z 15 czerwca: „Przyjęłam w sobotę, nie pamiętam godziny”;
- notatka z 16 czerwca: „Nie pamiętam, czy to był T, czy inny preparat”.

1. Zapisz te cztery fakty, zachowując ich źródło i moment, którego dotyczą. W ćwiczeniu nie podano roku ani daty „soboty”.
2. Wskaż, czy można uznać dzień i godzinę przyjęcia T za potwierdzone.
3. Ułóż jedno neutralne pytanie, które oddzieli identyfikację preparatu od czasu przyjęcia. Nie proponuj dawki ani zmiany terapii.

## Odpowiedź i uzasadnienie

1. „Zlecenie T: 10 czerwca. Wydanie T: 12 czerwca. W relacji z 15 czerwca zgłoszono przyjęcie w sobotę bez godziny. W relacji z 16 czerwca nie potwierdzono nazwy przyjętego preparatu”. Daty 15 i 16 czerwca są datami relacji, nie datami przyjęcia.
2. **Nie.** Nie ustalono tożsamości przyjętego środka, dokładnej daty ani godziny. Wydanie T nie rozstrzyga tych braków.
3. Np. „Co pamięta Pani o nazwie lub opakowaniu preparatu, który Pani przyjęła?” Dopiero po oddzielnym doprecyzowaniu można zapytać o czas, bez sugerowania odpowiedzi.

Wyłącznie fikcyjny wywiad; zadanie nie służy do ustalania ani zmiany leczenia.
