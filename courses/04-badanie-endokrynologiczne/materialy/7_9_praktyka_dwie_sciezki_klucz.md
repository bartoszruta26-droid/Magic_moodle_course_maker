# 7.9. Klucz ćwiczeń formujących — dwie ścieżki pracy

🔑 Porównaj własne rozwiązanie z poniższymi odpowiedziami po wykonaniu [warsztatu](7_9_praktyka_dwie_sciezki.md). Nie przyznajemy punktów zaliczeniowych. Wszystkie czasy to abstrakcyjne jednostki gry redakcyjnej, nie minuty, nie zalecane terminy postępowania medycznego. Nie używamy przykładów realnych pacjentów, nie oceniamy decyzji klinicznych. Model pozwala jedynie porządkować logiczne zależności między wynikami pracy i odróżniać jednostki wysiłku od czasu wspólnego projektu.

## A. Najwcześniejszy koniec

| Zadanie | Początek | Koniec | Powód |
|---|---:|---:|---|
| A | 0 | 3 | brak poprzednika |
| B | 3 | 8 | po A |
| C | 3 | 11 | po A |
| D | 8 | 12 | po B |
| E | 11 | 13 | po C |
| F | 13 | 16 | po D i E |

Łączna liczba jednostek pracy wynosi 3+5+8+4+2+3=25. Czas od chwili 0 do wspólnego ukończenia wynosi 16. Dwie ścieżki to A–B–D–F o długości 15 oraz A–C–E–F o długości 16. Rezerwa całej pierwszej ścieżki wobec drugiej wynosi w uproszczonym modelu 1. Nie każda czynność ma rezerwę 1: A i F należą do obu ścieżek, więc ich wydłużenie zmienia czas projektu. Dłuższy czas C niż B sam w sobie nie jest wystarczającym obliczeniem; trzeba uwzględnić następną pracę, E lub D. 

Warto samodzielnie sprawdzić, dlaczego F nie może rozpocząć się w chwili 12. Po zakończeniu D istnieje gotowy opis O, lecz E nadal trwa do chwili 13. Brama F wymaga obu poprzedników. Jeżeli ktoś twierdzi, że wystarczy dodać łączny wysiłek 25, myli sumę czasów indywidualnych z upływem wspólnego zegara. Jeżeli ktoś podaje 13, pomija trzy jednostki integracji F. Odpowiedź 16 ma sens tylko pod założeniem niezależnych zasobów opisanych w zadaniu. 

Graf A prowadzi do B i C; B do D, C do E; D i E do F. Wyniki nie opisują znaczenia medycznego informacji, ponieważ wszystkie czynności mają treść redakcyjną. Matematyczna dłuższa ścieżka nie jest wskazówką priorytetu klinicznego i nie może go zastąpić.

## B. Dostępność wspólnego redaktora

Bez ograniczenia osoby T czas wyniósłby maksimum z 5 i 6, czyli 6, plus 2 jednostki I, razem 8. Ponieważ polecenie jawnie przydziela oba zadania jednemu redaktorowi, ten wynik nie jest wykonalny. W modelu G–H: G zajmuje przedział 0–5, H 5–11, I 11–13. W modelu H–G: H 0–6, G 6–11, I 11–13. W obu przypadkach koniec wynosi 13. Różnica względem nierealizowalnego planu to 5 jednostek.

Istnieją warunki, które mogą zmienić odpowiedź. Przykładowo gdy G jest dostępne od chwili 0, ale H dopiero od 9, kolejność G–H pozwala rozpocząć H w 9, skończyć w 15 i wykonać I do 17. Jeśli błędnie czekać na H, wykonać je 9–15, następnie G 15–20 i I 20–22, koniec jest późniejszy. To celowo nowa, jawnie oznaczona reguła gry, a nie poprawka danych wyjściowych. W bazowym zadaniu obie karty są dostępne od początku i kolejność nie zmienia końca.

