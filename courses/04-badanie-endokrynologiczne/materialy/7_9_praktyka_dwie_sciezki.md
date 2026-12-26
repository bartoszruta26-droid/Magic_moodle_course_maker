# 7.9. Praktyka formująca: dwie ścieżki pracy i wspólny dokument

📚 **Cel:** rozwinąć kompetencję współpracy między zespołami, wskazaną w programie tematu 7.9, poprzez odróżnienie zadań niezależnych, zależnych i współdzielonych, czasów pracy oraz czasu oczekiwania na gotowy dokument. Jest to samodzielny, nieoceniany materiał dodatkowy do nauki organizacji informacji. Nie odtwarza ani nie modyfikuje rozdziału dotyczącego ostrych powikłań w ciąży i połogu. Nie uczestniczą w nim prawdziwe osoby, nie używamy dokumentacji medycznej, nie uczymy decyzji w stanach nagłych, priorytetów klinicznych, procedur, badań ani leczenia. Wszystkie dane to fikcyjne papierowe zadania redakcyjno-edukacyjne, czasy są umownymi jednostkami gry, nie czasami świadczeń zdrowotnych.

## 🧭 Cztery kategorie organizacji pracy

Dwie specjalności mogą wnosić różne informacje do wspólnego materiału, a niektóre czynności mogą się odbywać równolegle. AHRQ w ramach TeamSTEPPS opisuje znaczenie wspólnego rozumienia celu, jawnych ról i koordynacji [1]. Aby poćwiczyć tę zasadę w całkowicie bezpiecznym środowisku, wykorzystamy przygotowanie plakatu szkoleniowego przez grupę O (redakcja opieki) i grupę E (redakcja edukacji endokrynologicznej). Żaden ich dokument nie zawiera porad medycznych. Przyjmujemy, że istnieją umowne zasady wydawania plakatu, a nie reguły postępowania z pacjentami.

Zadanie to czynność o zdefiniowanym wyniku, np. weryfikacja nazwy pliku. Zależność oznacza, że w modelu konkretna czynność wymaga wcześniejszego wyniku innej. Dostępność osoby jest odrębnym ograniczeniem: dwie czynności logicznie niezależne mogą wymagać tej samej osoby, a wówczas nie mogą być zrealizowane jednocześnie. Wspólny dokument wymaga czasem połączenia dwóch odrębnych wyników. Nie należy utożsamiać rozpoczęcia pracy dwóch grup z przygotowaniem wspólnego materiału.

| Pojęcie | Przykład w grze |
|---|---|
| Praca równoległa | O sprawdza tytuł, E sprawdza ilustrację; zadania nie zależą od siebie. |
| Praca szeregowa | Po ustaleniu tytułu można wstawić go do spisu. |
| Łączenie | Makieta wymaga gotowego tytułu i ilustracji. |
| Wspólny zasób | Oba zadania potrzebują jednego redaktora technicznego. |

Zależności można przedstawić jako węzły połączone strzałkami. Metoda ścieżki krytycznej opisuje czas zakończenia projektu w idealnym modelu o jawnych czasach i zależnościach [2]. „Krytyczna” oznacza tu matematyczną cechę sieci zadań redakcyjnych, nie stan chorego. W tabelach nie ma rzeczywistych czasów reakcji klinicznej ani wskazówek, kiedy oczekiwać lub działać medycznie. Nie przenosimy tego modelu do opieki nad osobami.

![Mapa dwóch ścieżek i wspólnego dokumentu](7_9_praktyka_dwie_sciezki.svg)

*Rycina 1. Autorski schemat umownych kart redakcyjnych; nie jest to schemat działania medycznego.*

```mermaid
flowchart LR
 A["Wspólny temat"] --> B["Grupa O: opis"]
 A --> C["Grupa E: ilustracja"]
 B --> D["Połączenie"]
 C --> D
 D --> E["Korekta plakatu"]
```

Alternatywa: grupa O i E mogą pracować niezależnie po otrzymaniu wspólnego tematu. Połączenie wymaga obu materiałów. Korekta wymaga wersji połączonej.

## 🔢 Rozwiązany przykład

W grze A ustalenie tytułu zajmuje 2 jednostki, B zapis plakatowego opisu zajmuje 4, C wykonanie symbolicznej ilustracji zajmuje 6, D połączenie kart zajmuje 3. B i C potrzebują A, ale są przydzielone dwóm różnym redaktorom. D wymaga zarówno B, jak i C. Start A następuje w umownej chwili 0; koniec w chwili 2. B trwa od 2 do 6, C od 2 do 8. D można rozpocząć po 8, więc kończy się w chwili 11. Łączna liczba jednostek pracy to 2+4+6+3=15, lecz czas realizacji równoległej to 11. Należy odróżnić czas indywidualnych czynności od długości całej gry.

