# 📊 5.5 — Okres wzoru i ślepe miejsca wycinka: papierowa interpretacja powtarzalności

**Samodzielna praktyka formująca, bez oceniania.** Cel: rozróżnić okres i amplitudę jawnego wzoru liczbowego od cech jego niepełnego wycinka. Wykaż na konkretnym kontrprzykładzie, dlaczego identyczne wybrane punkty nie dowodzą identyczności całego wzoru.

Powiązanie z tematem 5.5: słownictwo dotyczące drgań i zmiany w czasie wymaga odróżniania właściwości zjawiska modelowego od sposobu jego zapisu. Nie jest to ćwiczenie badań czucia ani ułożenia. Liczby są wyłącznie dowolnymi znakami na papierowych planszach. Nie reprezentują sygnałów biologicznych, pomiarów, amplitud bodźców, częstotliwości urządzeń ani wartości odniesienia. Nie wykorzystujemy narzędzi, ciała, dźwięku, urządzeń pomiarowych i rzeczywistych danych. Nie przenosimy reguł gry na badanie lub decyzję kliniczną.

## 🧭 Cztery pojęcia

Okres w fizyce ogólnej opisuje czas jednego pełnego cyklu powtarzalnego zjawiska. Częstotliwość opisuje liczbę cykli w jednostce czasu; przy znanym okresie T częstotliwość wynosi 1/T. Amplituda opisywana jest względem poziomu równowagi i nie jest miarą tego, ile cykli następuje w danym czasie. Przy każdej z tych wielkości trzeba powiedzieć, jaki przedmiot opisu, jednostkę i model przyjęto. W grze nie używamy jednostek fizycznych. Zamiast czasu mamy wyłącznie kolejne numerowane pola na papierze. Ograniczony wycinek nie musi zachować wszystkiego, co zawiera cały wzór.

Pracownia ilustracji przygotowuje paski z powtarzalnymi liczbami. Zakładamy, że każdy podany blok podstawowy jest celowo powtarzany. Minimalny okres to najmniejsza dodatnia liczba pól, po której odtworzony zostaje cały wzór. W szczególności jeden element może się powtórzyć po dwóch polach, lecz nie oznacza to jeszcze, że dwa pola stanowią okres całego bloku. Porównujemy wszystkie pozycje wzoru wraz z ich kolejnością. Własności obliczamy tylko dla podanego bloku albo w granicach obserwowanego wycinka, nigdy jedynie na podstawie domysłu o jego kontynuacji.

| oznaczenie | definicja w grze | przykład |
|---|---|---|
| T | minimalny okres pełnego, powtarzanego bloku | [0,2,0,-2] ma T=4 |
| A | największa wartość bezwzględna względem umownego zera | A=2 dla [0,2,0,-2] |
| R | rozstęp, maksimum minus minimum | R=4 dla tego samego bloku |
| S | uporządkowana lista indeksów wybranych do wycinka | S={0,2,4,6} |
| W | wartości w wycinku wraz z indeksami | [0,0,0,0] dla przykładowego S |
| ? | brak zapisanej wartości pola | nie jest liczbą, nie zastępuj zerem |

W tej konwencji A jest wielkością papierową z zadanym poziomem odniesienia, nie uniwersalną definicją dla dowolnego niesymetrycznego zjawiska. Jeśli formularz nie podaje poziomu odniesienia, można obliczyć rozstęp kompletnie podanego bloku, ale nie powinno się automatycznie nazywać go dwa razy większą amplitudą. W bloku niesymetrycznym [0,3,-1,0] A=3 na podstawie umownego zera, natomiast R=4. Obie kolumny mówią coś innego. 

Wycinek co drugie pole może sprawić, że pełen wzór zmienny wygląda na stały. To przykład utraty informacji przez selekcję, pokrewny ogólnemu pojęciu aliasingu w teorii próbkowania. W teorii sygnałów rekonstrukcja jest możliwa tylko przy określonych założeniach o sygnale i zapisie; nie wynika z samego istnienia dowolnych punktów. W tej lekcji niczego nie rekonstruujemy urządzeniem; porównujemy wyłącznie już wypisane słupki oraz alternatywne bloki papierowe.

![Infografika: dwa różne pełne paski, identyczny wycinek parzysty i odmienne wycinki nieparzyste.](5_5_praktyka_okres_i_wycinek.svg)

