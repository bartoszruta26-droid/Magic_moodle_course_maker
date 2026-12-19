# Moduł 49. Zmiana kolejności warstw a temperatura styku

**Cel:** wyznaczysz moc przewodzenia i temperaturę na styku warstw w papierowym modelu oraz wskażesz, która z tych wielkości zmienia się po zamianie kolejności.

## Teoria

Opór cieplny opisuje, jaka różnica temperatury przypada na jednostkę mocy przepływu ciepła. W tym modelu dwie warstwy o stałych oporach są ułożone jedna za drugą, mają idealny styk, a ciepło nie odpływa bokami. Po ustaleniu warunków ta sama moc przechodzi przez obie warstwy. Opory dodają się, więc **moc = różnica temperatur na końcach ÷ suma oporów**. Spadek temperatury na jednej warstwie to **moc × opór tej warstwy**. Dwa końce modelu są utrzymywane w tych samych temperaturach przed zamianą i po niej. Nie opisujemy czasu nagrzewania, magazynowania ciepła ani odczucia dotyku.

## Rozwiązany przykład

Na kartce narysuj: **30°C | A | B | 20°C**, gdzie A ma opór 2 K/W, a B 3 K/W. Różnica 10 K dzielona przez 5 K/W daje **2 W**. Na A temperatura spada o 4 K, więc styk ma **26°C**. Na B spada o 6 K, do 20°C.

Po zamianie **30°C | B | A | 20°C** suma oporów pozostaje 5 K/W, a moc **2 W**. Teraz od gorącej strony najpierw jest B, więc styk ma **24°C**, nie 26°C.

## Ćwiczenie samodzielne

Narysuj dwa schematy ze stałymi temperaturami końców **31°C i 19°C**. W pierwszym od strony cieplejszej umieść kolejno C (1 K/W) i D (5 K/W); w drugim odwróć ich kolejność.

1. Oblicz moc przewodzenia w obu schematach.
2. Oblicz temperaturę styku w obu schematach. Sprawdź, czy oba spadki składają się na 12 K.
3. Na trzeciej kartce podano tylko temperatury końców i sumę oporów równą 6 K/W. Co obliczysz bez znajomości oporów poszczególnych warstw i ich kolejności?

## Odpowiedź i uzasadnienie

1. **2 W w obu schematach**, bo 12 K ÷ 6 K/W = 2 W.
2. C–D: na C spadek 2 K, na D 10 K, więc styk ma **29°C**. D–C: najpierw spadek 10 K, potem 2 K, więc styk ma **21°C**. Suma spadków w obu przypadkach to 12 K.
3. Obliczysz **moc 2 W**, ale nie temperaturę styku. Do niej potrzebujesz oporu pierwszej warstwy lub równoważnej informacji o spadku od cieplejszego końca.

To ćwiczenie rachunkowe, bez ogrzewania przedmiotów lub ciała i bez doboru parametrów zabiegowych.

[Wróć do programu semestru IV](../course.md#rok-ii--semestr-iv)

**Źródło:** [OpenStax, Fizyka dla szkół wyższych, tom 2, §1.6](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-2/pages/1-6-mechanizmy-przekazywania-ciepla), przykład przewodzenia przez połączone warstwy.
