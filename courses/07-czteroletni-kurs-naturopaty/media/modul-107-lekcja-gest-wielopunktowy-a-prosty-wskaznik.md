# Moduł 107. Gest wielopunktowy a obsługa jednym wskaźnikiem

**Cel:** Na przykładzie panelu projektu końcowego odróżnisz gest wielopunktowy, gest zależny od toru i zwykłe przeciąganie. Dobierzesz prostą obsługę dającą ten sam wynik.

Uzupełnienie [modułu 107](../course.md) i [lekcji o zmianie kolejności bez przeciągania](modul-107-lekcja-kolejnosc-bez-przeciagania.md).

## Teoria

Uszczypnięcie dwoma palcami angażuje więcej niż jeden punkt. Szybkie przesunięcie palcem w określonym kierunku jest zależne od toru, choć używa jednego punktu. W zwykłym przenoszeniu karty między kolumnami znaczenie mają miejsce rozpoczęcia i docelowa kolumna, a nie przebieg ruchu.

W WCAG 2.2 kryterium **2.5.1** dotyczy gestów wielopunktowych i zależnych od toru. Jeśli gest nie jest istotą czynności, treść powinna pozwolić uzyskać ten sam wynik jednym wskaźnikiem, bez odtwarzania toru. Kryterium **2.5.7** rozpatruje osobno wymaganie przeciągania. Sama obsługa klawiaturą jest ważna, ale nie zastępuje prostego działania palcem lub myszą w tych kryteriach.

## Przykład rozwiązany

Przegląd materiałów projektu przechodzi do następnej karty tylko po szybkim przesunięciu w lewo. Dodajemy przycisk **Następna karta**. Jedno stuknięcie wyświetla dokładnie kolejną kartę, jak pierwotny gest. Przycisk otwierający tylko spis kart nie wystarczyłby, gdyby nie dało się wybrać z niego konkretnej karty.

## Zrób samodzielnie

W projekcie występują trzy czynności:

1. Powiększenie schematu edukacyjnego zmienia się tylko po rozsunięciu dwóch palców.
2. Przeniesienie karty między kolumnami akceptuje dowolny tor, o ile puścisz kartę nad właściwą kolumną.
3. Wybranie kafelka wymaga narysowania nad nim litery L. Wersja poprawiona pozwala uruchomić identyczną akcję dotknięciem kafelka.

Dla każdego przypadku nazwij rodzaj ruchu i wskaż, jak uzyskać ten sam wynik jednym wskaźnikiem bez złożonego gestu. W przypadku 3 powiedz, czy alternatywę trzeba dopiero dodać.

## Odpowiedź i uzasadnienie

1. **Gest wielopunktowy.** Przyciski **Powiększ** i **Pomniejsz** lub wybór skali po stuknięciu powinny udostępniać ten sam zakres i dokładność, które są potrzebne do wykonania zadania. To sprawdzenie 2.5.1.
2. **Przeciąganie, bez wymogu konkretnego toru.** Wybór karty, a potem stuknięcie kolumny docelowej pozwalają przenieść kartę bez przytrzymywania. To sprawdzenie 2.5.7, a nie automatycznie 2.5.1.
3. **Gest zależny od toru.** Jedno dotknięcie już zastępuje gest w poprawionej wersji, o ile uruchamia tę samą akcję. Nie trzeba usuwać gestu dla osób, które chcą go używać.

**Źródła:** W3C WAI, [2.5.1 Gesty wskaźnika](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures) i [2.5.7 Przeciąganie](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements).
