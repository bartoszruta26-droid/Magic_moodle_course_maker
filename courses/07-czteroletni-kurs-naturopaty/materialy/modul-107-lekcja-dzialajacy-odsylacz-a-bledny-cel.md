# Moduł 107. Działający technicznie odsyłacz może prowadzić do niewłaściwej treści

**Cel:** sprawdzisz oddzielnie istnienie celu i zgodność jego treści z etykietą odsyłacza. Czas: 10 minut.

## Teoria

Jednoznaczna nazwa odsyłacza ma informować, czego użytkownik może oczekiwać po kliknięciu. WCAG 2.2, kryterium 2.4.4, dotyczy możliwości ustalenia celu odsyłacza z jego tekstu albo powiązanego kontekstu. Nawet poprawne technicznie powiązanie z istniejącym identyfikatorem nie wystarcza, kiedy opis przewiduje inną treść. Nie oceniamy wyłącznie tego, że strona przewinęła się do jakiejś sekcji.

## Rozwiązany przykład

W fikcyjnej karcie lekcji etykieta „Przykład rozwiązany” prowadzi do sekcji o identyfikatorze `#teoria`, której nagłówek brzmi „Teoria”. Fragment istnieje i jest unikatowy, ale etykieta nie opisuje celu. Jeśli zadaniem odsyłacza pozostaje otwarcie rozwiązanego przykładu, należy zmienić jego adres na właściwy fragment, nie tylko skracać tekst. Najpierw ustalamy przeznaczenie, potem poprawiamy adres lub etykietę.

## Zadanie

Poniższy fragment to model jednej strony kursu; identyfikatory są fikcyjne. Przeznaczenie odsyłaczy A–D podano w etykietach i nie ma go zmieniać.

| ID sekcji | Nagłówek |
|---|---|
| teoria | Teoria |
| przyklad | Przykład rozwiązany |
| praktyka | Ćwiczenie samodzielne |
| klucz | Klucz odpowiedzi |

| Odsyłacz | Tekst | Adres |
|---|---|---|
| A | Teoria | #teoria |
| B | Otwórz ćwiczenie samodzielne | #klucz |
| C | Sprawdź klucz odpowiedzi | #praktyka |
| D | Przykład rozwiązany | #przyklad |
| E | Zasady oceniania | #rubryka |

1. Ustal, ile odsyłaczy ma istniejący cel, a ile ma cel zgodny z etykietą.
2. Popraw adresy B i C bez zamiany ich przeznaczenia.
3. Co z E? Czy można potwierdzić jego działanie, jeśli nie ma sekcji rubryka?
4. Podaj dwa niezależne warunki sprawdzenia poprawki przed udostępnieniem karty.

## Odpowiedź i uzasadnienie

A–D mają istniejący cel, ale tylko A i D prowadzą do zapowiadanej treści: 4/5 technicznie istnieją, 2/5 potwierdzono zgodny cel. B → #praktyka, C → #klucz. E brak celu w tej wersji strony: potrzebna właściwa sekcja albo potwierdzony adres materiału, nie odnośnik do losowej sekcji. Po naprawie sprawdzamy (1) unikatowy istniejący identyfikator, (2) zgodność tekstu, nagłówka i rzeczywistej treści. Na rzeczywistej stronie dodatkowo sprawdzamy nawigację klawiaturą i technologią wspomagającą. Ten papierowy przykład nie stanowi pełnego audytu dostępności ani potwierdzenia działania Moodle.

Źródło: [W3C WAI, WCAG 2.2 – Understanding 2.4.4 Link Purpose (In Context)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html).
