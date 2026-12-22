# 2.11. Data przeglądu formularza nie zmienia daty jego zatwierdzenia

**Cel:** rozpoznasz trzy daty dokumentacji formularza FHIR R5 i opiszesz, czego nie można wywnioskować z jednej daty w raporcie.

## Teoria

W FHIR R5 **Questionnaire.approvalDate** opisuje zatwierdzenie treści przez wydawcę. **lastReviewDate** mówi o ostatnim przeglądzie treści; kolejny przegląd sam w sobie nie przesuwa daty pierwotnego zatwierdzenia. **Questionnaire.date** mówi, kiedy formularz ostatnio istotnie się zmienił; standard wiąże jego aktualizację m.in. ze zmianą wersji biznesowej lub statusu. To pola dotyczące szablonu, nie chwili, w której ktoś odpowiedział na pytania.

## Rozwiązany przykład

W fikcyjnym formularzu szkoleniowym wydawca zatwierdził treść 8 stycznia, zmienił wersję biznesową 10 lutego, a 4 marca wykonał udokumentowany przegląd bez zmian. W tej karcie **approvalDate** to 8 stycznia, **date** to 10 lutego, **lastReviewDate** to 4 marca. Z daty marcowej nie wynika, że zmieniła się treść, wersja lub osoba odpowiadająca.

## Samodzielna praktyka

Odczyt formularza A pokazuje **approvalDate** 12 stycznia, **date** 2 kwietnia i **lastReviewDate** 20 marca. Odczyt B pokazuje tylko **date** 2 kwietnia, bez daty zatwierdzenia i przeglądu. Uczestnik mówi: „Oba zatwierdzono ponownie 2 kwietnia i tego dnia zebrano odpowiedzi”. Oceń to zdanie i zaproponuj zapis dla obu formularzy.

## Odpowiedź i uzasadnienie

W A ostatnia zmiana jest odnotowana 2 kwietnia, a ostatni udokumentowany przegląd 20 marca. W B znamy tylko datę zmiany. W A pozostaje data zatwierdzenia 12 stycznia, a w B nie da się jej wywnioskować. Żaden formularz nie ustala terminu zebrania odpowiedzi: do tego potrzebny jest odrębny zapis odpowiedzi. Jeżeli w eksporcie jest tylko jedna kolumna „Data”, trzeba sprawdzić, które pole z niej pochodzi, zamiast wpisywać to samo do pozostałych pól.

Źródło: [HL7 FHIR R5, Questionnaire: date, approvalDate, lastReviewDate](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.approvalDate). Daty i formularze są fikcyjne.
