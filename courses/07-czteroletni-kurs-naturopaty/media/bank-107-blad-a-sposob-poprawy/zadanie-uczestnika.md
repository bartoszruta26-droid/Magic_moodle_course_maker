# Bank 107. Wskazać błąd to nie to samo co pomóc go poprawić

**Cel:** Rozpoznasz automatycznie wykryty błąd wpisu, napiszesz zrozumiały komunikat i odróżnisz go od awarii niezależnej od wpisu. Maksymalnie 8 pkt.

## Pojęcie i rozwiązany przykład

W WCAG 2.2 kryterium 3.3.1 dotyczy wskazania i opisania wykrytego błędu tekstem. Kryterium 3.3.3 dotyczy wskazania znanego sposobu poprawy, o ile nie podważa to bezpieczeństwa lub celu treści. Nie trzeba zgadywać, jaką wartość uczestnik miał na myśli; można pokazać dopuszczalny format lub zakres.

Na stronie ćwiczeń pole „Liczba kart” przyjmuje liczby całkowite od 1 do 8. Uczestnik wpisuje „9”. Tekst „Wystąpił błąd” nie wskazuje pola ani następnego kroku. Przykład użytecznego komunikatu: „Liczba kart: 9 przekracza dopuszczalny zakres. Wpisz liczbę całkowitą od 1 do 8”. Nie zastępujemy automatycznie 9 liczbą 8, bo nie wiemy, jaki zamiar miał uczestnik.

## Zadanie

W fikcyjnym formularzu kursu:

- Pole **Data próby** przyjmuje zapis RRRR-MM-DD. System odrzucił zapis „03/04/2030”. Nie wie, czy autor miał na myśli marzec, czy kwiecień.
- Pole **Wariant ćwiczenia** akceptuje tylko A1 albo B2. System odrzucił wpis B3.
- W osobnej próbie wszystkie pola przeszły walidację, lecz usługa zapisu jest chwilowo niedostępna. Nie dostaliśmy potwierdzenia zapisu.

1. Dla daty oraz wariantu napisz po jednym komunikacie, który wskazuje problem w konkretnym polu i podaje możliwy sposób poprawy. Nie wpisuj za uczestnika jego zamierzonej wartości. (4 pkt)
2. Który fragment każdego komunikatu identyfikuje błąd, a który jest sugestią jego poprawy? (2 pkt)
3. Czy awaria zapisu jest tym samym co wykryty błąd wpisu? Napisz komunikat, który nie obarcza uczestnika winą ani nie oznajmia niepotwierdzonego zapisu. (2 pkt)

[Program kursu: moduł 107](../../course.md).