```mermaid
flowchart TD
 A["Jawny blok podstawowy"] --> B["T, A i R pełnego wzoru"]
 A --> C["Wybierz jawne indeksy S"]
 C --> D["Wycinek W: indeks i liczba"]
 D --> E["Porównaj wyłącznie te same indeksy"]
 E --> F["Czy różne bloki wyjaśniają ten sam W?"]
 F -->|Tak| G["Zapisz ograniczenie jednoznaczności"]
 F -->|Nie w zamkniętym zbiorze| H["Zapisz zgodność z daną hipotezą"]
```

Alternatywa tekstowa: pełny blok pozwala ustalić własności w grze. Wybór indeksów pozostawia wycinek. Porównanie dwóch wycinków wymaga wspólnych indeksów. Jeśli kilka jawnych hipotez ma ten sam wycinek, nie wybieramy jednej bez informacji rozróżniającej.

## 🔍 Przykład rozwiązany krok po kroku

Pasek K ma powtarzany blok [0,3,0,-3], a pasek L blok [0,1,0,-1]. Liczby wypisano od numeru 0 do 7.

| indeks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| K | 0 | 3 | 0 | -3 | 0 | 3 | 0 | -3 |
| L | 0 | 1 | 0 | -1 | 0 | 1 | 0 | -1 |

Najpierw obliczamy parametry całych bloków. Oba mają okres czterech pól: przesunięcie o dwa nie wystarcza, bo 3 i -3 są różnymi wartościami, tak samo 1 i -1. A(K)=3, A(L)=1. R(K)=6, R(L)=2. Równość okresów nie oznacza równości amplitud.

Następnie wydawca przygotowuje kopię wyłącznie z indeksów 0,2,4,6. Każdy punkt K oraz L ma wartość zero. Wycinki są równe, mimo że całe bloki mają różne A i R. Nie wolno użyć amplitudy wycinka jako amplitudy całego bloku. Znamy zakres czterech ujawnionych wartości, lecz nie znamy maksimum całego wzoru na podstawie wycinka. W katalogu zachowujemy więc oddzielne kolumny „A pełne” i „A na wybranych indeksach”.

Druga kopia ma indeksy 1,3,5,7. K daje [3,-3,3,-3], L daje [1,-1,1,-1]. Już pierwszy wspólny indeks w tym zestawie rozróżnia K i L. Nie wolno jednak łączyć obu wydruków bez indeksów: połączenie [0,0,0,0] oraz [3,-3,3,-3] w tej kolejności nie odtwarza oryginalnego paska K. Wpisy należy umieścić w odpowiednich miejscach, bo indeks przenosi informację o położeniu w bloku.

Wnioski są warunkowe: dla dwóch jawnie podanych hipotez dodatkowy indeks 1 wystarcza do rozróżnienia K od L. Dla dowolnego nieznanego wzoru nie ma takiej gwarancji. Nie proponujemy żadnych parametrów pomiaru ani procedury dotyczącej człowieka.

## ✍️ Praktyka: pięć stacji

Do każdego zadania użyj kartki, edytora tekstu albo tabeli. Zachowaj numery indeksów, wypisz zbiór porównywanych pasków i rozdziel dane jawne, obliczenia oraz brak informacji. Odpowiedź bez rysunku jest równoważna odpowiedzi graficznej. Pracuj jedynie z liczbami w poniższych tabelach. Po własnej próbie sprawdź uzasadnienia w kluczu. Nie korzystaj z arkuszy zawierających inne dane.

### A. Minimum okresu i amplituda

Wszystkie trzy paski są zadeklarowane jako nieskończone powtórzenia podanych bloków. P = [0,2,0,-2]; Q = [0,4,0,-4]; R = [2,-2]. Używamy nazw P,Q,R jako ID; rozstęp oznaczamy tu słowem „rozstęp”, żeby nie mylić go z nazwą paska R.

A1. Rozwiń każdy blok do pierwszych ośmiu pól. Ustal minimalny okres i wyjaśnij, dlaczego liczba wypisanych pól nie musi być okresem. Sprawdź również, czy można uznać powtarzające się zero za dowód okresu dwóch pól.
A2. Oblicz A oraz rozstęp każdego paska względem umownego zera. Wypisz wszystkie pary pasków o równym okresie, wszystkie pary o równej amplitudzie i wszystkie o równym rozstępie. Zachowaj trzy osobne zestawienia.
A3. Przeanalizuj dwa zdania: „P i Q różnią się amplitudą, więc różnią się okresem” oraz „P i R mają równą amplitudę, więc są tym samym paskiem”. Dla każdego podaj obliczenie, które pozwala je ocenić i sformułuj poprawny odpowiednik.
A4. Zapisz własny blok o okresie czterech pól i amplitudzie 2, który nie jest identyczny z P. Sprawdź wszystkie przesunięcia krótsze niż cztery pola. Uzasadnij okres i podaj rozstęp swojego bloku. Jeśli rozstęp też wynosi 4, wyjaśnij, dlaczego obie liczby nadal nie identyfikują jednoznacznie bloku.

