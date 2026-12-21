# 3.11. Co spowodowało kolejny pomiar, a z czego obliczono wynik?

**Cel:** w fikcyjnej karcie odróżnisz wcześniejszą obserwację, która wywołała nowy odczyt, od danych użytych do wyliczenia wyniku.

## Teoria

W HL7 FHIR R5 fragment `Observation.triggeredBy` pozwala wskazać obserwację, która była powodem wykonania kolejnej. Pole `Observation.derivedFrom` pozwala wskazać źródło, z którego wynik wyprowadzono. To dwa różne pytania: „dlaczego wykonano ten krok?” oraz „na których danych opiera się ta wartość?”. Kolejność wpisów nie wystarcza do ustalenia żadnej z tych relacji.

## Przykład rozwiązany

Fikcyjny odczyt A = 12 zawiera prośbę o powtórzenie z powodu ruchu stanowiska. Odczyt B = 14 wykonano właśnie w odpowiedzi na A. B wskazuje A jako obserwację wyzwalającą; liczby 14 nie obliczono z 12. Następnie zapisano różnicę C = 14 − 12 = 2. C ma A oraz B jako źródła obliczenia. Sama różnica nie mówi, czemu pierwszy odczyt był inny.

## Zadanie samodzielne

- Zapis P = 11 ma wskazaną przyczynę ponowienia odczytu.
- Nowy odczyt Q = 14 wykonano w odpowiedzi na P.
- System pokazał różnicę R = Q − P.
- W eksporcie jest też odczyt S = 14 zapisany później, ale nie ma adnotacji o jego związku z pozostałymi.

Wskaż pola dla powiązania Q z P oraz dla powiązania R z jego danymi. Oblicz R. Czy wartość lub czas S wystarczają do przypisania mu relacji?

## Odpowiedź i uzasadnienie

Q wskazuje P w `triggeredBy.observation`. R wynosi **3** i odnosi się do Q oraz P przez `derivedFrom`. Dla S relacja jest **nieustalona**: zgodna liczba i późniejsza godzina niczego tu nie dowodzą. W ćwiczeniu nie tworzymy pełnego rekordu FHIR ani nie wnioskujemy o stanie zdrowia.

Źródło: [HL7 FHIR R5 – definicje pól Observation](https://hl7.org/fhir/R5/observation-definitions.html#Observation.triggeredBy).
