# 12.3 – Praktyka formująca: okno odczytu, alias i niejednoznaczność przebiegu

🎯 **Cel:** wyjaśnić, jak dwa różne pełne papierowe ciągi mogą dać identycznie wyglądający fragment danych, gdy zachowano tylko wybrane pozycje, oraz odróżniać zaobserwowany wzór od hipotezy o pełnym ciągu. Powiązanie z tematyką opisu sygnałów w 12.3; jest to odrębne ćwiczenie formujące, bez ocen i bez zmiany rozdziału lub istniejącego banku.

⚠️ **Wyłącznie papierowy model** z wymyślonymi znakami i indeksami. Nie są to sygnały mózgu, rzeczywiste wykresy, nagrania, dane pacjentów, urządzenia, parametry kliniczne ani ustawienia aparatury. Nie wykonujemy badań, nie generujemy ani nie odtwarzamy dźwięku, muzyki, bodźców lub sygnałów dla człowieka. Praktyka nie jest modelem rzeczywistego EEG, nie ustala częstotliwości, progów, kryteriów diagnostycznych, procedur, terapii ani zasad interpretacji wyników klinicznych.

## 1. Orientacja teoretyczna

Wyobraźmy sobie kartkę, na której znajdują się kolejno oznaczone pola. Na każdym polu widnieje symbol, na przykład trójkąt, kwadrat lub koło. Jeżeli przykryjemy część pól nieprzezroczystą kartką z okienkami, zobaczymy wyłącznie pewne pozycje. Zapis odczytanych pól może być prawidłowy, a mimo to nie rozstrzygać, jakie wartości były w miejscach zasłoniętych. Nie jest to zjawisko związane z błędnym przepisaniem konkretnego pola. Jest to utrata informacji o indeksach, których model odczytu nie obejmuje.

W teorii sygnałów pojęcie próbkowania odnosi się do reprezentacji za pomocą wybranych wartości. Alias oznacza w tym ujęciu sytuację, kiedy różne pierwotne przebiegi dają nierozróżnialną reprezentację po takim wyborze. Profesor Alan V. Oppenheim przedstawia ten problem w materiałach MIT OpenCourseWare dotyczących próbkowania. W rzeczywistej teorii i technice występują dodatkowe warunki, które nie są przedmiotem tego ćwiczenia. Tutaj stosujemy wyłącznie analogię skończonych papierowych ciągów. Nie wyprowadzamy z tej analogii żadnego zalecenia dotyczącego badania, częstotliwości próbkowania ani ustawiania urządzeń.

W papierowym modelu odczyt jest funkcją wyboru indeksów. Dla pełnej listy znaków S i zbioru zachowanych pozycji I otrzymujemy nową listę S|I zawierającą dokładnie znaki z I w kolejności indeksów. Jeżeli dwa pełne rzędy mają tę samą listę w każdym z indeksów I, ich widoczne odczyty są identyczne. Nie oznacza to, że pełne rzędy są jednakowe. W miejscach poza I można przypisać różne wartości, nawet jeżeli wszystkie zachowane wartości były takie same. Tę sytuację będziemy nazywać nierozróżnialnością względem określonej maski.

Warto odróżnić położenie w nowym odczycie od pierwotnego indeksu. Jeżeli lista zawiera cztery koła, a pochodzi z indeksów 0, 3, 6 i 9, jej pierwsze, drugie, trzecie i czwarte położenie nie oznaczają czterech sąsiednich pól pełnego szeregu. Zgubienie etykiet indeksów utrudnia porównanie kolejnych odczytów, nawet gdy symbole zachowano poprawnie. W naszym modelu indeksy to abstrakcyjne numery kart, nie jednostki czasu.

Od widocznego wzoru odróżniamy również hipotezę o powtarzalności pełnego rzędu. Papierowy pas może zawierać zmiany, których akurat nie obejmuje maska. Powtarzalny odczyt nie jest dowodem, że pełny rząd składał się z identycznych symboli ani że jego długość cyklu była taka sama jak w odczytanej liście. Jeżeli w dodatkowym modelu podamy warunki dotyczące dopuszczalnych pełnych rzędów, możemy zawęzić zbiór możliwości. Takie warunki muszą jednak zostać nazwane jako założenia, a nie odczytane fakty. 

| Element | Pytanie do modelu |
|---|---|
| Pełny rząd | Jakie symbole znajdują się na wszystkich indeksach? |
| Maska | Które pozycje ujawnia kartka? |
| Odczyt | Jakie wartości rzeczywiście zachowano? |
| Hipoteza | Które pełne rzędy zgadzają się z odczytem? |
| Granica | Jakich pozycji nie można odtworzyć bez dodatkowych założeń? |