Ścieżka A–C–D ma długość 11, A–B–D ma długość 9. B ma w granicach tych danych 2 jednostki rezerwy względem łącznego terminu. Jeśli B trwa dłużej dokładnie o 2, obie ścieżki stają się równie długie. Jeśli wydłuży się o 3, termin umownego dokumentu przesuwa się o 1. Wniosek nie mówi, że pracę B można pomijać, ponieważ oba materiały nadal są wymagane. W grach logicznych rezerwa czasu to nie zbędność zadania.

## ✍️ Stacja A. Sieć zadań dwóch redakcji

| Zadanie | Wynik | Warunek rozpoczęcia | Czas gry |
|---|---|---|---:|
| A | wspólny nagłówek | brak | 3 |
| B | wiersz opisu redakcji O | A | 5 |
| C | symboliczna plansza redakcji E | A | 8 |
| D | sprawdzenie opisu O | B | 4 |
| E | sprawdzenie planszy E | C | 2 |
| F | połączenie i numeracja | D i E | 3 |

Wyznacz najwcześniejsze umowne początki i końce wszystkich zadań, długość całego projektu i łączną liczbę jednostek pracy. Narysuj graf, nazwij krótszą i dłuższą ścieżkę. Następnie zapisz, czy z wyniku można odczytać znaczenie poszczególnych informacji w sensie medycznym. Uzasadnij odpowiedź na podstawie natury zadania. Przyjmij, że obie redakcje są stale dostępne, a każde zadanie ma własny zasób.

## ✍️ Stacja B. Zasób, którego nie widać w grafie

W nowym planie G i H są niezależnymi korektami, lecz muszą być wykonane przez jednego redaktora T. G potrzebuje 5 jednostek, H 6. Po zakończeniu obu I (skład końcowy przez drugą osobę) trwa 2 jednostki. W tabeli rozpisano jednoczesny początek G i H w chwili 0. 

Oblicz pozorny wynik modelu bez ograniczeń osoby T, a następnie rzeczywisty wynik modelu, w którym T może wykonać tylko jedną czynność naraz. Podaj dwa prawidłowe uporządkowania zadań i sprawdź, czy kolejność G–H zmienia koniec względem H–G. Wymień dodatkowy warunek, który mógłby zmienić odpowiedź (np. dostępność jednego z materiałów w późniejszym momencie). Nie projektuj obsady placówki ani nie rozstrzygaj klinicznej kolejności zadań.

## ✍️ Stacja C. Dwie zgodne interpretacje wspólnego zadania

Katalog zapisuje: „Kopia opisu O jest gotowa po 4 jednostkach; plansza E po 7 jednostkach. Następnie korekta trwa 3”. Brakuje informacji, czy korekta może rozpocząć się po opisie O i dalej być uzupełniana, czy musi czekać na obie karty. Prowadzący podaje dwie zupełnie abstrakcyjne reguły: C1 wymaga kompletnego zestawu na początku; C2 dzieli korektę na niezależne części K1 trwającą 2 po opisie O i K2 trwającą 1 po planszy E, po czym jedynie zapisuje zatwierdzony komplet (0 dodatkowego czasu).

Oblicz czas ukończenia w obu wariantach, wyjaśnij różnicę między założeniem reguły a zaobserwowanym wynikiem. Nie wolno dowolnie przyjąć bardziej korzystnego wariantu przy braku reguły. Zapisz dwa zdania oddzielające warunkowy rachunek od faktycznego stanu dokumentacji. Co się zmieni, jeżeli zapis zatwierdzonego kompletu potrwa jeszcze 2 jednostki?

## ✍️ Stacja D. Rezerwa a obowiązkowy zakres

W projekcie D są dwie ścieżki o długościach 12 i 17 jednostek. Na pierwszej ścieżce jest obowiązkowa karta Q, na drugiej obowiązkowa karta W. Wspólne scalenie po zakończeniu obu trwa 2. W podanym układzie można przesunąć Q o 3 jednostki bez przesuwania pozostałych części tej ścieżki poza jej koniec. 

