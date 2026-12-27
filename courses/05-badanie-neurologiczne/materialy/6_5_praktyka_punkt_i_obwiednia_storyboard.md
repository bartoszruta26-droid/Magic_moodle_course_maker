# 6.5 Punkt i obwiednia — storyboard interaktywny

**NIEOPERACYJNA SPECYFIKACJA H5P**, nie plik H5P. Nie znaleziono lokalnego zgodnego wzorca bogatej interakcji. Nie instalujemy bibliotek, nie tworzymy fałszywego manifestu. Dostarczono rzeczywisty [SVG](6_5_praktyka_punkt_i_obwiednia.svg) i własny [GIF](6_5_praktyka_punkt_i_obwiednia.gif) z czterema fazami, 300×160, każda faza 1,8 sekundy, bez pętli. Projekt zakłada ręczne odsłanianie faz z możliwością powrotu i alternatywą statyczną; animacja jest uzupełnieniem, nie warunkiem wykonania ćwiczenia. Przed implementacją wymagana jest weryfikacja odpowiednich bibliotek i dostępności. Wszystkie przykłady to geometria fikcyjnych kart, żadnych ludzi, pomiarów, instrukcji lub rozpoznania.

## Ekran 1. Dwie warstwy
Widok wysokiego kontrastu, cztery panele z literami A–D oraz podpisami tekstowymi. Przyciski „Dalej”, „Wstecz” i „Czytaj opis” powinny mieć widoczne etykiety, nie tylko ikony. Użytkownik wybiera kartę miejsc i kartę odniesienia osobno. Pokaż cztery punkty kwadratowej mapy oraz pojedynczy reprezentant. Pytanie: „Czy P i R są tą samą informacją?”. Poprawne: „Nie, pierwsza jest punktem, druga obszarem”. Błędne: „Tak” — feedback przypomina niezależne warstwy. Alternatywa: lista współrzędnych i definicje w tekście.

## Ekran 2. Zmiana wag
Odsłoń fazę z kwadratem i symbolami wag (kwadraty przy wierzchołkach). Użytkownik wybiera między A1/A2/A3; faza A1 pokazuje P=(3,3), A2 P=(3;1,5), A3 identyczny punkt z większą sumą wag. Pytanie: „Która informacja zmienia się między A2 i A3?”. Poprawne: suma i wartości wag, nie P ani obwiednia. Błędne: „P przesuwa się dwukrotnie” — feedback omawia podwojenie licznika i mianownika. Wersja tekstowa: tabela z materiału A. Nie używać suwaka sugerującego pomiar rzeczywistej osoby.

## Ekran 3. Różne obszary
Odsłoń prostokąty B1 i B2 o równym polu. Zaznacz P znakami i etykietą, nie wyłącznie kolorem. Użytkownik przełącza między Q1 i Q2; sam wybiera „wnętrze”, „brzeg”, „poza” dla każdej mapy. Feedback: Q1 we wnętrzu B1, poza B2; Q2 odwrotnie. Gdy pada odpowiedź oparta tylko na polu, wyświetl warunki współrzędnych. Podpis tekstowy pod każdą kartą zawiera pełne wierzchołki. Użytkownik potwierdza, że pole nie określa geometrii.

## Ekran 4. Brakujący wierzchołek
Wyświetl potwierdzony trójkąt D oraz dwa warianty czwartego punktu. Użytkownik wybiera D1 albo D2, po czym oba warianty pozostają widoczne obok siebie. Nie przedstawiamy wariantu jako uzupełnienia danych. Pytanie: „Czy P=(3,2) na pewno należy do pełnej mapy?”. Poprawne: nie rozstrzygnięto na podstawie tych danych. Feedback dla wariantu „tak”: w D2 P jest poza. Dla „nie”: w D1 jest we wnętrzu. Tekstowa alternatywa zawiera pola 16 i 8 oraz warunek x+y≤4 w D2.

## Ekran 5. Synteza
Pokaż cztery karty do uporządkowania: (1) miejsca i wagi; (2) reprezentant; (3) niezależny opis obwiedni; (4) relacja w jednym układzie współrzędnych. Warianty 1–2–3–4 i 3–1–2–4 prowadzą do kompletnego opisu; nie zakładaj wyłącznie jednej sztywnej kolejności, gdy warunki są spełnione. Użytkownik wybiera brakujące pole w trzecim przykładzie: „legenda osi i skali”. Feedback rozróżnia geometrię, zakres i reprezentanta. Ostatni krok odsyła do samosprawdzenia bez naliczania ocen.

## Dostępność i walidacja przyszła
Każdy ekran ma alternatywę tekstową, tabele dostępne z klawiatury, zrozumiałe przyciski i możliwość czytania bez animacji. Nie stosować migotania ani wymuszonego czasu odpowiedzi. Przed importem wymagana recenzja treści, statyczna i rzeczywista walidacja H5P w zgodnym środowisku testowym; nie wykonano importu, nie potwierdzono renderu, format interaktywny pozostaje specyfikacją. GIF jest osobnym prawdziwym zasobem wizualnym, nie interakcją H5P.
