# 4.1. Wykryć sygnał to nie zawsze podać jego ilość

**Cel:** rozpoznasz w fikcyjnej karcie metody różnicę między wykryciem sygnału a możliwością podania wartości ilościowej z wymaganą jakością.

## Teoria

Granica wykrywalności (LoD) dotyczy rozróżnienia sygnału od tła z określonym prawdopodobieństwem, według reguły danej metody. Granica oznaczalności ilościowej (LoQ) dotyczy tego, od jakiego poziomu liczba spełnia określone wymagania jakości pomiaru. Można więc wykryć sygnał, a zarazem nie móc podać wiarygodnej wartości liczbowej. Te granice opisują metodę, nie stanowią progów choroby.

## Rozwiązany przykład

W papierowym modelu laboratorium przypisuje jednej próbce etykietę „wykryto, poniżej granicy ilościowej”. Do tabeli wpisujemy dokładnie tę informację. Nie zamieniamy jej ani na „nie wykryto”, ani na odczyt liczbowy, nawet jeśli symulator wyświetlił roboczą cyfrę przed kontrolą jakości.

## Ćwiczenie samodzielne

Trzy fikcyjne karty pochodzą z tej samej metody. Zakładamy, że podane etykiety są zatwierdzonymi wynikami tej metody.

| Karta | Zatwierdzony zapis |
| --- | --- |
| A | Nie wykryto w warunkach metody |
| B | Wykryto; poniżej granicy ilościowej |
| C | Oznaczono ilościowo; w modelu 9 jednostek |

1. Na której karcie można podać konkretną liczbę? Co odróżnia A od B?
2. Ktoś chce policzyć średnią z A, B i C, wpisując dla A i B zero. Wyjaśnij błąd.
3. Czy etykieta „wykryto” sama mówi o rozpoznaniu choroby?

## Odpowiedź i uzasadnienie

1. **Tylko C** zawiera zatwierdzoną wartość ilościową. W A metoda w danych warunkach nie wykryła sygnału; w B go wykryła, ale liczba nie jest raportowana ilościowo.
2. Dwie wartości nie są ilościowe. Zastąpienie ich zerami tworzy średnią z liczb, których nie zmierzono. Zachowaj osobne etykiety i nie podawaj takiej średniej jako wyniku tych trzech kart.
3. **Nie.** To etykieta analityczna. Znaczenie wyniku zależy od badanego związku, metody i kontekstu, które ocenia osoba uprawniona.

Ćwiczenie nie podaje progów dla żadnego oznaczenia, nie określa sposobu pobrania próbki i nie służy do interpretacji wyniku pacjenta.

[Wróć do modułu 4.1 w programie kursu](../course.md#41-wprowadzenie-do-diagnostyki-laboratoryjnej)

**Źródło pojęć:** [CLSI EP17: Evaluation of Detection Capability for Clinical Laboratory Measurement Procedures](https://clsi.org/shop/standards/ep17/).