![Dwa pełne rzędy dają jeden odczyt](12_3_praktyka_maska_i_alias.svg)

Alt: pole pierwsze przedstawia pełny rząd A, drugie odmienny pełny rząd B, trzecie maskę zasłaniającą niektóre pozycje, czwarte równoważne odczyty obu rzędów. Różnice poza oknami pozostają niewidoczne. 

```mermaid
flowchart TD
 A[Pełny rząd A] --> C[Maska I]
 B[Pełny rząd B] --> D[Ta sama maska I]
 C --> E[Odczyt]
 D --> F[Odczyt]
 E --> G{Identyczne?}
 F --> G
 G -->|Tak| H[Brak rozróżnienia względem I]
 G -->|Nie| J[Różnica na jawnej pozycji]
```

[Własna animacja GIF](12_3_praktyka_maska_i_alias.gif) przedstawia cztery kolejne fazy bez dźwięku. [Specyfikacja interakcji H5P](12_3_praktyka_maska_i_alias_storyboard.md) jest wyraźnie NIEOPERACYJNYM storyboardem; nie potwierdzono zgodności lokalnego bogatego formatu H5P dla tego kursu. Wszystkie tabele i odpowiedzi pozostają dostępne bez animacji.

## 2. Przykład rozwiązany

Rozważmy dwa pełne papierowe rzędy. Używamy symboli O – koło oraz X – kwadrat; nie przypisujemy im żadnego znaczenia medycznego.

| Indeks i | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| A | O | O | O | O | O | O | O | O |
| B | O | X | O | X | O | X | O | X |

Maska I ujawnia indeksy {0, 2, 4, 6}. Odczyt A to O O O O, odczyt B to również O O O O. Nie znamy pełnego rzędu tylko na podstawie odczytu. Wartości w pozycjach 1, 3, 5, 7 mogą być inne. W pełnym A wzór jest stały, w B występuje naprzemienność dwóch znaków. Obserwacja samej listy z oknami nie wystarczy do odróżnienia tych dwóch hipotez. 

Druga maska J ujawnia indeksy {1, 3, 5, 7}. A daje O O O O, B daje X X X X. Odczyty rozróżniają obydwa skonstruowane rzędy. To nie znaczy, że każdy możliwy pełny szereg został przez nie rozstrzygnięty, gdybyśmy zachowali tylko J. Jednak zestaw I oraz J ujawnia wszystkie osiem pozycji w tej konkretnej planszy. Odtworzenie pełnego rzędu jest wtedy możliwe przez uporządkowanie wszystkich etykiet indeksów, o ile obie maski nałożono na ten sam, niezmieniony rząd. Jeśli nie ma danych o wspólnym pochodzeniu, nie wolno bezwarunkowo łączyć dwóch fragmentów.

W raporcie dla I napiszemy „Na czterech wskazanych indeksach występuje O. Nie rozstrzygnięto wartości na pozostałych; dwa przedstawione pełne rzędy są zgodne z tym odczytem”. Nie napiszemy „pełny rząd jest stały”, chociaż taka hipoteza jest zgodna z widocznymi znakami.

## 3. 📝 Sześć stacji papierowych

Nie wykonuj ćwiczeń na urządzeniach, sygnałach lub osobach. Zapisuj pełne i odczytane listy symboli oraz ich indeksy. Porównaj swoje rozwiązania z osobnym kluczem.

### A. Maska co trzecie pole

| Indeks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| P | A | B | C | A | B | C | A | B | C |
| Q | A | A | A | A | A | A | A | A | A |

Maska M ujawnia {0,3,6}, N ujawnia {1,4,7}. Podaj cztery wyniki: P|M, Q|M, P|N, Q|N. Wskaż wartość na pełnym rzędzie, której nie ujawnia żadna z dwóch masek. Utwórz trzeci rząd R zgodny z P na wszystkich sześciu jawnych indeksach, ale różniący się na przynajmniej jednej zasłoniętej pozycji. Wyjaśnij różnicę między rozróżnieniem P i Q a jednoznacznym odtworzeniem P.

### B. Różne położenia tego samego odstępu

Rząd T: 1 2 3 4 1 2 3 4 1 2 3 4 przy indeksach od 0 do 11. Trzy maski: I0 = {0,4,8}, I1 = {1,5,9}, I2 = {2,6,10}. Oblicz odczyty i porównaj ich zmienność. Czy różnica pierwszych znaków między maskami stanowi dowód zmiany pełnego rzędu? Podaj brakujące indeksy potrzebne do pełnego odczytu tej planszy oraz jeden inny pełny rząd, który zgadza się z T na dziewięciu ujawnionych indeksach. 

