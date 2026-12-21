# 12.1. Dokumentacja: opisana czynność a typ raportu

**Cel:** rozpoznasz, kiedy typ dokumentu mówi tylko o rodzaju raportu, a pole zdarzenia wskazuje konkretną opisaną czynność.

## Teoria

W HL7 FHIR R5 pole `DocumentReference.type` określa rodzaj dokumentu. Pole `DocumentReference.event` opisuje główne czynności kliniczne, które dokument przedstawia. Może zawierać więcej niż jedną pozycję lub nie zawierać żadnej. Zdarzenie może doprecyzować typ ogólny, ale nie powinno być z nim sprzeczne. Brak podanej czynności w metadanych nie oznacza, że w treści niczego nie opisano.

## Rozwiązany przykład

W fikcyjnym indeksie widnieje typ „raport z procedury” i zdarzenie „spirometria”. Typ mówi, jakiego rodzaju dokument otwieramy, a zdarzenie doprecyzowuje temat. Z pól nie wynika jeszcze, czy wynik był prawidłowy ani co stwierdzono.

## Zadanie

Odsyłacz A ma typ „raport z procedury” i zdarzenie „spirometria”. Odsyłacz B ma identyczny typ, ale bez zdarzenia. W odsyłaczu C typ wyraźnie wskazuje raport ze spirometrii, natomiast jedyne zdarzenie wskazuje inną, niepowiązaną procedurę i w notatce ćwiczenia przyjęto, że oba pola mają opisywać tę samą czynność. Który raport można znaleźć na podstawie samego pola `event` jako raport o spirometrii? Jak opiszesz B i C?

## Odpowiedź i uzasadnienie

**A** pasuje według pola `event`. Dla **B** zapisz „czynności nie określono w tym polu”; sprawdzenie treści to osobny krok. Dla **C** zgłoś sprzeczne metadane do wyjaśnienia, nie wybieraj po cichu jednej wersji. Przykład używa etykiet dydaktycznych, nie prawdziwych danych ani kodów klinicznych.

Źródło: [HL7 FHIR R5, DocumentReference.event](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.event).
