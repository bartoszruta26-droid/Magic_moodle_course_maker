# 12.6. Plan opieki: problem, informacja pomocnicza i cel

**Cel:** przypiszesz trzy elementy fikcyjnego opisu do pól planu FHIR R5, nie myląc problemu objętego planem z informacją, która tylko pomogła go opracować.

## Teoria

- `CarePlan.addresses` wskazuje problemy, obawy lub ryzyka, którymi zajmuje się dany plan. W FHIR R5 można użyć opisu kodowanego (`concept`), gdy wystarcza do określenia problemu, albo odwołania do rekordu `Condition` (`reference`), gdy potrzebne są jego szczegóły. Nie trzeba dublować tego samego problemu w obu postaciach.
- `CarePlan.supportingInfo` wskazuje zapisy, które miały wpływ na opracowanie planu, choć nie muszą same określać problemu objętego planem.
- `CarePlan.goal` odsyła do zamierzonego celu. Sam odsyłacz nie jest dowodem jego osiągnięcia.

Źródło: [HL7 FHIR R5, CarePlan: definitions](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.addresses).

## Rozwiązany przykład

W fikcyjnej karcie zapisano, że plan obejmuje trudność w prowadzeniu dziennika obserwacji. Istnieje osobny rekord tego problemu z datą pierwszej wzmianki. Na sposób udostępnienia materiałów wpłynęła notatka o braku dostępu do wydruku. Osobny cel mówi, że uczestnik samodzielnie odnajdzie zapis z podanego dnia.

Problem z rekordem trafia do `addresses.reference`, notatka o wydruku do `supportingInfo`, a odsyłacz do celu do `goal`. Brak dostępu do wydruku wpływa na formę materiału, ale nie jest w tym przykładzie dodatkowym problemem objętym planem.

## Zadanie samodzielne

W drugim fikcyjnym planie:

1. Zespół chce uporządkować zgłoszoną trudność w odróżnianiu wpisów z dwóch dni. W ewidencji jest już odrębny rekord problemu z istotną datą.
2. Przy wyborze wzoru uwzględniono notatkę, że dotychczasowe kartki są jednokolumnowe.
3. Zamierzony wynik to poprawne przypisanie dwóch przykładowych wpisów do dni. Oddzielny rekord celu nie zawiera oceny wykonania.

Dobierz pola i napisz, czy na ich podstawie można uznać zadanie za wykonane.

## Odpowiedź i uzasadnienie

1. `addresses.reference`: plan obejmuje problem, do którego prowadzi istniejący rekord z datą. Nie dodawaj drugiego wpisu opisującego ten sam problem tylko po to, żeby wypełnić również `concept`.
2. `supportingInfo`: notatka miała wpływ na wybór wzoru, lecz przykład nie mówi, że plan ma zmienić dotychczasowe kartki.
3. `goal`: poprawne przypisanie wpisów to zamierzony wynik. Żadne z tych pól nie zastępuje udokumentowanej oceny wykonania.

Ćwiczenie dotyczy dokumentowania. Nie stanowi rozpoznania ani zalecenia klinicznego.
