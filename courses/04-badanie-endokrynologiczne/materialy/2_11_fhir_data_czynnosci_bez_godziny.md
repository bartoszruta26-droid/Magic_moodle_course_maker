# 2.11. Znana data czynności nie jest znaną godziną

**Cel:** zapisać tylko taki porządek zdarzeń i taki odstęp, na jakie pozwala precyzja dokumentacji.

## Teoria

FHIR R5 pozwala zapisać `Provenance.occurredDateTime` z precyzją daty, bez godziny. `Provenance.recorded` opisuje chwilę wpisania informacji do rejestru. Dokładna godzina rejestracji nie uzupełnia brakującej godziny czynności. Daty z różnych dni pozwalają czasem ustalić kolejność, choć nie pozwalają obliczyć dokładnego odstępu. Dwie wartości w tym samym dniu, z których jedna nie ma godziny, nie wystarczają do ustalenia kolejności bez dodatkowego dowodu.

## Przykład rozwiązany

Fikcyjny przegląd odpowiedzi ma zapisaną datę 17 czerwca, a wpis w rejestrze 18 czerwca o 08:15. Przy wspólnej strefie czasowej czynność datowana na 17 czerwca jest wcześniejsza od wskazanego wpisu. Nie da się jednak powiedzieć, czy opóźnienie wyniosło dokładnie 24 godziny. Data bez czasu nie oznacza północy.

## Ćwiczenie samodzielne

Wszystkie wpisy są fikcyjne i używają tego samego przesunięcia +02:00.

| Karta | Czas czynności | Czas rejestracji |
|---|---|---|
| A | 17 czerwca, tylko data | 18 czerwca 08:15 |
| B | 18 czerwca, tylko data | 18 czerwca 08:15 |
| C | 18 czerwca 07:55 | 18 czerwca 08:15 |

Dla każdej karty zapisz, czy z podanej precyzji można ustalić kolejność. Gdzie można obliczyć dokładny odstęp w minutach? Napisz krótkie zdanie do protokołu dla karty B.

## Odpowiedź i uzasadnienie

A: data czynności jest wcześniejsza, lecz odstęp w minutach nieustalony. B: „Zapisano datę czynności i dokładną godzinę rejestracji. Nie udokumentowano godziny czynności; sama precyzja wpisów nie pozwala obliczyć odstępu ani potwierdzić kolejności w ciągu dnia”. Jeśli proces niezależnie gwarantuje, że wpis powstaje po czynności, byłby to osobny dowód, nie wynik odczytu godziny. C: czynność poprzedza rejestrację o 20 minut przy podanej precyzji.

Źródła: [HL7 FHIR R5, typy dateTime i instant](https://hl7.org/fhir/R5/datatypes.html) oraz [Provenance](https://hl7.org/fhir/R5/provenance.html). Przykłady nie zawierają danych pacjentów.
