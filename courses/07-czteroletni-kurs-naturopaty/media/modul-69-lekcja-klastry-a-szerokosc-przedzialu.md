# Moduł 69. Losowanie grup a szerokość przedziału

**Cel:** Rozpoznasz, jak pominięcie podobieństwa w obrębie grup może dać zbyt wąski przedział, i skorygujesz błąd standardowy w modelu ćwiczeniowym.

Uzupełnienie [modułu 69](../course.md). To fikcyjne porównanie dwóch formatów zajęć, bez oceny skuteczności zdrowotnej.

## Teoria

Załóżmy, że losujemy całe grupy warsztatowe. Osoby z jednej grupy mają tego samego prowadzącego i podobne warunki, więc ich wyniki nie muszą dostarczać tyle niezależnych informacji, co wyniki takiej samej liczby pojedynczo losowanych osób. Błąd standardowy opisuje niepewność oszacowania różnicy, a nie rozrzut ocen uczestników.

Dla uproszczonego układu z równą wielkością grup i wspólną korelacją wewnątrz grup (ICC) współczynnik efektu planu to **D = 1 + (m − 1) × ICC**, gdzie m oznacza liczbę osób w grupie. Gdy raport podaje błąd standardowy z analizy pomijającej grupy, przybliżona korekta mnoży go przez **√D**, a nie D. W tej korekcie nie mnożymy samej różnicy średnich. Jeśli autorzy już prawidłowo uwzględnili grupy, nie korygujemy wyniku ponownie.

## Przykład rozwiązany

Różnica w fikcyjnym teście to +4 punkty, a błąd standardowy bez uwzględnienia grup wynosi 1 punkt. Dla grup po 9 osób i ICC = 0,10 mamy D = 1,8. Błąd rośnie do około **1,34**. Przy ćwiczeniowym przedziale różnica ± 1,96 × błąd standardowy otrzymujemy około **[1,37; 6,63]** zamiast **[2,04; 5,96]**. Środek nadal wynosi +4.

## Zrób samodzielnie

W drugim fikcyjnym badaniu różnica wynosi +3 punkty, błąd bez korekty 1 punkt, a grupy liczą po 16 osób. Przyjmij ICC = 0,20 i ten sam mnożnik 1,96.

1. Oblicz D i skorygowany błąd standardowy.
2. Zapisz oba przedziały: bez korekty i po korekcie. Czy w obu zero jest poza przedziałem?
3. Co zrobisz, jeśli raport podaje już przedział z poprawnego modelu uwzględniającego grupy?

## Odpowiedź i uzasadnienie

1. D = 1 + 15 × 0,20 = **4**. Błąd standardowy po korekcie to **2**, bo mnożymy go przez √4.
2. Bez korekty: **[1,04; 4,96]**. Po korekcie: **[−0,92; 6,92]**. Tylko pierwszy przedział wyklucza zero. To różnica w opisie niepewności, nie dowód, że oszacowane +3 punkty zmieniły się.
3. Użyj wyniku z modelu uwzględniającego grupy. Ponowna korekta sztucznie poszerzyłaby przedział. W rzeczywistym badaniu preferuj właściwą analizę autorów; zwłaszcza przy małej liczbie grup ćwiczeniowy mnożnik 1,96 nie zastępuje odpowiedniej metody.

**Źródło:** [Cochrane Handbook, rozdział 23, analiza badań z losowaniem klastrowym](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23).
