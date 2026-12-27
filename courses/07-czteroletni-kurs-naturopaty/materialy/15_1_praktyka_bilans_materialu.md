# 15.1 ♻️ Pracownia formująca: bilans materiałowy, przepływ i rzeczywisty wynik

**Powiązanie:** semestr II, moduł 15.1, higiena medyczna i zdrowie środowiskowe, praktyczny audyt ekspozycji. Nowe niezależne ćwiczenie nieoceniane, bez progu zaliczenia, poświęcone czytaniu informacji o wykorzystaniu zasobów w fikcyjnym środowisku.

> Pracujemy na wymyślonych kartach przepływu symbolicznych materiałów. Nie dotykamy rzeczywistych odpadów, materiałów medycznych, substancji chemicznych ani organizmów; nie wykonujemy doświadczeń, pomiarów środowiskowych, instruktażu segregacji lub przetwarzania. Nie interpretujemy żadnych danych jako ekspozycji człowieka, zagrożenia zdrowotnego lub decyzji klinicznej. Reguły przepływu są wyłącznie regułami gry papierowej.

**Czas:** 155 minut, w tym 115 minut praktyki. Materiały: kartka lub dokument tekstowy, opcjonalny kalkulator arytmetyczny. Wszystkie figury, schematy i tabele mają tekstowe odpowiedniki. Nie zbieraj danych o rzeczywistych osobach lub działalności podmiotu.

## 🎯 Efekty samodzielnej pracy

- Rozróżnisz stan zapasu od wielkości przepływu, uwzględniając początek i koniec okresu.
- Wyjaśnisz, dlaczego potwierdzenie przekazania materiału nie jest jeszcze potwierdzeniem jego wykorzystania.
- Obliczysz udziały z jasno określonym licznikiem i mianownikiem, bez podwójnego liczenia tej samej partii na kolejnych etapach.
- Odróżnisz poprawę jednego wskaźnika procentowego od zmniejszenia całkowitej ilości materiału wyłączonego z obiegu.
- Przeanalizujesz przesunięcie pomiędzy okresami i niespójny bilans bez dopisywania dowodów, których nie ma.
- Przygotujesz przejrzystą notatkę audytową pozwalającą rozpoznać, czy liczby odnoszą się do zasobu, etapu pośredniego czy końcowego wyniku.

## 📘 Teoria: pojęcia środowiskowe i ich odpowiednik w modelu

Zasady gospodarki o obiegu zamkniętym obejmują między innymi ograniczanie powstawania odpadów oraz utrzymywanie materiałów w obiegu gospodarczym. Eurostat omawia uporządkowanie sposobów gospodarowania odpadami, stawiając zapobieganie przed ponownym użyciem, recyklingiem, innymi formami odzysku i ostatecznym unieszkodliwianiem. Nie wynika z tego, że w każdym systemie każdy przepływ można automatycznie przypisać do danej kategorii. Definicje wskaźników są szczegółowe i zależą od zakresu statystycznego. Przykładowo unijny wskaźnik recyklingu odpadów opakowaniowych odnosi masę poddaną recyklingowi do masy powstałych odpadów opakowaniowych. Inne statystyki mogą stosować odmiennie zdefiniowany zakres. Dlatego nie wolno przenosić nazwy wskaźnika do dowolnego zestawu liczb. W naszym warsztacie nie stosujemy progów, norm prawnych ani technicznych kryteriów ewidencji rzeczywistych odpadów.

Papierowy model przedstawia fikcyjny magazyn plansz wystawowych. Każda plansza może przenosić symbole, które liczymy w umownych jednostkach materiałowych. Nie są to kilogramy, ilości rzeczywistych substancji, liczby przedmiotów medycznych ani stężenia. W modelu każdy znacznik ma jednoznaczną tożsamość w obrębie partii, a partia może być podzielona. Nazwijmy S0 stanem na początku, I dopływem zewnętrznym w okresie, O odpływem zewnętrznym, S1 stanem na końcu. Jeżeli przyjęto zachowanie bilansu, to S0+I=S1+O. Przepływy między wewnętrznymi półkami nie wchodzą do I ani O dla całego magazynu. Wchodzą do bilansu konkretnej półki, jeśli jej granicę uznano za granicę opisywanego systemu. To pojęcie granicy jest kluczowe: łączna liczba wszystkich przesunięć nie stanowi rzeczywistej ilości materiału, który wprowadzono do systemu.

W grze stan na półce jest wielkością odnoszącą się do wybranego momentu, podczas gdy przepływ opisuje sumę ruchów w ustalonym okresie. Ta sama liczba w obu kolumnach nie oznacza tej samej wielkości. Możemy mieć zapas stu znaczników i wiele ruchów obejmujących wielokrotnie te same obiekty. Jeżeli przeniesiemy dziesięć znaczników z regału A do B, a potem z B do C, suma ruchów wynosi dwadzieścia, lecz przemieszczono dziesięć unikalnych znaczników. Wskaźnik pracy magazynu i wskaźnik ilości unikalnego materiału mogą być oba przydatne, jeśli zostaną poprawnie nazwane.

