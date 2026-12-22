# 3.10. Puste pole nie mówi, czy zapytano o odpowiedź

**Cel:** rozróżnij cztery przyczyny niedostępnej wartości w fikcyjnym formularzu, nie odtwarzając ukrytej odpowiedzi.

## Teoria

Słownik HL7 FHIR rozdziela m.in. kod `not-asked` (przebieg nie doprowadził do uzyskania wartości, np. nie zadano pytania), `asked-unknown` (zapytano, lecz źródło nie zna wartości), `asked-declined` (zapytano, a źródło odmówiło odpowiedzi) i `masked` (informacja nie jest dostępna z powodu ochrony lub podobnego ograniczenia). Wszystkie mogą dawać puste pole, ale nie są zamienne. Brak wartości nie jest wartością zerową ani zaprzeczeniem objawu. Kodu nie należy zgadywać na podstawie pustego widoku.

## Rozwiązany przykład

W fikcyjnej karcie szkolnej pytanie dotyczy godziny pierwszej zauważonej trudności w wejściu po schodach. Rozmówca mówi: „Nie pamiętam godziny” po zadaniu pytania. To `asked-unknown`, nie odmowa. Jeśli prowadzący w ogóle nie przeszedł do tego pytania i tak wynika z protokołu, przykładem jest `not-asked`.

## Ćwiczenie samodzielne

Przypisz kod lub uzasadnij, dlaczego na podstawie samego zapisu nie można tego zrobić:

1. Zapytano o godzinę; rozmówca powiedział „nie chcę na to odpowiadać”.
2. W eksporcie jest jasna adnotacja, że odpowiedź nie jest widoczna dla tej roli z powodu zasad prywatności.
3. Na ekranie widnieje kreska, bez informacji o przebiegu rozmowy lub ograniczeniu dostępu.
4. Odnotowano, że pytanie pominięto.

Napisz też, czy przypadek 2 potwierdza określoną godzinę albo pozwala ją zgadnąć.

## Odpowiedź i uzasadnienie

1: `asked-declined`. 2: `masked`; zapis potwierdza powód niedostępności, nie treść odpowiedzi. 3: za mało danych do wybrania któregokolwiek z czterech kodów. 4: `not-asked`. Ujawniona kategoria braku nie jest prośbą o odtwarzanie wartości ani o omijanie ograniczenia dostępu. Ćwiczenie jest fikcyjne i dotyczy dokumentacji, nie decyzji klinicznych.

Źródło: [HL7 FHIR R5, DataAbsentReason](https://hl7.org/fhir/R5/valueset-data-absent-reason.html).
