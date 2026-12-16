# 5.11. Widoczna wersja pośrednia a stan rejestru

**Cel:** odróżnić istnienie wersji, jej aktualność w danym momencie i czas zmiany. Przykład dotyczy fikcyjnego rejestru opisów obrazowych, bez danych pacjentów i bez interpretacji obrazów.

Kontrola o 10:00 pokazała w polu „Aktualna” wersję V1, a kontrola o 14:00 pokazała V3. W kilku niezależnych wariantach uczący się znajduje dodatkowy ślad dotyczący V2.

| Wariant | Dodatkowy ślad | Co można stwierdzić? |
| --- | --- | --- |
| A | O 12:00 w katalogu roboczym jest plik V2, ale nie ma kontroli rejestru. | Plik istniał w katalogu. Nie wiadomo, czy V2 kiedykolwiek była aktualna w rejestrze. |
| B | O 12:00 wiarygodny odczyt tego samego rejestru pokazuje „Aktualna: V2”. | V2 była aktualna o 12:00. Nie znamy momentu jej wprowadzenia ani jak długo obowiązywała. |
| C | O 15:00 V2 widnieje w archiwum dostępnych wersji, bez historii statusu. | V2 jest dostępna w archiwum. Nie można z tego ustalić jej statusu między 10:00 a 14:00. |
| D | Rejestr zmian zawiera potwierdzony wpis „V2 ustawiono jako aktualną o 11:40”. | Można wskazać zdarzenie o 11:40; nie potwierdza to stanu o 12:00, jeśli historia nie jest kompletna. |

**Pytanie kontrolne:** Czy B i D odpowiadają na to samo pytanie? Nie. B potwierdza stan w chwili odczytu, D potwierdza zdarzenie zmiany. Żaden ślad sam nie dowodzi pełnej ciągłości stanu.

Materiał poprzedzający: [sprawdzenie rejestru a czas aktualizacji](5_11_sprawdzenie_rejestru_a_czas_aktualizacji.md).
