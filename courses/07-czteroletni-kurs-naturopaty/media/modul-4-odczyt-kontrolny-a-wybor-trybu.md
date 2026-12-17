# Moduł 4 — Kiedy odczyt kontrolny rozstrzyga tryb, a kiedy pomiar?

**Rok I, semestr I.** Fikcyjny, papierowy model pomiaru, bez interpretacji zdrowotnej. Ekran zachował etykietę **3,00** dla jednego z dwóch odczytów źródłowych x: **2,998** albo **3,003**. Nie wiemy, czy ekran zaokrągla do setnych z połową w górę, czy obcina cyfry po setnych. W modelu różnica średnich A − B to (3 − x)/3.

Rozważ trzy niezależne sytuacje. W każdej dodatkowy przyrząd pokazuje etykietę **3,00** dla dokładnie znanego odczytu kontrolnego.

| Odczyt kontrolny i powiązanie | Co wiadomo o trybie na ekranie głównym? | Co wiadomo o pomiarze głównym? |
|---|---|---|
| 2,996; potwierdzono ten sam tryb na obu ekranach | Tylko zaokrąglenie: obcięcie dałoby 2,99. | Możliwe 2,998 albo 3,003; znak różnicy pozostaje nieznany. |
| 3,007; potwierdzono ten sam tryb | Tylko obcięcie: zaokrąglenie dałoby 3,01. | Tylko 3,003; A − B = −0,001, czyli A < B. |
| 3,007; brak potwierdzonego wspólnego trybu | Obcięcie ustalono tylko dla przyrządu kontrolnego. | Możliwe oba odczyty; nie wolno przenosić trybu na ekran główny. |

**Pytanie:** dlaczego w pierwszym wierszu ustalenie trybu nie ustala tożsamości pomiaru, a w drugim tak?

**Klucz:** zaokrąglenie przekształca oba odczyty główne w tę samą etykietę. Przy obcięciu tylko 3,003 daje 3,00. Wspólny tryb trzeba potwierdzić niezależnie od podobieństwa etykiet.

Zobacz też: [Dwa możliwe przypisania tej samej etykiety](modul-4-dwa-mozliwe-przypisania-etykiety.md).
