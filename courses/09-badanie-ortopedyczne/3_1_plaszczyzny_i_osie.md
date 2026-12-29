# 3.1. Płaszczyzny i osie

## 3.1.1. Podstawy teoretyczne i anatomia kliniczna

### Cele kształcenia

Po zakończeniu zajęć uczestnik rozróżnia płaszczyzny anatomiczne i osie obrotu, opisuje ruch segmentu względem segmentu odniesienia, odróżnia ruch rzeczywisty od jego rzutu na obraz dwuwymiarowy, wykonuje powtarzalny pomiar kliniczny oraz rozpoznaje sytuacje wymagające odstąpienia od badania. Proponowany czas: 90 minut teorii i 120 minut praktyki. Materiał edukacyjny nie zastępuje indywidualnej oceny klinicznej ani uprawnień zawodowych.

### Układ odniesienia

Pozycja anatomiczna oznacza wyprostowaną sylwetkę, kończyny górne wzdłuż tułowia, dłonie skierowane do przodu. Nazwy kierunków odnoszą się do ciała badanego, nie do obserwatora. Płaszczyzna jest konstrukcją geometryczną, a oś jest linią, wokół której opisujemy obrót. W modelu idealnym oś jest prostopadła do płaszczyzny ruchu. Nie należy utożsamiać osi obrotu z osią mechaniczną kończyny ani z linią działania siły.

| Płaszczyzna | Oś prostopadła | Przykłady |
|---|---|---|
| Strzałkowa (sagittal) | Poprzeczna, przyśrodkowo-boczna | Zgięcie łokcia, wyprost kolana |
| Czołowa (frontal/coronal) | Strzałkowa, przednio-tylna | Odwodzenie ramienia, zgięcie boczne tułowia |
| Poprzeczna (transverse) | Podłużna | Rotacja tułowia w staniu |
| Ukośna | Zależna od orientacji płaszczyzny | Unoszenie ramienia w płaszczyźnie łopatki |

Płaszczyzna pośrodkowa jest szczególną płaszczyzną strzałkową. Ruch kończyny nie musi przebiegać w płaszczyźnie przechodzącej przez środek całego ciała. Gdy pacjent leży, płaszczyzny anatomiczne obracają się wraz z nim względem gabinetu. W badaniu rotacji biodra przy zgiętym kolanie oś lokalna uda nie musi pokrywać się z pionem pomieszczenia.

### Kinematyka przestrzenna

Bryła sztywna ma sześć stopni swobody: trzy translacje i trzy obroty. Model stawu zawiasowego ogranicza tę liczbę w celu uproszczenia opisu, lecz rzeczywisty staw wykazuje ruchy sprzężone. Przykładowo podczas zgięcia kolana zmieniają się kontakty powierzchni stawowych, a obrót nie zachodzi stale wokół jednego nieruchomego punktu. Oś chwilowa może zmieniać orientację i położenie. Goniometr mierzy przybliżony kąt między segmentami, nie lokalizuje dokładnej osi chwilowej.

W układzie lokalnym można przyjąć osie x skierowaną w prawo pacjenta, y ku przodowi i z ku górze. Jest to prawoskrętny układ współrzędnych. Znak obrotu określa reguła prawej dłoni. W dokumentacji klinicznej zamiast samych znaków należy podawać nazwę ruchu i stronę. Kolejność obrotów przestrzennych wpływa na wynik: obrót wokół x, a następnie z, nie jest na ogół równoważny kolejności odwrotnej. Dlatego wyniki systemów trójwymiarowych wymagają informacji o definicjach segmentów i kolejności obrotów.

### Zastosowanie regionalne

| Region | Ruch dominujący | Obserwacja kompensacji |
|---|---|---|
| Bark | Zgięcie, odwodzenie, rotacja | Wyprost lędźwiowy, pochylenie tułowia, ruch łopatki |
| Łokieć | Zgięcie i wyprost | Przemieszczenie ramienia |
| Przedramię | Pronacja i supinacja wokół osi podłużnej przedramienia | Rotacja barku |
| Biodro | Zgięcie, odwodzenie, rotacja | Przodopochylenie lub rotacja miednicy |
| Kolano | Zgięcie i wyprost z komponentą rotacyjną | Ruch biodra, stopy i tułowia |
| Stopa | Zgięcie grzbietowe i podeszwowe; ruchy złożone | Unoszenie pięty, rotacja podudzia |
| Kręgosłup | Zgięcie, wyprost, zgięcie boczne, rotacja | Ruch miednicy i sąsiednich odcinków |

