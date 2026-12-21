# 3.11. Zero, nieznany wynik i niewykonany pomiar

**Cel:** rozdzielisz rzeczywiste zero od dwóch różnych przyczyn braku wyniku w dokumentacji badania.

## Teoria

W HL7 FHIR R5 pole `Observation.value[x]` niesie wartość obserwacji. Pole `Observation.dataAbsentReason` wyjaśnia, dlaczego oczekiwanej wartości nie ma. W tym samym elemencie Observation reguła `obs-6` nie dopuszcza równoczesnej obecności obu pól. W kodach HL7 `unknown` oznacza oczekiwaną, ale nieznaną wartość; `not-performed` wskazuje, że procedura obserwacji nie została wykonana. Brak zapisu nie jest sam w sobie dowodem niewykonania. Nie wpisuj zera tylko po to, żeby pole liczbowe nie pozostało puste.

## Rozwiązany przykład

W fikcyjnej karcie pomiaru zakresu ruchu wskaźnik po wykonaniu symulacji wskazał 0 stopni. Zapis dotyczy rzeczywistego odczytu w tym scenariuszu, więc 0 należy do wartości, nie do opisu braku. Gdy wiadomo, że w innej próbie badania w ogóle nie wykonano, w scenariuszu testowym można zamiast wartości podać przyczynę `not-performed`. Zero nie rozstrzyga tu, czy rzeczywisty wynik kliniczny byłby prawidłowy.

## Zadanie

W fikcyjnej dokumentacji są trzy sytuacje:
1. Odczyt wykonano, ale jego liczby nie ma w przekazanej kopii i nie wiadomo, ile wynosiła.
2. Zespół potwierdził, że odczytu nie wykonano.
3. Po wykonaniu odczytu zapisano 0 stopni.

Dla każdej sytuacji wskaż, czy wpisujesz wartość, czy przyczynę braku. Oceń propozycję: „Dla pierwszego przypadku wpiszmy jednocześnie zero i unknown”.

## Odpowiedź i uzasadnienie

1. Bez wartości; `unknown` opisuje oczekiwany, lecz nieznany odczyt.
2. Bez wartości; `not-performed` opisuje potwierdzone niewykonanie.
3. Wartość 0 stopni; brak powodu nieobecności wartości.
4. Propozycja jest błędna podwójnie: zero nie zostało zmierzone, a połączenie wartości i przyczyny braku narusza regułę `obs-6`. W rzeczywistym systemie sprawdza się też uzgodnienia dotyczące używanego profilu FHIR.

Źródła: [HL7 FHIR R5, Observation](https://hl7.org/fhir/R5/observation-definitions.html#Observation.dataAbsentReason) i [HL7 Terminology, DataAbsentReason](https://terminology.hl7.org/5.5.0/CodeSystem-data-absent-reason.html). Dane są fikcyjne; lekcja nie interpretuje wyników klinicznych.
