# 12.1. Cztery klatki to nie cztery strony

**Cel:** rozróżnić liczbę klatek obrazu od liczby stron wydruku i nie zgadywać brakującej liczby klatek.

## Teoria

W HL7 FHIR R5 pole `Attachment.frames` opisuje liczbę klatek załączonego obrazu, np. złożonego z wielu warstw zapisu lub animowanej grafiki. Specyfikacja wymaga podania tej wartości, jeśli obraz ma więcej niż jedną klatkę. Jeśli odbiorca nie dostał wartości, nie powinien zakładać, że obraz jest jednoklatkowy. Pole `Attachment.pages` opisuje natomiast liczbę stron przy wydruku załącznika. Obie liczby dotyczą konkretnego załącznika, nie liczby dokumentów w kartotece.

## Przykład rozwiązany

Fikcyjna pomoc do szkolenia występuje jako czteroklatkowa grafika i jako dokument do druku, który układa cztery przykładowe obrazy na dwóch stronach. Dla grafiki zapis `frames: 4` mówi, że podgląd powinien umożliwić obejrzenie czterech klatek. Dla dokumentu `pages: 2` mówi o dwóch stronach wydruku. Nie ma sprzeczności: pola opisują różne sposoby prezentacji treści.

## Zadanie samodzielne

Zespół otrzymuje trzy fikcyjne wiersze z metadanymi. Pliki nie zostały jeszcze otwarte.

| Załącznik | Zapis |
|---|---|
| A. Grafika szkoleniowa | `frames: 6`, brak liczby stron |
| B. Dokument do druku | `pages: 3`, brak liczby klatek |
| C. Grafika o niepełnych metadanych | brak obu wartości |

1. Co można zgłosić dla A i B, nie przeliczając klatek na strony ani odwrotnie?
2. Czy dla C można wyświetlić „1 klatka” jako wartość domyślną?
3. Później okazuje się, że grafika C rzeczywiście ma dwie klatki. Co trzeba uzupełnić w metadanych i dlaczego?

### Odpowiedź i uzasadnienie

1. **A:** sześć zapisanych klatek, brak informacji o wydruku. **B:** trzy strony wydruku; nie wyciągamy z tego liczby klatek.
2. **Nie.** Niepodana liczba może być nieznana. Uczciwy komunikat to np. „Liczba klatek nieustalona”.
3. W metadanych C należy zapisać **`frames: 2`**, jeśli wynik został zweryfikowany; wtedy program może dobrać podgląd obsługujący wiele klatek. Nie należy uzupełniać `pages` jako wartości zastępczej.

Ćwiczenie nie dotyczy rozpoznawania zmian na obrazie ani danych rzeczywistych. Poprawne metadane nie są dowodem, że dany podgląd rzeczywiście otworzył i wyświetlił wszystkie klatki.

**Źródło:** [HL7 FHIR R5: Attachment.frames i Attachment.pages](https://hl7.org/fhir/R5/datatypes-definitions.html#Attachment.frames).
