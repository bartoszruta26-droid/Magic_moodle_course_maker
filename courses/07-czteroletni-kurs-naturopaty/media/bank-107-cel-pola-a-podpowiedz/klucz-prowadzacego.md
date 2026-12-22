# Klucz prowadzącego · Czy podpowiedź potwierdza cel pola? (8 pkt)

- 1 pkt: A nieprawidłowo oznaczone; typ opisuje format wejścia, a podpowiedź może wynikać z reguł przeglądarki.
- 1 pkt: B prawidłowo oznaczone w zakresie 1.3.5: własny telefon ma odpowiedni znacznik, niezależnie od podpowiedzi.
- 1 pkt: C nieprawidłowo oznaczone, bo kod pocztowy nie jest nazwą kraju.
- 1 pkt: D poza zakresem tego kryterium: tytuł fikcyjnego warsztatu nie jest jednym z wymienionych celów pola dotyczącego użytkownika.
- 1 pkt: A otrzymuje `autocomplete="tel"`.
- 1 pkt: C otrzymuje `autocomplete="postal-code"`.
- 1 pkt: próba odczytuje atrybut na rzeczywistym polu makiety i porównuje jego znaczenie z oczekiwanym „Twoim kodem pocztowym”.
- 1 pkt: brak podpowiedzi w pustym profilu nie jest niezgodnością; zapisana sugestia też nie byłaby samodzielnym dowodem zgodności.

Punktuj uzasadnienia, nie samą obecność dowolnego atrybutu. Nie oceniaj całego formularza na podstawie jednej cechy. [Źródło: W3C, WCAG 2.2, 1.3.5](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html).
