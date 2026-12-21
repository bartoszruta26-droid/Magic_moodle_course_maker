# 4.12. Sygnał wykryty nie zawsze daje wynik ilościowy

**Cel:** rozpoznasz trzy stany w fikcyjnym raporcie i nie zamienisz braku wiarygodnej liczby na zero.

## Teoria

Granica wykrywalności (LOD) dotyczy tego, jak niski poziom można wykrywać daną metodą przy określonych założeniach. Granica oznaczalności ilościowej (LOQ) dotyczy najniższego poziomu, dla którego metoda spełnia przyjęte wymagania pomiaru ilościowego. Odpowiedź na pytanie „czy zarejestrowano sygnał?” nie jest tym samym co odpowiedź „ile wiarygodnie zmierzono?”. LOD nie jest sam w sobie prostym progiem decyzji dla każdego pojedynczego odczytu. W tej symulacji informacja o wykryciu jest podana osobno, a status ilościowy porównujemy tylko z zadeklarowaną granicą metody.

## Przykład rozwiązany

Fikcyjna metoda podaje LOQ 9 jednostek. System osobno odnotował „sygnał wykryty”, ale pomocnicze oszacowanie 6 jest poniżej LOQ. Opis ćwiczeniowy brzmi „wykryto; poniżej granicy oznaczalności ilościowej”, a nie „dokładny wynik 6” ani „0”. Nie jest to wskazówka dotycząca formatu dowolnego laboratorium.

## Zadanie samodzielne

Dla tej samej fikcyjnej metody o LOQ 9 jednostek podano trzy karty:

- A: „nie wykryto”, brak wyniku ilościowego.
- B: „wykryto”, oszacowanie pomocnicze 7.
- C: „wykryto”, raportowany wynik ilościowy 10, zaakceptowany w kontroli jakości tej symulacji.

Zapisz w jednym zdaniu treść, którą można wiernie przenieść z każdej karty. Uzasadnij, której wolno użyć jako wyniku ilościowego. Czy A oznacza, że ilość na pewno wynosi zero?

## Odpowiedź i uzasadnienie

A: „Nie wykryto w warunkach tej metody; brak wyniku ilościowego”. To nie dowód zera. B: „Sygnał wykryto, poniżej granicy oznaczalności ilościowej”. Nie podajemy 7 jako równoważnego wyniku ilościowego. C: „Raportowany wynik ilościowy: 10 jednostek” w granicach warunków zadania. Żadna z tych etykiet nie jest progiem rozpoznania choroby ani samodzielną oceną zdrowia.

Źródła: [Eurachem, The Fitness for Purpose of Analytical Methods, wyd. 3 — LOQ](https://www.eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf#page=42) i [podstawa pojęcia LOD](https://www.eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf#page=71).