Rozróżniamy także trzy statusy końca procesu. P oznacza potwierdzone przekazanie do następnego etapu, W potwierdzone końcowe wykorzystanie w rozumieniu reguł gry, R definitywny odpływ poza obieg w modelu. Jeżeli część P nadal oczekuje na rozstrzygnięcie, pozostaje w stanie otwartym. Sam wpis P nie jest dowodem W. Nie są to prawne kategorie odpadów, a modelowa dokumentacja procesu. Nie utożsamiamy usunięcia z rejestru z usunięciem materialnego obiektu. Jeżeli zapis końcowy jest niespójny, możemy stwierdzić różnicę w bilansie, ale nie znamy jej powodu bez dodatkowych informacji.

## 🖼️ Cztery etapy

![Autorski diagram stan, dopływ, przekazanie i końcowy bilans; 10 plus 40 równa się 15 plus 35.](../assets/15_1_praktyka_bilans_materialu.svg)

Grafika oryginalna, tekstowy odpowiednik: zapas na początku 10 i dopływ 40 tworzą 50 jednostek do rozliczenia. Na końcu 15 pozostaje w systemie, a 35 przekracza zewnętrzną granicę. Przekazania wewnętrzne są odrębnymi zdarzeniami.

```mermaid
flowchart TD
 A["📦 Stan początkowy + dopływ"] --> B["↔️ Ruchy wewnętrzne"]
 B --> C["🧾 Potwierdzone wyjście i wynik"]
 C --> D["⚖️ Stan końcowy + odpływ"]
 D --> E["📝 Wskaźnik z nazwą i granicą"]
```

Alternatywa: najpierw ustal granicę magazynu i okres, zsumuj początkowy stan i dopływ, odnotuj wewnętrzne ruchy osobno, ustal stan końcowy i odpływ, następnie wyjaśnij konkretne liczniki wskaźników.

[Interaktywna pracownia H5P](../h5p/15_1_praktyka_cztery_warstwy_bilansu.h5p): cztery hotspoty, cztery fazy/slajdy, opcjonalna krótka jednokrotna animacja i trzy pytania z feedbackiem. Dostępny opis tekstowy nie wymaga oglądania animacji. Pakiet sprawdzony statycznie, bez uruchamiania Moodle.

## 🔎 Rozwiązany przykład

Kartoteka K opisuje magazyn z dwiema półkami A i B. Na początku A ma 8, B ma 2 jednostki. W okresie do A wpływa z zewnątrz 40. Z A do B przechodzi 25. Z A wypływa poza magazyn 15, z B wypływa 20. Nie ma innych ruchów. Obliczamy stan końcowy A=8+40−25−15=8 oraz B=2+25−20=7. Łącznie stan końcowy wynosi 15, zewnętrzny odpływ 35. Bilans całej granicy: 10+40=15+35. Jeżeli ktoś doliczy przesunięcie wewnętrzne 25 do zewnętrznego odpływu, otrzyma 60. Będzie to wielkość wszystkich zarejestrowanych ruchów wychodzących z półek, nie odpływ z magazynu.

| Wielkość | A | B | granica całego magazynu |
|---|---:|---:|---:|
| Stan na początku | 8 | 2 | 10 |
| Dopływ zewnętrzny | 40 | 0 | 40 |
| Ruch wewnętrzny netto | −25 | +25 | 0 |
| Odpływ zewnętrzny | 15 | 20 | 35 |
| Stan na końcu | 8 | 7 | 15 |

W osobnym rejestrze 35 jednostek końcowego odpływu ma status: 25 potwierdzone W, 6 potwierdzone R, 4 nadal oczekują na wynik; nie można po prostu przyjąć, że wszystkie 35 mają status W. Udział potwierdzonego W w odpływie wynosi 25/35, czyli około 71,4%. Jeżeli analizujemy cały zasób dostępny w okresie, mianownik to 50, a udział W wynosi 25/50=50%. Oba wskaźniki mają różne znaczenie. W tekście nie wystarczy ogólne hasło „71,4 procent wykorzystania”, bez informacji o populacji materiału i stanie pozostałej części.

## 🧩 Stacja 1 — audyt dwóch regałów (20 min)

Magazyn H ma trzy półki: X, Y, Z. Na początku ich stan to odpowiednio 6, 9 i 5. W okresie wpływa z zewnątrz 30 jednostek do X i 10 do Z. Ruchy wewnętrzne: X→Y 18, Y→Z 7, Z→X 4. Odpływy poza magazyn: X 8, Y 12, Z 6. Nie ma innych ruchów.