### B. Niewidoczne różnice

Pasek M = [0,5,0,-5], N = [0,0] i O = [0,5,0,5] są powtarzane. Wycinki zachowują albo indeksy parzyste 0,2,4,6, albo nieparzyste 1,3,5,7.

B1. Wypisz obie tabele wycinków dla wszystkich trzech pasków. Podaj minimalne okresy kompletnych bloków, a nie okresy odczytane z samych wycinków. W przypadku stałego paska N przyjmujemy minimalny okres jednego pola.
B2. Wskaż, które pary pasków mają identyczne wycinki parzyste, i oceń, czy równość pozostaje dla nieparzystych. Jeśli dwa wycinki różnią się, wymień pierwszy indeks rozróżniający. Nie przesuwaj indeksów, aby uzyskać pożądaną zgodność.
B3. Oblicz A i rozstęp na pełnych blokach oraz na wycinkach parzystych. Sporządź osobną kolumnę z obliczeniami z wycinka nieparzystego. Wyjaśnij zwłaszcza, jak O może mieć A=5 w wycinku nieparzystym, lecz jego rozstęp na tym wycinku wynosi zero.
B4. Otrzymujesz sam wycinek [0,0,0,0] z indeksów parzystych. Z trzech znanych hipotez M,N,O wymień wszystkie zgodne. Następnie uzyskujesz dane „indeks 3, wartość 5”. Która hipoteza pozostaje? Uzasadnij przez podstawienie wszystkich trzech bloków do tego samego indeksu, bez założenia o tym, że są to wszystkie możliwe wzory poza grą.

### C. Indeks jest częścią informacji

Katalog C zawiera powtarzany blok [1,3,2,-1]. Osiem pól ma zostać wydrukowanych w dwóch oddzielnych książkach. Jedna zawiera indeksy parzyste, druga nieparzyste.

| książka A | indeks 0 | indeks 2 | indeks 4 | indeks 6 |
|---|---:|---:|---:|---:|
| liczba | 1 | 2 | 1 | 2 |
| książka B | indeks 1 | indeks 3 | indeks 5 | indeks 7 |
| liczba | 3 | -1 | 3 | -1 |

C1. Odtwórz osiem pól za pomocą indeksów. Potwierdź zgodność z blokiem podstawowym poprzez porównanie pól 0–3 z polami 4–7.
C2. Druga osoba skleiła liczby najpierw z całej A, potem całej B. Wypisz otrzymany ciąg i wskaż co najmniej trzy indeksy, na których jest inny od poprawnego. Sprawdź, czy oba ciągi mogą mieć identyczny rozstęp mimo innej kolejności.
C3. Bibliotekarka ma jedynie dwie listy wartości bez indeksów, wie jednak, że jedna obejmuje indeksy parzyste, a druga nieparzyste. Wypisz dwa różne pełne ciągi odpowiadające dwóm przydziałom list do grup. Nie wykorzystuj wcześniej podanego bloku jako niezależnego źródła w tej części zadania.
C4. Opracuj zwięzły nagłówek wspólnego katalogu: ID paska, pierwszy indeks, zakres, pochodzenie kolumny, jawna kolejność indeksów. Napisz, które pola pozwalają odróżnić problem braku identyfikatora grupy od błędu arytmetycznego przy liczeniu rozstępu.

### D. Nieznane to nie zero

Wydruk D ma osiem pól. Nie podano deklaracji powtarzalności. Znane są tylko następujące liczby:

| indeks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D | 0 | ? | 0 | -2 | 0 | ? | 0 | -2 |

