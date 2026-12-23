# Moduł 63. Czas pozyskania materiału a czas utworzenia eksportu

**Cel:** wybrać właściwą datę do oceny okna pozyskania materiałów źródłowych w fikcyjnym przeglądzie dotyczącym fitoterapii. Czas: 10 minut.

## Teoria
Jedna informacja może być pozyskana, następnie zapisana w zestawieniu i jeszcze później wyeksportowana do pliku. Zgodnie z modelem pochodzenia danych W3C PROV czynność i jej wytwór to odrębne elementy; utworzenie nowego wytworu ma własny czas. Data pliku CSV nie jest automatycznie datą pozyskania każdego zawartego w nim materiału. Jeżeli pytanie dotyczy tego, kiedy pozyskano materiał, stosujemy udokumentowaną datę pozyskania. Nie zastępujemy jej datą eksportu.

## Rozwiązany przykład
Przegląd ćwiczeniowy obejmuje materiały pozyskane od 08:00 włącznie do 09:00 wyłącznie (wszystkie czasy UTC). Jeden materiał pozyskano o 07:55, drugi o 08:45. O 08:50 wyeksportowano oba w tym samym CSV. W oknie pozyskania znajduje się jeden z dwóch materiałów; dwa znajdują się w oknie eksportu. Wspólna data eksportu nie zmienia wcześniejszej czynności.

## Ćwiczenie samodzielne
W fikcyjnym rejestrze źródeł, w tym samym dniu, okno pozyskania wynosi [10:00,11:00) UTC. Każda karta oznacza inny materiał szkoleniowy.

| Karta | Pozyskanie materiału | Utworzenie eksportu |
|---|---|---|
| A | 09:50 | 10:10 |
| B | 10:15 | 11:05 |
| C | nieustalone | 10:40 |
| D | 11:00 | 11:10 |

1. Określ dla A–D stan zgodności z oknem pozyskania: w oknie, poza oknem, nieustalone.
2. Ile materiałów można potwierdzić w oknie? Jaka jest maksymalna możliwa liczba?
3. Ile kart znalazłoby się w oknie, gdyby błędnie użyto czasu eksportu? Wskaż, które karty zmieniłyby klasyfikację.
4. Zaproponuj dwa odrębne pola metadanych i sposób opisania braku.

## Odpowiedź i uzasadnienie
- A i D są poza oknem pozyskania (D należy do następnego okna); B jest w oknie; C nieustalona. Dolna granica 1 z 4, górna 2 z 4.
- Według czasu eksportu w oknie są A i C, czyli dwie karty. Ten wynik nie potwierdza wniosku o pozyskaniu i błędnie wyłącza B, włącza A oraz zastępuje nieustalony stan C.
- Przykładowe pola: `acquiredAt` i `exportedAt` wraz ze źródłem informacji oraz oznaczeniem brakującego czasu. Nie kopiuj wartości z drugiego do pierwszego; zachowaj oddzielnie ślad eksportu.

Dane nie oceniają skuteczności ani bezpieczeństwa preparatu. Kryterium dotyczy wyłącznie udokumentowanego procesu zbierania dowodów, a nie jakości badania, przeciwwskazań lub leczenia.

Źródło: [W3C PROV-DM, §5.1.2–5.1.3](https://www.w3.org/TR/prov-dm/#component1), odczyt 23.12.2026.
