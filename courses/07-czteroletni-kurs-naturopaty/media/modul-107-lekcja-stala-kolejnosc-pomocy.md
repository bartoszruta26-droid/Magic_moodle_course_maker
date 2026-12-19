# Moduł 107. Gdzie szukać pomocy na kolejnej stronie?

**Cel:** sprawdzisz, czy powtarzający się kanał pomocy w kilku stronach kursu pozostaje w przewidywalnej kolejności względem wspólnych elementów.

## Teoria

Osoba, która znalazła kontakt do pomocy na pierwszej stronie kursu, nie powinna szukać go od nowa na każdej następnej. Kryterium WCAG 2.2 **3.2.6 Spójna pomoc** dotyczy powtarzanych kanałów pomocy w zestawie stron, np. kontaktu z człowiekiem przez formularz lub linku do samodzielnej pomocy. Wymaga tej samej kolejności względem innych powtarzanych treści przy porównaniu tej samej wersji widoku, z wyjątkiem zmian zainicjowanych przez użytkownika. Nie wymaga identycznych współrzędnych na ekranie, pomocy na każdej stronie ani przenoszenia każdej podpowiedzi przy polu formularza.

## Rozwiązany przykład

W szerokim widoku strona „Plan” ma kolejność odczytu: **Nawigacja → Treść → Kontakt z pomocą → Stopka**. Na stronie „Zadanie” treść jest dłuższa, więc kontakt widać niżej, ale kolejność pozostaje taka sama. Sama większa odległość od nagłówka nie jest problemem w tym kryterium. Gdyby na stronie „Zadanie” ten sam kontakt pojawiał się przed nawigacją, jego kolejność względem nawigacji zmieniłaby się. Porównujemy kolejność odczytu, nie liczbę ekranów do przewinięcia.

## Ćwiczenie samodzielne

Przygotuj karty bloków: Nawigacja, Treść, Pomoc i Stopka. Na bazowej stronie A w szerokim widoku kolejność jest taka, jak w przykładzie. Ułóż pozostałe strony:

1. B, ten sam widok: Nawigacja → Treść → Stopka → Pomoc.
2. C, ten sam widok: Nawigacja → Treść → Pomoc → Stopka, ale pomoc widoczna niżej z powodu dłuższego tekstu.
3. D w tym samym zestawie, bez powtarzanego kanału pomocy.
4. A i B po wybraniu przez użytkownika wąskiego widoku: na obu Nawigacja → Pomoc → Treść → Stopka.

Dla każdego przypadku zapisz, czy pokazuje problem z kolejnością omawianego kanału. Zaproponuj jedną naprawę dla B w szerokim widoku.

## Odpowiedź i uzasadnienie

1. **Problem.** Powtarzany kanał na B znalazł się po wspólnej stopce, choć na A jest przed nią. Przenieś go przed stopkę także w kolejności odczytu.
2. **Nie wykazano problemu tym kryterium.** Kolejność pozostała taka sama, mimo innej wysokości treści.
3. **Sam brak kanału nie jest naruszeniem tego kryterium.** Można go dodać dla użyteczności, ale to odrębna decyzja.
4. **Nie wykazano problemu w porównaniu wąskiego widoku A i B.** Obie strony mają spójną kolejność w tej samej wersji prezentacji; nie porównujemy ich z szeroką wersją A w celu oceny tego przypadku.

To ćwiczenie z papierowych makiet, nie deklaracja zgodności żywego kursu Moodle. W gotowym kursie należy jeszcze sprawdzić rzeczywistą strukturę odczytu na porównywanych stronach.

**Źródło:** [W3C WAI, Understanding WCAG 2.2 SC 3.2.6: Consistent Help](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help.html).
