# 12.6. Kto poprosił, kto koordynował i kto wykonał zadanie?

**Cel:** rozpisać role w fikcyjnym przekazaniu zadania, nie traktując przypisania odpowiedzialności jako dowodu wykonania.

## Teoria

W [HL7 FHIR R5, definicje Task](https://hl7.org/fhir/R5/task-definitions.html) `requester` wskazuje stronę, która zażądała zadania, `requestedPerformer` określa oczekiwanego wykonawcę lub jego rolę, a `owner` wskazuje stronę odpowiedzialną za zarządzanie wykonaniem. `performer.actor` wskazuje tego, kto zadanie faktycznie wykonał. Role mogą wypaść na jedną osobę, ale nie trzeba ich utożsamiać. Zadanie można zarejestrować przed wskazaniem odpowiedzialnego lub przed wykonaniem.

## Rozwiązany przykład

W fikcyjnym warsztacie Zespół A poprosił o sprawdzenie wersji materiałów. Plan przewiduje recenzenta, Zespół B zarządza kolejką, a ostatecznie porównanie wykonała osoba X. W modelu A to `requester`, „recenzent” to `requestedPerformer`, B to `owner`, a X to `performer.actor` po udokumentowanym wykonaniu. Sam przydział w kolejce B nie wskazywał jeszcze, kto wykona porównanie.

## Samodzielne zadanie

W dniu ćwiczenia wpisano:

- 09:00: Zespół K poprosił o sprawdzenie, czy pakiet edukacyjny ma właściwą wersję. Wymaga udziału recenzenta.
- 09:05: Zespół L przyjął odpowiedzialność za koordynację.
- 09:20: Osoba M ze wskazaną rolą zakończyła sprawdzanie. To potwierdza wpis z zajęć.

1. Wskaż role K, L i M oraz pole na rolę „recenzent”.
2. Jak opis byłby niepełny o 09:05? Czy wolno wtedy wpisać Zespół L jako faktycznego wykonawcę?
3. Czy zapis ukończenia sprawdzenia dowodzi, że osoba otrzymująca pakiet go otworzyła?

## Odpowiedź i uzasadnienie

1. **K → `requester`; L → `owner`; M → `performer.actor`; recenzent → `requestedPerformer`.**
2. O 09:05 znamy stronę proszącą, oczekiwaną rolę i stronę odpowiedzialną za koordynację, ale brak dowodu, kto rzeczywiście wykonał zadanie. Nie dopisujemy L do `performer.actor` tylko na podstawie przydziału.
3. **Nie.** Wykonano sprawdzenie wersji. Odbiór lub otwarcie to inne zdarzenia i nie wynikają ze statusu zadania.

Wszystkie zespoły i czasy są fikcyjne. Ćwiczenie nie wymaga przesyłania dokumentów ani nie obejmuje decyzji klinicznych.