Wyznacz początkowy koniec projektu, rezerwę całej krótszej ścieżki, nowy koniec po wydłużeniu pierwszej ścieżki o 4 i po wydłużeniu o 7. Zaproponuj neutralne objaśnienie dla osoby mówiącej „skoro Q nie jest na najdłuższej ścieżce, można ją usunąć”. Dodatkowo rozważ równoczesne wydłużenie obu ścieżek o 2. Czy dodatkowe dwie jednostki na każdej ścieżce oznaczają cztery jednostki opóźnienia projektu?

## ✍️ Stacja E. Wersja i zgodność zakresu

Karta O1 dotyczy plakatu P, wersja v1. Karta E1 dotyczy tego samego P, ale wersji v2. Karta O2 powstała dla v2, lecz ma oznaczony nieustalony status korekty. Specyfikacja fikcyjnej redakcji stanowi, że scalić można wyłącznie karty z tej samej wersji i z potwierdzoną korektą. W systemie wszystkie trzy pliki mają status „dostarczony”. Stwórz macierz dwóch możliwych par O/E i wyjaśnij, które warunki są znane, a które nie. Nie zakładaj, że dostarczenie jest zgodne z zakresem. Napisz pytanie wyjaśniające brakujący stan karty O2, a następnie opis tego, co wiadomo o wspólnej gotowości. Żaden wynik nie jest decyzją dotyczącą rzeczywistej opieki.

## ✍️ Stacja F. Wspólny komunikat

Redakcja O zgłasza: „Ukończyliśmy 3/3 nasze dokumenty”. Redakcja E: „2/2 nasze dokumenty gotowe”. W modelu istnieje jedna wspólna karta X, liczona przez oba zespoły, a odrębne karty O-A, O-B oraz E-A. Połączenia i korekty wspólnej planszy jeszcze nie rozpoczęto. Osoba prowadząca mówi: „Wykonano pięć dokumentów, cały projekt ukończony”.

Przedstaw krótki komunikat do grupy, który oddziela pięć deklaracji zespołowych od liczby unikatowych kart, a gotowość wejść od końcowego wyniku. Nie umniejszaj pracy żadnego zespołu. Nazwij czynność niezakończoną i uzasadnij, dlaczego nie wolno ogłaszać kompletności produktu.

## 🎮 Interakcja

[H5P: dwie ścieżki i wspólny dokument](../h5p/7_9_praktyka_dwie_sciezki.h5p) — cztery pola odkrywania, cztery fazy, autorski GIF oraz trzy pytania. Pakiet zapisano do recenzji, nie zaimportowano do Moodle. Tekstowy odpowiednik: w każdej fazie nazwij niezależne zadania, warunki łączenia, wspólny zasób i dowód ukończenia. Następnie wykonaj stacje A–F. [Samosprawdzenie](7_9_praktyka_dwie_sciezki_samosprawdzenie.md) ma 12 pytań z feedbackiem; [klucz](7_9_praktyka_dwie_sciezki_klucz.md) i rubryka służą wyłącznie autorefleksji.

## 🌍 Źródła

1. [AHRQ TeamSTEPPS: Overview of Key Communication Concepts and Tools](https://www.ahrq.gov/teamstepps-program/curriculum/team/overview/index.html), USA, angielski; zasada wspólnego rozumienia celu i odpowiedzialności, nie praktyka medyczna.
2. [MIT OpenCourseWare: Critical Path Method](https://ocw.mit.edu/courses/esd-36-system-project-management-fall-2012/50d2b3499047b71baaa511aa809f6712_MITESD_36F12_Lec02.pdf), 2012, USA, angielski; teoria sieci projektów, jedynie abstrakcyjny przykład.
3. [Lecture 20: Critical Path Method](https://www.youtube.com/watch?v=fDh0K3SYT6A), IIT Roorkee, Indie, angielskojęzyczny opis, 17.01.2024.
4. [Calculating a precedence network](https://www.youtube.com/watch?v=3wuBct63HhI), Víctor Yepes Piqueras, UPV, Hiszpania, angielskojęzyczny tytuł/opis, 28.11.2011.
5. [Critical Path Method Explained Step-by-Step](https://www.youtube.com/watch?v=L-Fj5vspTD0), Brent Bolton, Operations & Supply Chain Management University, angielskojęzyczny opis, 12.09.2023, region niepotwierdzony; w opisie występuje promocja certyfikatów, nie korzystamy z płatnej oferty.

Metadane filmów sprawdzono 26.12.2026 w indeksie publicznym; odtwarzanie, język audio i licencje niepotwierdzone. Nie skopiowano materiałów. Linki dotyczą ogólnej teorii planowania, a nie działań medycznych.