# 12.1. Rodzaj dokumentu a szeroka kategoria wyszukiwania

[Wróć do programu](../course.md) · [Rodzaj dokumentu a format załącznika](12_1_lekcja_typ_dokumentu_a_format_zalacznika.md)

**Cel:** Rozróżnisz dokładny rodzaj dokumentu od jego kategorii i wybierzesz pole, które odpowiada na pytanie o konkretny rodzaj zapisu.

## Teoria

W HL7 FHIR R5 pole `DocumentReference.type` opisuje konkretny rodzaj dokumentu, np. wypis lub notatkę o postępie. Pole `DocumentReference.category` klasyfikuje dokument szerzej, aby grupować odsyłacze i ułatwiać wyszukiwanie. Bazowy standard pozwala zapisać maksymalnie jeden element `type` i wiele elementów `category`; oba pola są opcjonalne. Lokalny profil może je dodatkowo ograniczać. Wartości pokazane poniżej to fikcyjne etykiety, nie oficjalne kody.

## Rozwiązany przykład

| Odsyłacz | Rodzaj (`type`) | Kategoria (`category`) |
| --- | --- | --- |
| A | notatka z postępu | rehabilitacja |
| B | podsumowanie wypisu | rehabilitacja |
| C | notatka z postępu | edukacja |

Wyszukanie kategorii „rehabilitacja” zwróci **A i B** w tej tabeli. Do wybrania samych notatek z postępu spośród nich potrzebne jest jeszcze kryterium rodzaju: pozostaje **A**. Sama kategoria nie daje odpowiedzi, czy plik jest wypisem ani czy dokument jest ostateczny.

## Ćwiczenie samodzielne

Dopisano odsyłacz D z kategoriami „rehabilitacja” i „edukacja”, ale bez zapisanego rodzaju. Wskaż wszystkie odsyłacze w kategorii „edukacja”. Następnie ustal, który ma **jawnie zapisany** rodzaj „notatka z postępu” w tej kategorii. Czy brak rodzaju w D oznacza, że na pewno nie jest taką notatką?

## Odpowiedź i uzasadnienie

Kategoria „edukacja” obejmuje **C i D**. Jawnie zapisaną notatką z postępu jest **C**. D może być notatką z postępu, ale nie wiadomo tego na podstawie tych metadanych. Nie zgadujemy rodzaju z kategorii. Jeśli wybór rodzaju ma znaczenie dla dalszego obiegu dokumentu, należy potwierdzić go w uprawnionym źródle.

**Źródło:** [HL7 FHIR R5, DocumentReference.type i DocumentReference.category](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.type). Ćwiczenie nie zawiera danych rzeczywistych ani nie zmienia systemu dokumentacji.