Graf zależności logicznych nie jest tym samym co harmonogram dostępności zasobów. Dwie czynności bez strzałki między sobą mogą zostać wykonane jednocześnie tylko wtedy, gdy rzeczywiście można użyć wymaganych narzędzi i osób. W zadaniu nie analizujemy rzeczywistej obsady ani nie wyliczamy potrzeb kadrowych. W modelu słowo „można” odnosi się do dostępności papierowych kart i fikcyjnego redaktora, nie do uprawnień medycznych. 

## C. Dwie reguły korekty

W C1 korekta zaczyna się po przygotowaniu obu materiałów, czyli w chwili 7, kończy w 10. C2: K1 od 4 do 6, K2 od 7 do 8. Zatwierdzony komplet można zapisać po zakończeniu obu, w chwili 8, przy jawnym założeniu zerowego czasu zapisania. W C2 z dodatkowym czasem zapisu 2 koniec to 10. Nie wynika z tego, że C1 i C2 są równoważne w każdym przypadku. W innym układzie czasów lub przy dodatkowych zasobach wynik może być inny.

W poprawnym języku: „Jeżeli obowiązuje warunek kompletności na początku korekty, koniec w modelu przypada na 10. Jeżeli korekta jest rzeczywiście podzielona na niezależne części zgodnie z regułą C2 i końcowy zapis ma czas zerowy, koniec wynosi 8”. Oryginalny zapis nie pozwala wybrać jednej reguły. Nie podano faktycznego stanu ukończenia w chwili 8 lub 10, mamy tylko umowne czasy i warunkowy rachunek.

Najczęstszy błąd polega na potraktowaniu sumy 2+1 jako dowodu tożsamości C1 i C2. Łączny wysiłek korekty jest taki sam, ale w C2 pierwsza część może zostać ukończona przed pojawieniem się planszy. Różny czas wspólnego końca wynika z relacji poprzedników, a nie ze zmiany liczby jednostek pracy. Drugim błędem jest wybranie szybszej reguły z założenia, że „tak powinno działać”. W zadaniu brakuje dowodu, że korektę wolno podzielić. Nie należy przedstawiać hipotezy o organizacji jako faktu. 

## D. Czas ścieżki i obowiązkowe karty

Pierwotnie maksimum z 12 i 17 to 17, po scaleniu 2 daje 19. Krótsza ścieżka ma teoretyczną rezerwę 5. Informacja o możliwości przesunięcia Q o 3 dotyczy konkretnego zadania, nie całej rezerwy sieci. Po wydłużeniu pierwszej ścieżki o 4 jej długość wynosi 16, druga nadal 17, wynik całego projektu pozostaje 19. Po wydłużeniu pierwszej o 7 długość wynosi 19, druga 17; koniec po scaleniu w chwili 21. Przedział rezerwy został przekroczony o 2, dlatego ogólny koniec przesuwa się o 2.

Przy wydłużeniu obu ścieżek o 2 otrzymujemy 14 i 19, po dodaniu scalenia 21. Opóźnienie wynosi 2, nie 4. Powodem jest to, że ścieżki biegną równolegle. Łączny wysiłek mógł wzrosnąć o cztery jednostki, ale nie jest tym samym co długość wspólnego zegara. Wyjaśnienie dla osoby proponującej pominięcie Q: „Q jest obowiązkową kartą z pierwszej ścieżki. Rezerwa oznacza, że w konkretnym planie pewne wydłużenie jest możliwe bez zmiany końcowego terminu, nie że karta jest zbędna. Produkt wymaga Q i W”.

Warto jeszcze rozważyć, dlaczego nie wyliczamy odsetka kompletności poprzez porównanie czasów 12/17. To długości ścieżek, a nie liczby obowiązkowych dokumentów. Możemy mieć różne czasy wykonania przy dokładnie tej samej liczbie ukończonych kart. W modelu, aby mówić o komplecie, trzeba sprawdzić zakres wymaganych wyników. Nie wolno używać pojęcia ścieżki krytycznej w odniesieniu do ważności lub pilności informacji klinicznej w tym kursie.

## E. Macierz zgodności

| Para | Wersja wspólna? | Korekta obu potwierdzona? | Wniosek modelowy |
|---|---|---|---|
| O1/E1 | nie (v1/v2) | nie podano wprost | warunek wspólnej wersji nie jest spełniony |
| O2/E1 | tak (v2) | nie, status O2 nieustalony; o E1 brak potwierdzenia | brak podstaw do ogłoszenia gotowości |