### C. Indeks utracony w skrócie

Dwa fikcyjne archiwa zawierają listy A B A B. Pierwsze podaje indeksy {0,2,4,6}, drugie {1,2,3,4}. Narysuj tabelę o indeksach od 0 do 6, wpisując osobno wartości z każdego archiwum i oznaczając puste pola. Czy same listy są identyczne? Czy też obie opisują te same pozycje? Jeżeli hipotetycznie pochodzą z jednego niezmiennego rzędu, czy istnieje sprzeczność? Sprawdź każdy wspólny indeks dokładnie. Jakiego wniosku nie wolno wysnuć, jeśli nie wiadomo, czy listy pochodzą z tej samej planszy?

### D. Powiększenie obrazu a nowa informacja

Odczyt po nałożeniu M ujawnia indeksy 0, 3, 6 oraz ich wartości A, B, A. Wersja widoku V rysuje każdy znak trzy razy, uzyskując AAA BBB AAA. Wersja W zachowuje trzy wyraźne indeksy i zaznacza pozycje 1, 2, 4, 5 jako nierozstrzygnięte. Porównaj, co rzeczywiście zawierają oba przedstawienia. Ułóż dwa pełne rzędy o indeksach od 0 do 6, które są zgodne z trzema znanymi wartościami, ale różnią się na brakujących pozycjach. Czy V rozstrzyga, który z nich występował? Zaproponuj zapis dostępny tekstowo, w którym wizualne powielenie nie zostanie pomylone z dodatkowymi odczytami.

### E. Dodatkowe założenie o pełnym wzorze

Rząd długości dziewięć ma alfabet {A,B,C}. Maska M pokazuje indeksy {0,3,6}: A, A, A. Rozpatrz dwie hipotezy: H1 pełny rząd ma na każdym indeksie wartość A; H2 jest dokładnym powtórzeniem bloku A B C. Obie są zgodne z M. Dodatkowa maska J pokazuje 1→B i 4→B. Wskaż, która z dwóch hipotez odpada. Czy odrzucenie H1 dowodzi pełnej prawdziwości H2 bez ograniczenia zbioru dopuszczalnych rzędów? Przygotuj trzeci rząd zgodny z wszystkimi pięcioma ujawnionymi pozycjami, ale różny od H2. 

### F. Raport bez dopisywania brakujących pól

Pełna plansza w archiwum ma osiem pól. Zachowano kartę A z indeksami {0,2,4,6} oraz odpowiednio znakami X,O,X,O. Karta B ma indeksy {1,3,5,7} oraz wartości O,X,O,X, ale identyfikator oryginalnej planszy jest nieczytelny. Projektant łączy obie listy i przedstawia pełny rząd jako pewny. Ułóż scaloną tabelę warunkowo przy założeniu, że identyfikator obu kart jest ten sam. Następnie zapisz odrębny raport bez tego założenia. Wyjaśnij różnicę pomiędzy zgodnością zakresu indeksów i potwierdzoną tożsamością pełnego rzędu.

## Źródła i materiały uzupełniające

- [MIT OpenCourseWare: Lecture 16, Sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/), Alan V. Oppenheim, EN, koncepcja odmiennych przebiegów o tych samych odczytach.
- [Stanford: Sampling and Interpolation, rozdział 5](https://see.stanford.edu/materials/lsoftaee261/book-fall-07.pdf), EN, edukacja matematyczna, nie instrukcje zastosowań klinicznych.
- [Demonstration 1: Sampling](https://www.youtube.com/watch?v=zBJMh-m9b1E), MIT OpenCourseWare, USA, Alan V. Oppenheim, EN, 06.12.2011, opis licencji CC BY-NC-SA.
- [Demonstration 2: Sampling](https://www.youtube.com/watch?v=OQNR099y8mM), ten sam autor i uczelnia, EN, 06.12.2011, publiczna metadana licencji CC BY-NC-SA.
- [Muestreo y Reconstruccion](https://www.youtube.com/watch?v=nSGQ8fJjJUw), José Javier López Monfort, Universitat Politècnica de València, Hiszpania, ES, 11.12.2015. Teoretyczny opis próbkowania w innym kontekście technicznym, licencja niepotwierdzona.

Zweryfikowano publiczne opisy i daty 27.12.2026; nie odtwarzano nagrań, nie pobierano ani nie kopiowano muzyki, dźwięku, obrazów lub transkryptów. Materiały są odsyłaczami do nauki ogólnej teorii reprezentacji, nie instrukcjami badania. Ćwiczenie wymaga niezależnego przeglądu przed włączeniem do kursu.