Pronacja i supinacja stopy są ruchami złożonymi; nie są prostymi synonimami ewersji i inwersji. Ruch łopatki podczas unoszenia kończyny górnej jest fizjologiczny, a nie automatycznie patologiczny. W analizie chodu zgięcie biodra, rotacja miednicy i ruch w płaszczyźnie czołowej zachodzą jednocześnie. Opis powinien rozdzielać obserwację od interpretacji przyczynowej.

### Geometria pomiaru

Kąt między dwoma wektorami u i v można wyznaczyć z iloczynu skalarnego: cos(theta) = (u·v)/(|u||v|). W praktyce klinicznej wektory przybliżają osie segmentów wyznaczone przez punkty orientacyjne. Rzut na zdjęcie może skrócić pozorną długość segmentu i zmienić kąt. Przykład dydaktyczny: dwa odcinki o kącie przestrzennym 90 stopni nie muszą tworzyć kąta 90 stopni na nagraniu wykonanym ukośnie. Nie wolno zatem traktować pojedynczego ujęcia jako pomiaru pełnej rotacji przestrzennej.

### Autorski schemat SVG/XML

Schemat przedstawia lokalny układ osi w rzucie aksonometrycznym, nie jest atlasem anatomicznym.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" role="img" aria-labelledby="t d">
<title id="t">Trzy płaszczyzny i osie</title>
<desc id="d">Płaszczyzny xy, xz i yz przecinają się w początku układu; każda oś jest prostopadła do odpowiedniej płaszczyzny.</desc>
<rect width="640" height="360" fill="white"/>
<g stroke-width="2">
<polygon points="180,230 340,230 420,170 260,170" fill="#eab308" fill-opacity=".25" stroke="#a16207"/>
<polygon points="180,230 340,230 340,70 180,70" fill="#22c55e" fill-opacity=".2" stroke="#15803d"/>
<polygon points="260,270 340,210 340,50 260,110" fill="#3b82f6" fill-opacity=".2" stroke="#1d4ed8"/>
<path d="M140 200 H460 M200 245 L400 95 M300 310 V25" stroke="#111827" fill="none" stroke-dasharray="7 4"/>
</g>
<g font-family="sans-serif" font-size="16" fill="#111827">
<text x="465" y="205">x: boczna</text><text x="405" y="92">y: przednia</text><text x="310" y="25">z: górna</text>
<text x="20" y="320">xy: poprzeczna; xz: czołowa; yz: strzałkowa</text>
</g></svg>
```

## 3.1.2. Procedura praktyczna, bezpieczeństwo i interpretacja

### Przygotowanie

Uzyskaj świadomą zgodę, wyjaśnij cel i zakres badania. Zapytaj o uraz, operację, ograniczenia zalecone przez lekarza, ból spoczynkowy, gorączkę, zaburzenia czucia i osłabienie. Przygotuj stabilne krzesło, leżankę, goniometr, ewentualnie statyw i znaczniki. Zapewnij intymność, odpowiednie oświetlenie i możliwość podparcia. Zapisz stronę dominującą oraz wyjściowe nasilenie objawów.

### Sekwencja badania

1. Ustal zadanie funkcjonalne i pozycję wyjściową.
2. Oceń bezpieczeństwo, zdolność utrzymania równowagi i tolerancję obciążenia.
3. Zidentyfikuj segment ruchomy i segment odniesienia oraz przewidywaną płaszczyznę.
4. Poproś o powolny ruch czynny w dostępnym, tolerowanym zakresie.
5. Obserwuj początek ruchu, jego przebieg, końcową pozycję i objawy; odnotuj kompensacje.
6. Jeżeli jest to bezpieczne, powtórz pomiar w ustalonej pozycji i przy jednakowej stabilizacji.
7. Ruch bierny oceniaj tylko przy wskazaniach, zgodzie i braku przeciwwskazań; nie wymuszaj końcowego zakresu.
8. Zapisz wyniki, ograniczenia pomiaru, reakcję po badaniu i dalszy plan.

### Pracownia A: goniometria kolana

Pacjent leży na plecach, jeżeli toleruje pozycję. Zidentyfikuj okolicę nadkłykcia bocznego kości udowej, krętarza większego i kostki bocznej. Oś przyrządu umieść w okolicy nadkłykcia bocznego, ramię nieruchome skieruj wzdłuż uda, a ruchome wzdłuż podudzia. Poproś o czynne zgięcie kolana, bez wymuszania zakresu. Obserwuj zmianę pozycji biodra i miednicy. Zapisz pozycję, metodę, kąt początkowy i końcowy, ból oraz powód zakończenia. Nie porównuj bezpośrednio pomiaru w leżeniu z pomiarem w staniu pod obciążeniem.

### Pracownia B: unoszenie ramienia

W staniu lub siadzie z bezpiecznym podparciem porównaj zgięcie, odwodzenie i unoszenie w płaszczyźnie łopatki. Płaszczyzna łopatki jest zwykle skierowana skośnie ku przodowi względem płaszczyzny czołowej; jej orientacja jest indywidualna i zmienia się w ruchu. Nie blokuj fizjologicznego ruchu łopatki podczas pomiaru całkowitego unoszenia. Jeżeli oceniasz wyłącznie komponentę ramienno-łopatkową, opisz odrębny protokół i sposób stabilizacji. Obserwuj wyprost tułowia, pochylenie boczne, zmianę toru i objawy.

### Pracownia C: analiza zadania funkcjonalnego

Wybierz wstawanie z krzesła lub płytki przysiad przy podparciu, zależnie od możliwości pacjenta. Obserwuj z boku i z przodu. W widoku bocznym opisuj przede wszystkim zgięcie bioder i kolan oraz pochylenie tułowia; w widoku przednim przesunięcia boczne i wzajemne położenie kolana i stopy. Nie rozpoznawaj uszkodzenia więzadła na podstawie samego przyśrodkowego przemieszczenia kolana. Zmiana może zależeć od rotacji biodra, ustawienia stopy, bólu, budowy anatomicznej, strategii równowagi lub perspektywy kamery.

### Pracownia D: nagranie dwuwymiarowe

Po uzyskaniu odrębnej zgody na rejestrację ustaw kamerę stabilnie, z osią optyczną możliwie prostopadłą do badanej płaszczyzny. Utrzymuj stałą odległość i wysokość, unikaj obiektywu ultraszerokokątnego. Umieść wzorzec długości w płaszczyźnie ruchu, jeżeli analizujesz odległości. Nie zapisuj danych identyfikacyjnych w nazwie pliku; stosuj zatwierdzone miejsce przechowywania i ograniczenia dostępu. Wskaż klatkę początkową, końcową oraz punkty orientacyjne. Zapisz, czy wynik jest kątem projekcyjnym. Nie wyprowadzaj z niego momentu siły bez dodatkowych danych kinetycznych.

### Powtarzalność i niepewność

W ćwiczeniu szkoleniowym wykonaj trzy pomiary przy identycznym protokole. Dla wyników 108, 111 i 110 stopni średnia wynosi 109,7 stopnia, a rozstęp 3 stopnie. Nie jest to dowód dokładności ani minimalnej wykrywalnej zmiany. SEM i MDC wymagają danych o rzetelności konkretnej metody w odpowiedniej populacji. Przy spełnieniu założeń MDC95 = 1,96 × sqrt(2) × SEM. Zmiana mniejsza od MDC może być rzeczywista, lecz nie można jej wiarygodnie odróżnić od błędu pomiaru na tym poziomie ufności. Znaczenie kliniczne zmiany jest odrębnym zagadnieniem.

### Bezpieczeństwo i diagnostyka różnicowa

| Obserwacja | Hipotezy do rozważenia | Dalsze postępowanie |
|---|---|---|
| Ograniczony ruch czynny, względnie zachowany bierny | Ból, osłabienie, zaburzenie sterowania, uszkodzenie ścięgna lub nerwu | Wywiad, ocena siły i neurologiczna w granicach bezpieczeństwa |
| Ograniczenie czynne i bierne | Sztywność torebkowa, obrzęk, zmiany kostne, reakcja ochronna | Ocena przebiegu, konsultacja zależnie od obrazu |
| Nagła deformacja po urazie | Złamanie lub zwichnięcie | Nie wymuszać ruchu; pilna pomoc medyczna |
| Gorący obrzęknięty staw z gorączką | Zakażenie stawu lub inny ostry proces zapalny | Pilna ocena lekarska |
| Zimna blada kończyna, nowe zaburzenia czucia lub ruchu | Niedokrwienie lub uraz naczyniowo-nerwowy | Natychmiastowa pomoc medyczna |
| Narastający ból nieproporcjonalny do urazu | Zespół ciasnoty przedziałów lub inna poważna patologia | Natychmiastowa ocena ratunkowa |
| Nowe zaburzenia zwieraczy z niedoczulicą siodłową | Podejrzenie zespołu ogona końskiego | Natychmiastowa ocena ratunkowa |

W przypadku bezpośredniego zagrożenia życia lub kończyny uruchom pomoc ratunkową (112 lub 999 w Polsce). Nie stosuj prowokacji, manipulacji ani wymuszonego zakresu w celu potwierdzania stanów alarmowych. Brak pojedynczej czerwonej flagi nie wyklucza poważnej patologii. Po operacji przestrzegaj indywidualnych ograniczeń obciążania i ruchu. Przerwij badanie także na żądanie pacjenta, przy zasłabnięciu lub nieoczekiwanym nasileniu objawów.

```mermaid
flowchart TD
 A[Wywiad i zgoda] --> B{Podejrzenie stanu alarmowego?}
 B -->|Tak| C[Przerwij i zapewnij odpowiednią pomoc]
 B -->|Nie| D[Ustal segment i płaszczyznę]
 D --> E[Ruch czynny w tolerowanym zakresie]
 E --> F{Nowe niepokojące objawy?}
 F -->|Tak| C
 F -->|Nie| G[Pomiar i obserwacja kompensacji]
 G --> H[Interpretacja z uwzględnieniem niepewności]
 H --> I[Dokumentacja i dalszy plan]
