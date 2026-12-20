# Moduł 49. Taka sama grubość ścianki rury, inny opór cieplny

**Cel:** porównaj opór cieplny dwóch ścianek cylindrycznych o tej samej grubości i różnych promieniach.

## Teoria

W płaskiej płycie z pomijalnym przepływem bocznym ciepło przechodzi przez pole przekroju, które nie zmienia się wzdłuż drogi. W ściance rury pole przewodzenia rośnie z promieniem: na promieniu r wynosi 2πrL, gdzie L to długość odcinka. Dlatego w ustalonym przewodzeniu promieniowym opór jednorodnej ścianki bez wewnętrznych źródeł ciepła wynosi:

**R = ln(r_zewn / r_wewn) / (2πkL)**

k to przewodność materiału w W/(m·K), a ln to logarytm naturalny. Oba promienie muszą być wyrażone w tej samej jednostce. R jest w K/W. Przy zadanej różnicy temperatur powierzchni moc przewodzenia wynosi ΔT/R.

## Rozwiązany przykład

Porównaj myślowo dwie rury o długości L = 1 m i przewodności k = 1 W/(m·K). Rura A ma promienie 1 i 2 cm, rura B 2 i 3 cm. Obie ścianki mają grubość 1 cm.

- A: ln(2/1)/(2π) ≈ **0,110 K/W**.
- B: ln(3/2)/(2π) ≈ **0,0645 K/W**.

Przy tej samej różnicy temperatur między powierzchniami rura B przewodzi więcej watów, bo jej opór jest mniejszy. Sama grubość nie wystarcza: przy większym promieniu w przewodzeniu uczestniczy większa powierzchnia.

## Zadanie samodzielne

Rura C ma promienie 2 i 4 cm. Długość i materiał są takie jak w rurze A. Porównaj opory oraz moce przewodzenia przy identycznej różnicy temperatur powierzchni. Czy dwukrotnie grubsza ścianka oznacza dwukrotnie większy opór?

## Odpowiedź i uzasadnienie

R_C = ln(4/2)/(2π) ≈ **0,110 K/W**, tyle samo co R_A. Proporcja promieni w obu rurach wynosi 2. Większa grubość przy większej powierzchni nie podwaja tu oporu. W przyjętym modelu moce przewodzenia też są jednakowe.

## Źródło i granice

[MIT Unified Engineering, §16.5.1: przewodzenie przez ściankę cylindryczną](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node119.html). Model pomija końce rury, konwekcję na obu powierzchniach i zmiany w czasie. Nie służy do ustalania temperatury ani czasu zabiegów.
