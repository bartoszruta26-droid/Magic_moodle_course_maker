# Moduł 107. Czytelny tekst a widoczna kontrolka

**Cel:** sprawdzić, czy widoczny znak potrzebny do rozpoznania kontrolki lub jej stanu odróżnia się od sąsiedniego koloru, niezależnie od czytelności tekstu.

## Teoria

WCAG 2.2, kryterium 1.4.11, wymaga co najmniej **3:1** dla informacji wizualnej potrzebnej do rozpoznania kontrolki lub jej stanu oraz dla istotnych elementów grafiki. Porównujemy znak z kolorem, z którym bezpośrednio sąsiaduje. Dotyczy to potrzebnej informacji, nie każdej obwódki dekoracyjnej. Kryterium ma wyjątki, m.in. dla nieaktywnych kontrolek i dla wyglądu ustalonego przez przeglądarkę, jeśli autor go nie zmienił. Kontrast napisu ocenia się osobno; dobry napis nie naprawia niewidocznego znacznika.

## Rozwiązany przykład

Na fikcyjnej stronie aktywne puste pole wyboru można odróżnić od tła tylko po obrysie ustawionym przez autora. Napis obok ma kontrast 7:1, ale obrys z sąsiednim tłem tylko 2,7:1. Obrys nie spełnia 1.4.11 pomimo czytelnego napisu. Zmiana koloru obrysu tak, by na tym tle osiągał 3,2:1, rozwiązuje tę konkretną niezgodność, nie potwierdza dostępności całej strony.

## Zadanie samodzielne

Na schemacie dwie aktywne kontrolki wykorzystują tę samą ikonę jako jedyny wizualny znak zaznaczenia. Podano dokładne, niezaokrąglone kontrasty z ich sąsiednimi tłami:

| Miejsce ikony | Kontrast z sąsiednim tłem |
|---|---:|
| A, jasna karta | 3,00:1 |
| B, szara karta | 2,99:1 |

1. Która kontrolka spełnia próg dla tej ikony?
2. Obok B znajduje się też cienka kreska służąca wyłącznie ozdobie. Czy jej niski kontrast rozstrzyga wynik tego kryterium?
3. Co należy sprawdzić po zmianie ikony B, zanim uznamy poprawkę za skuteczną?

## Odpowiedź i uzasadnienie

A spełnia granicę dokładnie 3:1, B jej nie spełnia. Nie zaokrąglamy 2,99 do 3. Ozdobna kreska nie przekazuje informacji potrzebnej do obsługi ani zrozumienia treści, więc nie przesądza o wyniku. Po poprawce sprawdzamy kontrast znaku z rzeczywistym sąsiadującym tłem B oraz z pozostałymi tłami, na których ten znak będzie używany.

**Źródło:** [W3C WAI, Understanding WCAG 2.2 SC 1.4.11: Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast).