D1. Policz A i rozstęp znanych wartości z zachowaniem umownego poziomu zero. Określ, czy odpowiadają na pytanie o A i rozstęp całych ośmiu pól. Wyjaśnij różnicę między dolnym ograniczeniem a dokładną wartością pełnego zbioru.
D2. Zaproponuj dwa uzupełnienia: pierwsze daje A=2 i powtórzenie czteropolowego bloku, drugie daje A=7 i brak powtórzenia tego bloku na pozycjach 4–7. Sprawdź wszystkie znane indeksy. Oba uzupełnienia powinny być zgodne z wydrukiem.
D3. Jeśli ktoś uzupełnia oba braki zerem i nazywa wynik „odczytanym”, wskaż błąd opisu. Jak zapisać tę samą tabelę tak, by było widoczne, które wartości były jawne, a które dodano jako hipotezę? 
D4. Udowodnij na krótkim przykładzie, że dwa bloki zawierające cztery drukowane zera na parzystych indeksach mogą mieć różne minimalne okresy. Wymień, co trzeba założyć o kontynuacji poza ośmioma polami, aby wypowiedzieć się o okresie całego wzoru.

### E. Nowy projekt katalogu porównawczego

Tworzysz wystawę papierowych pasków bez odniesień do osób lub urządzeń. Wystawa pokazuje, jakie informacje zostają po selekcji pól. Użyj trzech nowych bloków J1=[2,0,-2,0], J2=[2,6,-2,6], J3=[2,0,-2,4]. Każdy powtarza się zgodnie z deklaracją.

E1. Sprawdź, że wycinek parzysty [2,-2,2,-2] jest taki sam dla wszystkich. Oblicz A i rozstęp pełnych bloków i zaznacz, że są różne od części wyników po selekcji.
E2. Skonstruuj tabelę rozróżniania trzech hipotez. Czy sam indeks 1 wystarcza? Czy sam indeks 3 wystarcza w tym konkretnym katalogu? Pokaż wartości każdego paska w obu indeksach i uzasadnij wynik bez demonstrowania rzeczywistej techniki pomiaru.
E3. Stwórz czwarty blok J4 o tym samym wycinku parzystym i A=8. Nie musi mieć takiego samego rozstępu. Dobierz wartości nieparzyste, zapisz minimalny okres, a potem sprawdź, czy wcześniej wybrany indeks nadal rozróżnia wszystkie cztery hipotezy. Jeżeli nie, wskaż na jawnej tabeli konkretny konflikt.
E4. Przygotuj trzyzdaniowy podpis pod planszą: co zachowuje wycinek, czego nie dowodzi i jakie pozostają ograniczenia gry. Wyjaśnij, jak przedstawisz wersję dostępnego tekstu odbiorcy, który nie korzysta z ilustracji i animacji.

## 📚 Źródła i materiały uzupełniające

* [OpenStax – Fizyka dla szkół wyższych, 16.1 Fale biegnące](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/16-1-fale-biegnace), PL, ok. 2022, otwarty podręcznik; pojęcia amplitudy, okresu i częstotliwości.
* [MIT OpenCourseWare – Lecture 16: Sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/), EN, 2011; koncepcja utraty informacji i niejednoznaczności, bez projektowania układów pomiarowych.
* [Pi-stacja / Katalyst Education – Amplituda, okres i częstotliwość drgań](https://www.youtube.com/watch?v=ng99_oZ3AHY), PL, 30.08.2021, film edukacyjny, opis CC BY-NC-SA 4.0 w całości z ograniczeniami wykorzystania elementów. Jedynie link.
* [KhanAcademyPoPolsku – Amplituda, okres, częstotliwość i długość fali](https://www.youtube.com/watch?v=a5UTSWQR47A), PL, 31.10.2014, Katarzyna Kowalczyk z CFT PAN; słownictwo fizyczne.
* [MIT OpenCourseWare – Demonstration 1: Sampling](https://www.youtube.com/watch?v=zBJMh-m9b1E), EN, ok. 2011, materiał akademicki o aliasingu. Jedynie odsyłacz do wykładu, bez powtarzania czynności z demonstracji.

Źródła i metadane odnośników sprawdzono 27.12.2026; filmów nie odtwarzano, prawa ponownego użycia niepotwierdzone. Nie skopiowano żadnej grafiki, dźwięku ani filmu. Autorska grafika i czterofazowy GIF służą wyłącznie objaśnieniu tabel. W kursie nie znaleziono zweryfikowanego zgodnego pakietu H5P, dlatego dołączono [nieoperacyjną specyfikację interaktywną](5_5_praktyka_okres_i_wycinek_storyboard.md), nie gotowy H5P. Nie potwierdzono żadnego renderu/importu w Moodle. 

Otwórz [klucz](5_5_praktyka_okres_i_wycinek_klucz.md) i [samosprawdzenie](5_5_praktyka_okres_i_wycinek_samosprawdzenie.md) dopiero po własnym rozwiązaniu.