Rozpisz osobno bilans każdej półki. Zwróć uwagę, że ruch do X zwiększa jej stan, a ruch z X go zmniejsza. Ustal stan końcowy wszystkich trzech półek i zsumuj stany. Niezależnie wykonaj bilans całego magazynu, bez wewnętrznych ruchów. Czy wyniki są zgodne? Oblicz sumę ruchów wewnętrznych i zewnętrznych. Podpisz każdą wielkość odpowiednim zakresem.

Następnie osoba redagująca raport zastępuje nazwę „suma przesunięć między półkami” nazwą „nowy materiał w magazynie”. Wyjaśnij konkretnie, dlaczego taka zmiana jest błędem. Zaproponuj zestaw dwóch odrębnych wskaźników pozwalających osobie zarządzającej papierową grą rozumieć ilość nowego materiału oraz liczbę jednostek przemieszczanych między półkami. Uzasadnij, czego nie mówi suma przesunięć o liczbie unikalnych symboli. Nie zakładaj, że wszystkie przesunięcia dotyczą innych partii.

## 🧩 Stacja 2 — etap pośredni i wynik (25 min)

Archiwum pokazuje trzy fikcyjne partie. Wszystkie jednostki znajdują się w niepowtarzających się partiach A, B i C, ale każda partia może występować w dokumentach różnych etapów.

| Partia | wejście na etap P | końcowe W | końcowe R | wynik otwarty |
|---|---:|---:|---:|---:|
| A | 30 | 21 | 6 | 3 |
| B | 20 | 12 | 4 | 4 |
| C | 10 | 5 | 1 | 4 |

Sprawdź, czy wiersze są wewnętrznie zgodne. Oblicz sumę przekazań P oraz potwierdzonych wyników W i R. Ustal wielkość wyniku otwartego. Wyjaśnij, dlaczego dodanie P i W nie daje liczby materiałów wykorzystanych, mimo że obie kolumny zawierają realne zapisane zdarzenia w grze. Podaj udział W w P oraz udział W w rozstrzygniętych końcowych wynikach W+R. Zbadaj, jaka odpowiedź na konkretne pytanie stoi za każdym wskaźnikiem.

Jeżeli wszystkie jednostki z otwartym wynikiem mogłyby zgodnie z regułą gry zakończyć jako W albo R, wyznacz możliwy zakres końcowego udziału W w całym P. Zaznacz, że górna granica jest scenariuszem, nie potwierdzonym wynikiem. Zaproponuj krótką etykietę pod tabelą, w której nie ukryjesz wyniku otwartego. Przygotuj wersję z liczbami bez zaokrąglenia oraz prosty opis słowny dla osoby nieobeznanej z procentami.

## 🧩 Stacja 3 — wzrost udziału i wzrost odpływu (25 min)

Porównaj dwie osobne rundy gry o identycznych zasadach. W rundzie J rozliczono 100 jednostek. W końcowych wynikach 70 oznaczono jako W, 30 jako R. W rundzie K rozliczono 200 jednostek, z czego W=150, R=50. Nie ma pozycji otwartych. Wylicz udziały W i R w każdej rundzie oraz bezwzględną zmianę obu wyników. Odróżnij zmianę w punktach procentowych od procentowej zmiany ilości.

Osoba przygotowująca slajd twierdzi: „Skoro udział R spadł, bezwzględny R również spadł”. Zapisz kontrprzykład bezpośrednio z tabeli, a potem przygotuj poprawną dwuzdaniową informację. W pierwszym zdaniu podaj względny wskaźnik, w drugim ilość materiału. Wyjaśnij, dlaczego poprawa jednego wskaźnika nie jest automatycznie oceną całego procesu. Nie znamy kosztów, innych przepływów ani energii wykorzystanej w realnym świecie, a nasz model nie próbuje ich opisywać.

Zaprojektuj dodatkową rundę L, która ma ten sam udział W co J, lecz mniejszą bezwzględną liczbę R. Podaj numery i obliczenie. Następnie zaprojektuj M, w której udział W jest mniejszy niż w K, ale R wynosi mniej niż 50. Wykaż arytmetycznie oba warunki. Żadna z tych rund nie jest propozycją rzeczywistej polityki; ćwiczenie pokazuje, jakie informacje tracimy, używając jedynie procentu.

## 🧩 Stacja 4 — zapas przechodzący przez okres (20 min)

