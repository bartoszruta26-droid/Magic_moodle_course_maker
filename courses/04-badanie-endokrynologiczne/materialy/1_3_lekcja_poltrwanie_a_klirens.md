# 1.3 · Taki sam czas półtrwania nie oznacza takiego samego klirensu

**Cel:** w prostym modelu sygnału hormonalnego rozróżnij klirens, tempo usuwania i czas półtrwania.

## Teoria

Klirens `CL` wyraża się jako objętość na jednostkę czasu. Nie jest samą ilością usuwaną w tym czasie. W modelu, w którym usuwanie jest proporcjonalne do stężenia `C`, tempo usuwania wynosi `CL × C`. Jeżeli modelowa objętość dystrybucji `V` jest stała, to całkowita ilość sygnału wynosi `V × C`. Po wyłączeniu dopływu, w takim modelu z jedną dobrze wymieszaną przestrzenią, ułamek aktualnej ilości usuwany na jednostkę czasu opisuje stała `CL/V`. Czas półtrwania wynosi więc `ln(2) × V/CL`. Objętość w tym rachunku jest parametrem modelu, nie odczytem objętości narządu.

## Rozwiązany przykład

W modelu A `V = 2 L` i `CL = 1 L/h`; w modelu B `V = 4 L` i `CL = 2 L/h`. Oba mają `CL/V = 0,5 1/h`, zatem czas półtrwania wynosi około 1,39 h. Jeżeli oba zaczynają przy stężeniu 3 żetony/L, A usuwa na początku 3 żetony/h, a B 6 żetonów/h. Czas potrzebny na utratę połowy jest taki sam, bo B zaczyna też z dwukrotnie większą ilością.

## Zadanie

W modelu X `V = 3 L`, a w Y `V = 6 L`. Klirens obu to 1,5 L/h, a stężenie początkowe to 4 żetony/L. W którym modelu początkowe tempo usuwania jest większe? Oblicz oba czasy półtrwania i uzasadnij różnicę.

## Odpowiedź i uzasadnienie

W obu modelach początkowo znika **6 żetonów/h**: iloczyn klirensu i stężenia jest identyczny. X ma około **1,39 h** czasu półtrwania, a Y około **2,77 h**. Przy równym stężeniu Y zaczyna z 24 żetonami, a X z 12. W modelu Y takie samo początkowe tempo usuwania stanowi mniejszą część początkowego zapasu.

Źródło pojęcia: [IUPAC Gold Book, clearance](https://goldbook.iupac.org/terms/view/CT06860). Równanie dotyczy opisanego fikcyjnego modelu. Nie służy do szacowania wartości dla konkretnego hormonu ani do dawkowania.