```

## 3.1.3. Przypadek kliniczny, dokumentacja i samoocena

### Przypadki symulowane

**A. Bark.** Pacjent zgłasza ból podczas sięgania na półkę. W staniu unosi ramię do 125 stopni z wyraźnym wyprostem tułowia. W siadzie z kontrolą tułowia osiąga 105 stopni. Wniosek: zmiana warunków pomiaru wpływa na wynik; nie można na tej podstawie rozpoznać konkretnego uszkodzenia. Należy zbadać tolerancję ruchu, wywiad urazowy, siłę i ewentualne objawy neurologiczne.

**B. Kolano.** Podczas wstawania z krzesła obserwuje się przyśrodkowe przesunięcie kolana. Nagranie boczne nie ujawnia rotacji uda. Wniosek: obserwacja czołowa nie identyfikuje mechanizmu przestrzennego. Porównaj ustawienie stopy, ruch miednicy, ból i powtarzalność zadania. Nie przypisuj automatycznie przyczyny osłabieniu jednego mięśnia.

**C. Biodro.** Pacjent w leżeniu zgłasza ograniczenie rotacji wewnętrznej. Przy pomiarze miednica obraca się wraz z udem. Po bezpiecznej stabilizacji wynik jest mniejszy. Zapisz obie metody, nie traktuj różnicy jako pogorszenia stanu pacjenta. W razie bólu pachwiny uwzględnij różne źródła stawowe i pozastawowe.

**D. Uraz.** Po upadku pacjent ma deformację przedramienia i nowe drętwienie palców. Nie wykonuj pomiaru zakresu ruchu. Zapewnij pilną pomoc, odnotuj objawy i czas ich wystąpienia, nie podejmuj samodzielnej repozycji.

### Dokumentacja SOAP — przykład dydaktyczny

- S: ból prawego barku podczas sięgania, NRS 3/10 w zadaniu, zgoda na badanie.
- O: czynne unoszenie w płaszczyźnie strzałkowej w siadzie, goniometr, 0–105 stopni, obserwowany wyprost tułowia przy końcu zakresu; po powtórzeniu 107 stopni. Ból 3/10. Brak nowych objawów w trakcie zadania.
- A: ograniczenie wykonania zadania, możliwy wpływ bólu i strategii ruchowej; etiologia nieustalona. Wynik nie stanowi samodzielnego rozpoznania.
- P: uzupełnić wywiad i badanie regionalne, powtórzyć pomiar w tym samym protokole, przekazać zalecenia bezpieczeństwa.

### Formularz pomiarowy

| Pole | Wartość |
|---|---|
| Data, identyfikator pacjenta, badający | |
| Strona, segment, zadanie | |
| Pozycja, płaszczyzna, oś | |
| AROM/PROM, przyrząd, punkty orientacyjne | |
| Zakres początkowy i końcowy | |
| Powtórzenia, ból przed/w trakcie/po | |
| Stabilizacja, kompensacje, ograniczenia | |
| Objawy alarmowe i decyzja | |
| Zgoda na nagranie, jeśli dotyczy | |

### Egzamin OSCE

Cztery stacje po 10 minut: identyfikacja płaszczyzn na modelu, goniometria kolana, analiza zadania funkcjonalnego oraz decyzja bezpieczeństwa w symulacji urazu. Proponowana punktacja każdej stacji: komunikacja 2, przygotowanie 2, technika 3, interpretacja 2, dokumentacja 1. Próg dydaktyczny 28/40, pod warunkiem braku krytycznego błędu bezpieczeństwa. Jest to autorska propozycja, nie zwalidowany egzamin.

### Pytania kontrolne z odpowiedziami

1. Jaka oś odpowiada zgięciu kolana w modelu prostym? Poprzeczna.
2. Czy płaszczyzna strzałkowa musi dzielić ciało na równe połowy? Nie, tylko pośrodkowa.
3. Czy oś lokalna uda zawsze jest pionowa? Nie.
4. Ile stopni swobody ma swobodna bryła sztywna? Sześć.
5. Czy goniometr wyznacza oś chwilową stawu? Nie.
6. Czy kolejność obrotów przestrzennych ma znaczenie? Tak.
7. Czy kąt na zdjęciu zawsze odpowiada kątowi przestrzennemu? Nie.
8. Czy ruch łopatki podczas unoszenia ramienia jest zawsze kompensacją patologiczną? Nie.
9. Czy rozstęp trzech pomiarów jest równy MDC? Nie.
10. Czy widok czołowy przysiadu wystarcza do rozpoznania uszkodzenia więzadła? Nie.
11. Co zrobić przy deformacji po urazie i nowym drętwieniu? Przerwać badanie ruchomości i zapewnić pilną pomoc.
12. Jakie informacje umożliwiają porównanie kolejnych pomiarów? Pozycja, strona, metoda, stabilizacja, punkty orientacyjne, rodzaj ruchu i warunki badania.

### Literatura i multimedia

Źródła sprawdzone 29.12.2026; poniżej odnośniki do materiałów, bez kopiowania cudzych ilustracji.

1. OpenStax, Anatomy and Physiology 2e, rozdział 1.6, Anatomical Terminology, USA: https://openstax.org/books/anatomy-and-physiology-2e/pages/1-6-anatomical-terminology — ilustracja 1.14, podstawy płaszczyzn.
2. Koldenhoven RM, Behnke RS, Kinetic Anatomy, wyd. 5, fragment wydawcy Human Kinetics: https://us.humankinetics.com/blogs/excerpt/anatomical-planes-and-axes-of-movement — osie ruchu. Materiał chroniony; wyłącznie odnośnik.
3. Uniwersytet Jagielloński Collegium Medicum, Introduction to anatomy, plansza płaszczyzn i osi: https://katedra-anatomii.cm-uj.krakow.pl/cm/uploads/2019/10/Introduction-to-anatomy.pdf#page=10 — licencja ponownego użycia niepotwierdzona, wyłącznie odnośnik.
4. TeachMeAnatomy, Anatomical Planes: https://teachmeanatomy.info/the-basics/anatomical-terminology/planes/ — ilustracja 1 opisana przez wydawcę jako Connexions, CC BY 3.0; licencja dotyczy tej ilustracji, nie całej witryny. Nie kopiowano grafiki.

Nie zweryfikowano konkretnych filmów ani licencji pozostałych ilustracji. Podane źródła wspierają przede wszystkim anatomię i geometrię; procedury kliniczne, przypadki, punktacja i schematy są autorskim materiałem dydaktycznym wymagającym niezależnej recenzji klinicznej. Nie przeprowadzono walidacji psychometrycznej ani testu renderowania w Moodle.