W danych wszystkie pliki dostarczono, ale nie wszystkie warunki scalenia są udokumentowane. Właściwe pytanie do fikcyjnej redakcji: „Czy karta O2 przeszła wymaganą korektę w wersji v2 i czy analogicznie potwierdzono korektę E1?”. Nie należy uzupełniać stanu „potwierdzono” na podstawie daty pliku, jego dostarczenia albo zapewnienia, że praca trwała dostatecznie długo. 

W zadaniu celowo nie oznaczono korekty E1. Niektóre osoby dostrzegają brak O2, ale zakładają, że E1 jest poprawna, ponieważ w jej opisie nie występuje ostrzeżenie. To odrębna wartość nieznana. Jeśli obie korekty zostałyby w modelu jawnie potwierdzone dla v2, warunki fikcyjnej redakcji byłyby spełnione, choć samo scalenie wciąż należałoby odróżnić od gotowości wejść. Nie rozstrzygamy gotowości na podstawie klinicznych reguł dokumentacji.

## F. Przykład komunikatu

„Oba zespoły ukończyły zadeklarowane części: O trzy karty, E dwie. Wspólna karta X jest liczona przez oba zespoły. W sumie mamy cztery unikatowe karty: X, O-A, O-B oraz E-A. Nie rozpoczęto połączenia i korekty wspólnej planszy. Możemy potwierdzić gotowość opisanych wejść, nie ukończenie całego produktu”.

Liczba 5 odpowiada liczbie deklaracji o wykonanych kartach, lecz nie liczbie odrębnych obiektów. Proste dodawanie prowadzi do podwójnego zliczenia X. W modelu nie ma podstawy do przypisywania jednemu zespołowi cudzej pracy; obie redakcje wniosły określony wkład. Wspólny dokument wymaga dalszej, jawnie określonej czynności. To właśnie różnica między raportem aktywności, raportem dostarczenia kart a raportem rezultatu. 

Dodatkowe pytanie do autorefleksji: gdyby każda grupa zrobiła jeszcze po jednej kopii własnej listy dokumentów, czy mielibyśmy sześć nowych kart? Nie, kopia listy nie zmienia liczby źródłowych obiektów, o ile zachowano wspólne identyfikatory. Można natomiast odnotować dodatkowe prezentacje informacji. Ważne, aby nazwa licznika odpowiadała temu, co naprawdę zliczamy.

## 📋 Rubryka samodoskonalenia, bez punktów zaliczeniowych

| Obszar | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| A | sumuję czasy wszystkich czynności | buduję sieć i wyznaczam maksimum poprzedników |
| B | pomijam zasób | wyjaśniam ograniczenie jednej osoby |
| C | zakładam brakującą regułę | podaję oba warunkowe rozwiązania |
| D | mylę rezerwę ze zbędnością | zachowuję wszystkie obowiązkowe wyniki |
| E | utożsamiam dostarczenie z gotowością | sprawdzam zakres i status obu wejść |
| F | liczę deklaracje jako unikatowe karty | podaję kompletność wejść i osobno wynik |

Zaznacz po jednym polu w każdym wierszu, bez przeliczania na ocenę szkolną. Wróć do stacji, dla której nie potrafisz jeszcze uzasadnić odpowiedzi własnymi słowami. Prowadzący może poprosić o narysowanie grafu, lecz tekstowa lista poprzedników jest równoważna. Uczestnik nie musi ujawniać swoich doświadczeń zdrowotnych. Źródła: [AHRQ TeamSTEPPS](https://www.ahrq.gov/teamstepps-program/curriculum/team/overview/index.html) dla ogólnej współpracy i [MIT OCW](https://ocw.mit.edu/courses/esd-36-system-project-management-fall-2012/pages/lecture-notes/) dla logicznych sieci projektów. Trzy filmy edukacyjne z Indii, Hiszpanii i kanału o niepotwierdzonym regionie opisano w instrukcji wraz z datami i ograniczeniami licencji. Nie wywodzimy z nich zaleceń klinicznych.