W okresie T1 do systemu wpływa 80 nowych jednostek. Na początku nie ma zapasu. Na końcu 50 jednostek opuściło system z wynikiem W, 10 z wynikiem R, 20 pozostaje otwarte i w magazynie. W T2 pojawia się 40 nowych jednostek, a 20 pozostaje z T1. W T2 odpływa W=45 oraz R=5, na końcu otwartych pozostaje 10. Dodatkowy wykaz mówi, że z 45 końcowych W w T2 aż 15 dotyczy pierwszego okresu, a 30 dotyczy drugiego.

Sprawdź bilans obu okien czasowych i bilans wspólny. Następnie oblicz iloraz W w T2 do nowego dopływu w T2. Czy przekracza jeden? Dlaczego nie jest to dowód, że powstał dodatkowy materiał? Wskaż mianownik obejmujący zapas z poprzedniego okresu. Oblicz udział końcowego W w materiale dostępnym w T2 oraz udział potwierdzonego dotychczas W w odrębnej kohorcie wejścia T1 i T2. Zastanów się, których dalszych danych potrzebowałbyś, by rozliczyć R i stan otwarty oddzielnie dla każdej kohorty. Nie wpisuj brakującego przydziału samodzielnie.

Redaktor użył na wykresie nazwy „wydajność nowych materiałów T2” dla 45/40. Zaproponuj dwie poprawki podpisu: jedna wykorzystuje 45/60 dla całego zasobu T2, druga 30/40 dla potwierdzonego W w nowej kohorcie. Podaj jedno zdanie wyjaśniające różnicę.

## 🧩 Stacja 5 — niespójność i korekta raportu (25 min)

Raport planszy Q deklaruje S0=12, I=48, S1=16, O=40. Nie wymienia żadnej innej wielkości. Wyznacz różnicę bilansową. Autor proponuje wpisać brakujące jednostki jako R bez dowodu. Wyjaśnij, dlaczego bilans ujawnia niezgodność, lecz nie rozstrzyga jej charakteru. Przygotuj trzy różne hipotetyczne korekty pojedynczego pola, które wyrównałyby równanie, i zaznacz, że są wariantami, nie rozstrzygnięciami. Wymień, jaka dokumentacja gry byłaby potrzebna, by potwierdzić każdy z wariantów.

W nowej wersji raportu pojawia się karta potwierdzająca, że faktyczny stan końcowy wynosił 20, a pozostałe wartości są właściwe. Zapisz poprawione równanie. Wyjaśnij, co ta zmiana mówi o różnicy oraz czego nie pozwala wnioskować o końcowej klasyfikacji O. Nie kasuj poprzedniej wersji: sporządź dwa krótkie zapisy stanu wiedzy z etykietą V1 i V2. W V1 zapisz niezgodność, w V2 skorygowany stan i wyrównany bilans. Opracuj zwięzły opis wyników zawierający liczby, zakres oraz pozostałe ograniczenia.

## 📚 Źródła i materiały

Podstawy pojęć: [Eurostat, Policy context – Waste](https://ec.europa.eu/eurostat/web/waste/information-data/policy-context), [Eurostat, Recycling rates for packaging waste](https://ec.europa.eu/eurostat/databrowser/view/ten00063/), [Eurostat, Information on data – Circular economy](https://ec.europa.eu/eurostat/web/circular-economy/information-data). Nie przytaczamy rzeczywistych wskaźników ilościowych ani wytycznych postępowania z odpadami. Zadania są autorskie, fikcyjne.

Multimedia, publiczne opisy sprawdzone 27.12.2026; nie odtwarzano nagrań, nie kopiowano grafiki ani dźwięku:
- [How do we manage waste in the EU? Stats in a Wrap](https://www.youtube.com/watch?v=pE7a4N9GDKk), Eurostat/EEA, EN, 05.02.2023, UE; licencja niepotwierdzona.
- [Beyond the buzzwords: green economy, circular economy and climate change mitigation](https://www.youtube.com/watch?v=9fPKQFb_Lmk), Eurostat, EN, 08.12.2026, UE; licencja niepotwierdzona.
- [Film edukacyjny – Odzyskiwanie surowców wtórnych w Polsce](https://zpe.gov.pl/a/film-edukacyjny/Dre0fP4vW), Englishsquare.pl/ZPE, PL, data nieustalona, strona wskazuje CC BY-SA 3.0; jedynie link.
- [Jak to vypadá na třídicí lince](https://edu.ceskatelevize.cz/video/5585-jak-to-vypada-na-tridici-lince), Česká televize, CZ, data nieustalona, licencja niepotwierdzona. Materiał do ogólnego kontekstu, nie jako instrukcja praktyki.

## 🔁 Samosprawdzenie

[Klucz i rubryka samooceny](15_1_praktyka_bilans_materialu_klucz.md). [12 pytań GIFT z feedbackiem](15_1_praktyka_bilans_materialu.gift), odrębny nieoceniany zestaw; można odczytać bez importu. Nie ma progu zaliczenia.
