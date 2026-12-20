# Moduł 107. Wielkość wskaźnika fokusu a kontrast zmiany

**Cel:** W makiecie projektu końcowego sprawdzisz dwie niezależne właściwości autorskiego wskaźnika fokusu: obszar i kontrast pomiędzy stanami.

Uzupełnienie [modułu 107](../course.md) i [lekcji o zasłoniętym fokusie](modul-107-lekcja-pasek-a-zasloniety-fokus.md). To statyczna makieta, nie test rzeczywistej strony.

## Teoria

Fokus wskazuje, dokąd trafi działanie klawiaturą. Bardziej wymagające kryterium WCAG 2.2 **2.4.13 (AAA)** ocenia, czy widoczny wskaźnik ma dostatecznie duży obszar o kontraście co najmniej **3:1**. Porównujemy **te same piksele** przed uzyskaniem fokusu i po nim, a nie kolor paska z kolorem napisu. Rozpatrujemy autorski wskaźnik bez wyjątków dotyczących niezmienionego wyglądu kontrolowanego przez przeglądarkę.

Minimalny obszar odniesienia odpowiada obwodowi grubości 2 pikseli CSS. Dla prostokątnego przycisku o szerokości w i wysokości h w ćwiczeniu używamy wyliczenia W3C: **4 × (w + h)** pikseli CSS kwadratowych. Liczymy tylko obszar wskaźnika spełniający próg kontrastu.

## Przykład rozwiązany

Przycisk ma 40 × 20 pikseli CSS, czyli obszar odniesienia **240 pikseli CSS²**. Pasek o polu 80 i kontraście zmiany 5:1 spełnia warunek kontrastu, lecz nie wielkości. Sam mocniejszy kolor nie zastąpi brakującej powierzchni.

## Zrób samodzielnie

W każdej makiecie użyto tego samego przycisku 40 × 20. Nie ma zasłoniętych części.

1. Wskaźnik A: wszystkie 250 pikseli CSS² zmieniają się z kontrastem 2,8:1. Oceń.
2. Wskaźnik B: tylko 210 ze wszystkich 300 pikseli CSS² osiąga 3,2:1, reszta osiąga 2:1. Oceń.
3. Wskaźnik C: 240 pikseli CSS² osiąga dokładnie 3:1. Czy spełnia te dwa warunki? Czy wystarcza to do uznania całej strony za zgodną z WCAG?

## Odpowiedź i uzasadnienie

1. **Nie.** Pole geometryczne wystarcza, ale żaden z opisanych pikseli nie osiąga wymaganego kontrastu zmiany.
2. **Nie.** Kwalifikuje się tylko **210**, a potrzeba **240**.
3. **Tak dla tych dwóch warunków w uproszczonej makiecie:** obie granice są włączające. **Nie dla całej strony**: trzeba osobno sprawdzić inne kontrolki, widoczność fokusu, jego zasłonięcie i pozostałe kryteria.

**Źródło:** [W3C WAI, WCAG 2.2, kryterium 2.4.13: wygląd fokusu](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance).
