# Endokrynologia 4.12. Kiedy pobrano próbkę, a kiedy otrzymało ją laboratorium?

**Cel:** rozdzielić czas pobrania od przyjęcia próbki i obliczyć odstęp tylko wtedy, gdy oba potrzebne czasy są znane. **Maksimum: 8 pkt.**

## Teoria i przykład rozwiązany

W FHIR R5 `Specimen.collection.collected[x]` opisuje chwilę lub przedział pobrania, a `Specimen.receivedTime` opisuje otrzymanie próbki przez laboratorium. Jeżeli pobranie ma przedział, do obliczenia czasu **od końca pobrania** używamy końca tego przedziału. W fikcyjnym przykładzie pobranie trwa od 08:00 do 08:20, a próbkę otrzymano o 08:55. Otrzymano ją **35 minut po zakończeniu pobrania**, nie 55 minut. To nie jest czas samego transportu, ponieważ w tym odstępie próbka mogła też czekać na odbiór.

## Zadanie

Wszystkie poniższe wpisy są fikcyjne i używają tej samej strefy czasowej. Godziny podano w skrócie, nie są to kompletne wartości FHIR.

| Próbka | Dostępna informacja o pobraniu | Otrzymanie przez laboratorium |
| --- | --- | --- |
| A | 6 lutego o 23:50, zapisano jedną chwilę | 7 lutego o 00:25 |
| B | 7 lutego od 07:10 do 07:35 | 7 lutego o 08:00 |
| C | Brak zapisu | 7 lutego o 08:15 |

1. Dla A i B wskaż, które dane zapisać jako czas pobrania, a które jako czas otrzymania. Zachowaj przedział B. **(4 pkt)**
2. Oblicz i podpisz odstęp dla A oraz B: od zapisanej chwili pobrania albo od końca pobrania. **(2 pkt)**
3. Czy można obliczyć taki sam odstęp dla C? Czy z samego odstępu dla A lub B można ustalić jakość próbki? Uzasadnij obie odpowiedzi. **(2 pkt)**

Nie stosuj żadnych progów dopuszczenia próbki. Zadanie dotyczy dokumentacji, nie oceny klinicznej.
