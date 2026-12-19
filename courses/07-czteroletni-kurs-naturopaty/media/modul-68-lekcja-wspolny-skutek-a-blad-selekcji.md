# Moduł 68. Wspólny skutek: jak wybór kart tworzy pozorną zależność

**Cel:** rozpoznać, kiedy warunek wejścia do analizy sam potrafi wytworzyć zależność między dwiema cechami.

## Teoria

Wspólna przyczyna może wpływać na obie obserwowane cechy: A ← Z → B. Wspólny skutek ma odwrotne strzałki: A → S ← B. Jeżeli oglądamy tylko rekordy z określoną wartością S, związek między A i B w tej podgrupie może powstać wskutek samego doboru rekordów. Pytanie do raportu brzmi: **czy każda z dwóch cech mogła wpłynąć na to, że rekord znalazł się w analizie?**

## Przykład rozwiązany

W fikcyjnej symulacji A i B to niezależnie przydzielane znaczniki „niebieski” i „trójkąt”. W talii 40 kart każda kombinacja występuje 10 razy. W całej talii trójkąt ma 10/20 kart niebieskich i 10/20 nieniebieskich, w obu grupach 50%.

Do analizy trafia każda karta niebieska **lub** z trójkątem, włącznie z kartami spełniającymi oba warunki. Zostaje 30 kart. Wśród wybranych kart niebieskich trójkąt ma 10/20 (50%), a wśród wybranych nieniebieskich 10/10 (100%). Niebieski kolor nie usuwa trójkątów. Karta bez niebieskiego mogła przejść przez filtr tylko dzięki trójkątowi.

## Praktyka samodzielna

Nowa talia ma 80 kart, po 20 w każdej kombinacji oznaczeń A i B. Do zestawu wchodzi każda karta z A bez względu na B. Z kart bez A wchodzą wszystkie karty z B, ale tylko 5 kart bez B.

1. Oblicz odsetek kart z B w pełnej talii osobno dla kart z A i bez A.
2. Oblicz te dwa odsetki w wybranym zestawie. Zapisz mianowniki.
3. Dokończ wniosek: „Różnica po selekcji pokazuje …, ale nie dowodzi …”. Wskaż wspólny skutek.

## Odpowiedź i uzasadnienie

1. W obu pełnych grupach odsetek wynosi 20/40 = **50%**.
2. W wybranym zestawie dla kart z A jest to 20/40 = **50%**; dla kart bez A 20/25 = **80%**. Mianownik drugiej grupy maleje, ponieważ filtr usuwa 15 kart bez A i bez B.
3. Różnica pokazuje, jak reguła wyboru zmieniła skład analizowanej podgrupy. Nie dowodzi, że A wpływa na B. Wspólnym skutkiem jest **włączenie karty do analizy**. W rzeczywistym raporcie warto sprawdzić, kto nie trafił do analizy i z jakiego powodu; sama tabela włączonych nie odtwarza brakujących grup.

Karty są fikcyjne. Lekcja uczy czytania dowodów, a nie oceny zdrowia lub skuteczności konkretnej praktyki.

**Źródło:** [Hernán, Hernández-Díaz i Robins, „A structural approach to selection bias”](https://pubmed.ncbi.nlm.nih.gov/15308962/).
