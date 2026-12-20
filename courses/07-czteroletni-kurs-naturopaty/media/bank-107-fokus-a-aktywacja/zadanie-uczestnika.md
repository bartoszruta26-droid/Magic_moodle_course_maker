# Moduł 107. Zadanie: samo przejście fokusu czy świadoma aktywacja?

**Cel:** rozpoznać, kiedy interfejs zmienia kontekst od samego fokusu, i zaprojektować prostą próbę kontrolną. **Maksimum: 8 pkt.**

## Teoria i przykład rozwiązany

Fokus oznacza, która kontrolka odbierze następny klawisz. Aktywacja oznacza, że użytkownik wybrał jej działanie. WCAG 2.2, kryterium 3.2.1, wymaga, aby samo otrzymanie fokusu nie wywoływało zmiany kontekstu. Zmiana wyglądu obramowania nie jest zmianą kontekstu. Przejście do innej strony może nią być.

Przykład: klawisz Tab przenosi fokus na odsyłacz „Wróć do kursu”, ale strona pozostaje bez zmian. Dopiero Enter otwiera kurs. Samo otrzymanie fokusu nie zmieniło kontekstu.

## Zadanie

W fikcyjnym formularzu kursu zaobserwowano trzy zachowania:

| Kontrolka | Po przejściu na nią klawiszem Tab | Po świadomej aktywacji |
| --- | --- | --- |
| A „Plik instrukcji” | Otwiera się nowa karta, choć nie naciśnięto Enter. | Nie testowano. |
| B „Pokaż przykład” | Pojawia się mała podpowiedź obok; fokus i główny widok pozostają bez zmian. | Nie testowano. |
| C „Wróć do listy materiałów” | Zmienia się tylko obramowanie. | Enter otwiera listę materiałów. |

1. Oceń A, B i C **tylko w zakresie** kryterium 3.2.1. Przy każdej wskaż, co wywołuje zmianę lub dlaczego jej nie ma. **(3 pkt)**
2. Zaproponuj zmianę A, która zachowa możliwość otwarcia pliku. Zapisz oczekiwane zachowanie po Tab i po aktywacji. **(3 pkt)**
3. Zapisz dwa etapy testu bez myszy, które pomogą odróżnić oba zachowania po poprawce. **(2 pkt)**
