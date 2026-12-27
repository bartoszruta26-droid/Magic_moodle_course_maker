# 10.1. Biofizyka i bioelektryczność organizmu — pomiary, jednostki i interpretacja sygnałów

Czteroletni kurs naturopatii. **Materiał dydaktyczny do recenzji biofizyka i specjalisty elektrofizjologii.** Ćwiczenia wyłącznie na papierze i fikcyjnych tablicach danych. Nie podłącza się urządzeń elektrycznych do człowieka, nie wykonuje elektrostymulacji ani nie konstruuje aparatury klinicznej. Nie rozpoznaje się chorób z sygnałów szkoleniowych.

## 1. Cele

Uczestnik potrafi rozróżnić napięcie, natężenie, rezystancję, częstotliwość i amplitudę, wyjaśnić fizyczne podstawy potencjału błonowego i sygnalizacji nerwowo-mięśniowej. Rozumie różnicę między rejestracją sygnału i oddziaływaniem prądem, potrafi czytać informację o jednostkach i próbkowaniu oraz rozpoznawać potencjalny artefakt. Odróżnia dane pomiarowe od hipotezy klinicznej i nie uznaje niezweryfikowanej metody „bioenergetycznej” za diagnostykę.

## 2. Podstawowe pojęcia fizyczne

Różnica potencjałów elektrycznych jest wyrażana w woltach (V), natężenie prądu w amperach (A), rezystancja w omach (Ω). W prostym elemencie omowym zależność U = I × R pozwala obliczyć jedną z wielkości, jeżeli znamy dwie pozostałe [1]. Tkanki biologiczne nie są jednolitym prostym rezystorem: ich właściwości zależą między innymi od budowy, zawartości wody, ruchu jonów, warunków i częstotliwości. W pracy z sygnałem nie utożsamiamy wartości napięcia, natężenia i energii.

Przykładowe rachunki dotyczą fikcyjnych wartości w danych, a nie eksperymentu na człowieku:

1. 2 V = 2000 mV.
2. 0,25 mV = 250 µV.
3. W abstrakcyjnym modelu omowym U = 3 V, I = 0,002 A. R = 3/0,002 = 1500 Ω. Nie jest to model bezpieczeństwa urządzenia medycznego.
4. Czas między dwoma znacznikami w symulowanym sygnale wynosi 0,25 s. Częstotliwość regularnego powtarzania takiego zdarzenia to 1/0,25 = 4 Hz.
5. W zapisie szkoleniowym próbkowanie wynosi 100 próbek/s. W 2 sekundach przy pełnym zapisie powstaje 200 próbek, jeśli przyjęto przedział półotwarty [0,2 s).

Prowadzący podpisuje tablicę jednostek i prosi studentów o wzajemną kontrolę zmian jednostki. Nie dobieramy parametrów sprzętu ani prądu działającego na tkanki.

## 3. Potencjał błonowy i pobudliwość

Błona komórkowa wraz z kanałami jonowymi i transportem aktywnym umożliwia utrzymywanie różnic stężeń jonów między wnętrzem a otoczeniem komórki. Potencjał spoczynkowy jest skutkiem tych właściwości i dynamicznych procesów, a nie brakiem jakiejkolwiek aktywności elektrycznej. W komórkach pobudliwych zmiany przepuszczalności błony przyczyniają się do zmian potencjału. Przebieg potencjału czynnościowego zależy od rodzaju komórki i mechanizmu pobudliwości [2].

W neuronie potencjał czynnościowy umożliwia przekazywanie informacji wzdłuż włókna, a w mięśniu proces pobudzenia wiąże się z mechanizmem skurczu. Ruch mechaniczny i sygnał elektryczny są powiązane, lecz nie są identycznymi wielkościami. Wzrost amplitudy sygnału rejestrowanego na powierzchni ciała nie oznacza automatycznie proporcjonalnego wzrostu siły mięśnia. W zależności od metody wpływ mogą mieć pozycja, kontakt pomiarowy, tkanki i sposób przetwarzania.

```mermaid
flowchart LR
 A["Gradienty jonowe i właściwości błony"] --> B["Potencjał błonowy"]
 B --> C["Zmiany pobudliwości i sygnał"]
 C --> D["Przekazywanie informacji lub sprzężenie ze skurczem"]
 D --> E["Obserwacja funkcji organizmu"]
```

Diagram przedstawia mechanizm ogólny. Nie zawiera zaleceń dotyczących stymulowania układu nerwowego.

## 4. Rejestracja bioelektryczna i jej granice

| Metoda | Przedmiot ogólny rejestracji | Czego sam zapis nie dowodzi |
|---|---|---|
| EKG | Aktywność elektryczna serca | Siły skurczu mięśnia sercowego ani braku wszystkich chorób serca. |
| EEG | Sygnały elektryczne związane z aktywnością mózgu | Treści myśli lub rozpoznania wszystkich chorób neurologicznych. |
| EMG | Sygnały związane z aktywnością jednostek motorycznych | Dokładnej wartości siły mięśni bez odrębnej metody. |
| Czujnik aktywności ruchowej | Ruch lub przyspieszenie zależnie od typu | Bezpośredniego zapisu aktywności neuronów. |

AHA opisuje EKG jako badanie rejestrujące aktywność elektryczną serca, nie zabieg wprowadzający prąd do ciała [3]. Wyroby medyczne, procedury i ich interpretacja mają własne wymagania bezpieczeństwa. Ćwiczenie biofizyczne nie uprawnia do podłączania własnego układu pomiarowego do osoby ani do diagnozy. Dla osoby z ciężkim bólem w klatce piersiowej, dusznością czy utratą świadomości należy wezwać pilną pomoc; nie czeka się na próbę uzyskania wykresu amatorskim urządzeniem.

## 5. Próbkowanie i artefakty

Sygnał cyfrowy jest ciągiem próbek określonej wielkości wraz z informacją o czasie, jednostce i warunkach rejestracji. Próbkowanie wyznacza odstęp czasu pomiędzy odczytami; amplituda opisuje wartość sygnału, nie tempo pobierania próbek. Zmiana sposobu filtrowania może zmienić wygląd wykresu. Takie wygładzenie nie jest samo w sobie dowodem poprawy funkcji organizmu.

Przykładowa fikcyjna tabela sześciu próbek:

| Czas (s) | Wartość umowna | Adnotacja do ćwiczenia |
|---:|---:|---|
| 0,00 | 1 | początek |
| 0,10 | 2 | |
| 0,20 | 2 | |
| 0,30 | 9 | w scenariuszu poruszono czujnikiem |
| 0,40 | 2 | |
| 0,50 | 1 | koniec |

Wartość 9 jest potencjalnym artefaktem w kontekście scenariusza. Bez adnotacji nie można rozstrzygnąć jej przyczyny na podstawie samego wyglądu. Średnia sześciu próbek wynosi 17/6 ≈ 2,83; bez próbki podejrzanej średnia pięciu wynosi 8/5 = 1,6. To pokazuje wpływ pojedynczej obserwacji na statystykę, a nie upoważnia do usuwania rzeczywistych nieprawidłowości. Oryginał należy zachować i dokumentować powód każdego przetwarzania. PhysioNet w opisie bazy szumów EKG wskazuje różne rodzaje artefaktów, w tym przemieszczanie elektrod [4]; w tym ćwiczeniu nie używamy zapisów ludzi z tej bazy.

## 6. Trzy pracownie

**A. Jednostki:** wykonaj pięć rachunków z sekcji 2, podaj jednostki końcowe i potwierdź je z drugą osobą. Nie stosuj modelu rezystora jako normy bezpieczeństwa klinicznego.

**B. Integracja sygnału:** korzystając z tabeli sześciu próbek, opisz potencjalne zakłócenie i policz średnie. Odnotuj, dlaczego wersja przetworzona i oryginał nie są wymienne.

**C. Komunikacja:** fikcyjny klient przynosi raport urządzenia oferującego rozpoznanie wszystkich chorób z „częstotliwości narządów”. Zapytaj o metodę, jednostki, populację walidacji, niezależne dowody i ograniczenia. Nie potwierdzaj diagnoz ani nie polecaj porzucenia leczenia. Wskaż właściwą konsultację.

## 7. Sześć sytuacji i klucz

1. Ktoś utożsamia napięcie z natężeniem: wyjaśnij różne jednostki i fizyczne znaczenie.
2. Osoba nazywa wysoką amplitudę EMG dowodem większej siły: wskaż konieczność odrębnego pomiaru siły i kontekstu.
3. Wykres zmienia się po filtrowaniu: zachowaj oryginał, opisz przetwarzanie, nie wnioskuj o zdrowiu.
4. Pojawia się pojedynczy odstający punkt: oceń jakość i okoliczności; nie usuwaj wartości w ciemno.
5. Niesprawdzone urządzenie daje obietnicę diagnozy: zapytaj o walidację i nie stosuj zamiast opieki medycznej.
6. Ciężkie objawy wystąpiły mimo „prawidłowego” wyniku konsumenckiego: pilna pomoc według objawów.

## 8. Karta i ocena

Fikcyjny identyfikator sygnału; metoda, jednostka, czas, jakość, adnotacja; rachunek i sposób przetwarzania; ograniczenia; odbiorca informacji. Po 0–2 pkt za jednostki, rozumienie pobudliwości, odróżnienie sygnału i funkcji, dokumentowanie artefaktów, bezpieczeństwo. Minimum 8/10 bez podpinania urządzenia do człowieka lub rozpoznawania choroby z modelu szkoleniowego.

## 8.1. Pracownia D — aliasing: te same próbki mogą pochodzić z różnych funkcji

[OpenStax Physics, 13.2](https://openstax.org/books/physics/pages/13-2-wave-properties-speed-amplitude-frequency-and-period) [5] rozróżnia amplitudę, okres i częstotliwość. [NI: Acquiring an Analog Signal](https://www.ni.com/en/shop/data-acquisition/measurement-fundamentals/analog-fundamentals/acquiring-an-analog-signal--bandwidth--nyquist-sampling-theorem-.html) [6] omawia m.in. zjawisko aliasingu. Używamy tylko dwóch funkcji matematycznych o bezwymiarowej amplitudzie, nie rzeczywistego sygnału biologicznego ani urządzenia pomiarowego. Nie ustalamy warunków rejestracji sygnałów klinicznych i nie przenosimy częstotliwości z modelu na dobór aparatury lub stymulacji.

Model A: y = cos(2πt), częstotliwość 1 Hz. Model B: y = cos(6πt), częstotliwość 3 Hz. Oba mają amplitudę 1. Dla modelu z czterema próbkami w sekundzie i przedziałem [0,1 s) uzyskamy następujące wartości (z dokładnością rachunkową):

| Czas [s] | Model A | Model B |
|---:|---:|---:|
| 0 | 1 | 1 |
| 0,25 | 0 | 0 |
| 0,50 | −1 | −1 |
| 0,75 | 0 | 0 |

Porównaj kształty krzywych opisanych wzorami z czterema punktami. Punktowy zapis jest identyczny, mimo różnej liczby cykli. To przykład aliasingu: nie można rozstrzygnąć, która z tych dwóch funkcji była źródłem czterech próbek. W kolejnym modelu z szesnastoma punktami w sekundzie już dla t = 1/16 s wartości różnią się: A = cos(π/8) ≈ 0,924, B = cos(3π/8) ≈ 0,383. Nie wynika z tego uniwersalny sposób próbkowania sygnału biologicznego, którego skład i wymagania jakościowe należy rozpatrywać w odpowiednim środowisku przez kompetentnych specjalistów.

## 8.2. Pracownia E — odczyt wykresu bez przypisywania efektu biologicznego

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| BF1 | Cztery punkty obu modeli utożsamiono z identycznym przebiegiem ciągłym. | Rozróżnić funkcję i jej próbkowanie. |
| BF2 | Dla funkcji o argumentach 6πt wskazano sześć cykli w sekundzie. | Porównać z postacią 2πft: f = 3 Hz. |
| BF3 | Wysokość amplitudy utożsamiono z liczbą cykli. | Obie krzywe mają amplitudę 1 i inne częstotliwości. |
| BF4 | Punkty z umownego sygnału nazwano dowodem zapisania czynności mózgu. | Brak danych biologicznych, funkcje są matematyczne. |
| BF5 | Gęstsze próbkowanie potraktowano jako poprawę zdrowia. | To zmiana sposobu przedstawienia sygnału, nie dowód zdrowotny. |
| BF6 | Wykres ma w opinii ucznia zastąpić ocenę ciężkich objawów. | W realnym zagrożeniu właściwa pilna pomoc, bez oczekiwania na pomiar. |

Zespoły odczytują tabelę, sprawdzają rachunki i formułują podpis wykresu wyjaśniający źródło danych i granice modelu. Nie wybierają parametrów wyrobu medycznego ani nie analizują sygnałów pacjenta.

[H5P — aliasing w modelu matematycznym](h5p/10_01_aliasing_model_matematyczny.h5p): klikalna infografika, cztery wybierane stany wykresu, autorski GIF 4 klatki/3,2 s bez zapętlenia pokazujący dwie funkcje kosinus i ich próbki, trzy pytania decyzyjne z objaśnieniami. Alternatywa tekstowa: wzory, tabela i opis. Nie jest to sygnał biologiczny ani norma urządzenia. Pakiet content-only wymaga bibliotek z manifestu; jeszcze nie wykonano importu, testu odtwarzania i dostępności Moodle.

## 8.3. Pracownia F — amplituda względem poziomu odniesienia

[OpenStax: University Physics, 15.1 Simple Harmonic Motion](https://openstax.org/books/university-physics-volume-1/pages/15-1-simple-harmonic-motion) [7] przedstawia amplitudę drgań jako maksymalne wychylenie względem położenia równowagi w modelu. Ta definicja pomaga rozróżnić przesunięcie poziomu odniesienia i zmianę amplitudy. Analizujemy abstrakcyjne funkcje matematyczne, nie sygnały fizjologiczne, nie definiujemy standardu pomiaru EKG, EEG ani EMG.

Trzy umowne wykresy opisano wzorami A: y = 2cos(2πt), B: y = 5+2cos(2πt), C: y = 5+3cos(2πt). Oś pionowa jest bezwymiarowa. B różni się od A stałym przesunięciem o 5 jednostek modelowych; C ma w porównaniu z B większą amplitudę. Częstotliwość wszystkich funkcji nadal wynosi 1 Hz.

| Model | Minimum | Maksimum | Środek zakresu | Amplituda | Rozstęp |
|---|---:|---:|---:|---:|---:|
| A | −2 | 2 | 0 | 2 | 4 |
| B | 3 | 7 | 5 | 2 | 4 |
| C | 2 | 8 | 5 | 3 | 6 |

Krok 1: oblicz dla każdego modelu środek zakresu jako (min+max)/2 i amplitudę jako (max−min)/2. Działa to dla podanych funkcji symetrycznych przy znanych ekstremach; w dowolnym sygnale i przy niepełnym próbkowaniu te rachunki nie muszą odtwarzać rzeczywistej wartości odniesienia i amplitudy. Krok 2: opisuj różnice bez wyciągania wniosku o przyczynie biologicznej. Krok 3: zapisz tytuł wykresu mówiący, że przedstawia funkcje matematyczne. W szczególności nie utożsamiaj przesunięcia poziomu wykresu z poprawą zdrowia.

## 8.4. Pracownia G — kontrola jednostek i podpisów

[BIPM: SI prefixes](https://www.bipm.org/en/measurement-units/si-prefixes/) [8] zawiera symbole przedrostków układu SI i odpowiadające im mnożniki. W zadaniu porównujemy wyłącznie fikcyjne etykiety liczbowe bez projektowania urządzeń. 0,003 V = 3 mV; 0,003 mV = 3 µV. Wartości zapisane tą samą liczbą, lecz odmienną jednostką, mogą różnić się o czynnik 1000. Nie są to dopuszczalne napięcia ani normy bezpieczeństwa.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| BF7 | Przesunięcie poziomu odniesienia nazwano zwiększeniem amplitudy. | Porównaj A i B, które mają ten sam rozstęp. |
| BF8 | Najwyższą wartość modelu B uznano za amplitudę. | Amplituda względem poziomu 5 wynosi 2, nie 7. |
| BF9 | Model C ma większą amplitudę, więc według ucznia ma większą częstotliwość. | Oddziel rozstęp i liczbę cykli. |
| BF10 | Zapis 0,003 mV zinterpretowano jako 3 mV. | Popraw konwersję na 3 µV. |
| BF11 | W niepełnym zestawie próbek stwierdzono poznanie rzeczywistych ekstremów. | Oznacz granicę danych, nie utożsamiaj ich z całym przebiegiem. |
| BF12 | Modelowe wartości opisano jako wynik badania pacjenta. | Oznacz fikcyjny charakter danych; nie formułuj rozpoznania. |

Przygotuj podpis dwóch wykresów, trzy obliczenia środka zakresu, trzy rozstępy i dwa przeliczenia jednostek. Drugi czytelnik sprawdza poprawność rachunków i to, czy wyrażono ograniczenia modelu. Zachowany animowany H5P dotyczy aliasingu; niniejsze ćwiczenia są odrębne. Nie podłączamy aparatury do ludzi i nie stosujemy modelowych wielkości jako parametrów klinicznych.

## 8.5. Pracownia H — faza i przesunięcie w czasie

W [OpenStax University Physics 15.1](https://openstax.org/books/university-physics-volume-1/pages/15-1-simple-harmonic-motion) [7] przedstawiono model drgań opisany funkcją harmoniczną; sinus i kosinus są powiązane przesunięciem fazowym. Praca na abstrakcyjnych funkcjach pozwala uniknąć mylenia fazy, częstotliwości i amplitudy. Rozpatrujemy wielkości bezwymiarowe, a nie odczyty z organizmu lub aparatury. Nie projektujemy obwodów, nie dobieramy parametrów stymulacji i nie wnioskujemy o stanie człowieka.

Narysuj oś czasu dla jednego modelowego okresu, od 0 do 1 s. Funkcja P(t) = cos(2πt), Q(t) = cos(2πt − π/2) ma to samo tempo powtarzania i tę samą amplitudę. Ponieważ Q(t) = P(t − 0,25), druga funkcja jest przesunięta o ćwierć okresu w prawo. Nie stanowi to modelu opóźnienia przewodnictwa nerwowego. Trzecia funkcja R(t) = cos(4πt) ma okres 0,5 s; nie jest jedynie przesuniętą w fazie wersją P. Wartości dla czterech wybranych czasów są następujące:

| t [s] | P | Q | R |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 0,25 | 0 | 1 | −1 |
| 0,50 | −1 | 0 | 1 |
| 0,75 | 0 | −1 | −1 |

Pokaż na rysunku maksimum P w t = 0 i maksimum Q w t = 0,25 s. Podpisz, że przesunięcie określono dla dwóch znanych funkcji, nie dla pomiaru o nieznanej jakości. Cztery wartości nie wyznaczają jednoznacznie przebiegu ciągłego, co omówiono w pracowni D. Jeżeli nie ma wspólnej osi czasu albo punktu odniesienia, nie wolno wyprowadzać z różnic położenia pojedynczych punktów pewnej informacji o przesunięciu fazowym.

## 8.6. Pracownia I — średnia arytmetyczna i średnia kwadratowa

W [OpenStax College Physics, 20.5](https://openstax.org/books/college-physics-2e/pages/20-5-alternating-current-versus-direct-current) [9] wyjaśniono ogólny sposób wyznaczania RMS przez uśrednianie kwadratów i pierwiastkowanie. Wykorzystujemy wyłącznie tę definicję matematyczną dla skończonych ciągów liczb. W naszym zadaniu nie ma prądu, napięcia, mocy, obwodu ani osoby badanej. Nie stosujemy poznanych wartości jako parametrów medycznych. Dodatkowy odsyłacz do polskojęzycznej wersji podręcznika [10] służy wyjaśnieniu pojęcia wartości skutecznej w fizyce, nie instrukcji eksperymentu.

Rozpatrz trzy umowne ciągi po cztery liczby. RMS obliczamy jako pierwiastek z sumy kwadratów podzielonej przez liczbę elementów. Wszystkie wartości mają tę samą umowną jednostkę.

| Ciąg | Liczby | Średnia arytmetyczna | Średnia kwadratów | RMS |
|---|---|---:|---:|---:|
| X | −2, 2, −2, 2 | 0 | 4 | 2 |
| Y | 0, 0, 0, 0 | 0 | 0 | 0 |
| Z | 1, 3, 1, 3 | 2 | 5 | √5 ≈ 2,236 |

Zestaw X i Y ma równą średnią, lecz różną średnią kwadratową. Wynik RMS uwzględnia wartości niezależnie od ich znaku, ale nie opisuje samodzielnie uporządkowania kolejnych punktów, ich kontekstu ani częstotliwości. Zapis Z nie jest jedynie odchyleniem względem zera. W żadnym z tych przypadków jedna statystyka nie pozwala wnioskować o zdrowiu.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| BF13 | P i Q uznano za funkcje o różnej częstotliwości. | Obie mają okres 1 s, różnią się fazą względem wspólnego czasu. |
| BF14 | R potraktowano jako wyłącznie przesuniętą wersję P. | R ma inny okres. |
| BF15 | Równa średnia X i Y ma świadczyć o identycznych ciągach. | Porównaj liczby i RMS. |
| BF16 | RMS ciągu Z utożsamiono z jego średnią. | √5 nie jest równe 2. |
| BF17 | Statystyka zastępuje znajomość chronologii danych. | Statystyka samego zbioru nie koduje kolejności. |
| BF18 | Wynik z fikcyjnego ciągu nazwano wynikiem badania. | Oznaczyć model jako umowny, bez interpretacji klinicznej. |

Uczestnik przygotowuje trzy obliczenia RMS i jedno uzasadnienie różnicy fazy. Druga osoba sprawdza rachunki, oznaczenia oraz zakres wniosku. Przyczyny różnic w rzeczywistych sygnałach biologicznych nie są rozpoznawane podczas tego kursowego ćwiczenia.

## 8.7. Pracownia J — zaokrąglenie a rozdzielczość i niepewność

[OpenStax University Physics 1.6](https://openstax.org/books/university-physics-volume-1/pages/1-6-significant-figures) [11] rozróżnia dokładność, precyzję i zapis cyfr znaczących. [NIST: Measurement Uncertainty](https://www.nist.gov/glossary-term/39291) [12] opisuje niepewność jako pojęcie obejmujące różnorodne składowe, a nie tylko liczbę cyfr w wyniku. W tym ćwiczeniu nie wykonujemy pomiaru: liczby są dokładnymi wartościami matematycznymi, które uczniowie przedstawiają w dwóch formatach.

| Wartość umowna | Do jednego miejsca po przecinku | Do dwóch miejsc po przecinku |
|---:|---:|---:|
| 2,41 | 2,4 | 2,41 |
| 2,44 | 2,4 | 2,44 |
| 2,46 | 2,5 | 2,46 |
| 2,49 | 2,5 | 2,49 |

Reguła: zaokrąglamy dodatnie liczby do najbliższej dziesiątej albo setnej, unikając przypadku dokładnie pośrodku. Pierwsze dwie wartości po zaokrągleniu do dziesiątych wyglądają identycznie, choć ich różnica przed zaokrągleniem wynosi 0,03. Dwie środkowe różnią się pierwotnie o 0,02, a w krótszym zapisie o 0,1. To rezultat formatu liczbowego, nie powiększenie fizycznego zjawiska. Zachowaj pierwotne dane i wyraźnie oznacz regułę prezentacji.

Druga karta ma trzy wyniki umownego procesu: 4,21; 4,22; 4,23. Ich średnia wynosi 4,22. Fikcyjna wartość odniesienia to jednak 4,00. Różnica średniej i odniesienia wynosi 0,22, mimo że wyniki są blisko siebie. Przykład obrazuje, czemu powtarzalność nie gwarantuje zgodności z odniesieniem. Nie oszacowano całkowitej niepewności, nie określono właściwości przyrządu i nie ustawiamy rzeczywistych urządzeń.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| BF19 | Równy zapis do dziesiątych uznano za identyczność wartości. | Porównaj liczby przed zaokrągleniem. |
| BF20 | Różnicę 0,1 uznano za różnicę źródłową. | Zapisz 0,02 dla 2,44 i 2,46. |
| BF21 | Bliskie wyniki uznano za zgodność z odniesieniem. | Porównaj średnią 4,22 z 4,00. |
| BF22 | Więcej cyfr nazwano poprawą jakości pomiaru. | Rozdziel format od sprawdzonej jakości pomiaru. |
| BF23 | Zaokrąglenie nazwano pełnym oszacowaniem niepewności. | Zaznacz brak pozostałych składowych i danych. |
| BF24 | Fikcyjny przykład ma dowodzić działania urządzenia medycznego. | Nie wykonano pomiaru ani walidacji klinicznej. |

Prowadzący sprawdza rachunki, rozróżnienie formatu i pomiaru oraz uczciwy podpis danych. Wszystkie liczby są wyłącznie dydaktyczne. Wniosek nie dotyczy diagnostyki, parametrów stymulacji ani bezpieczeństwa aparatury podłączanej do człowieka.

## 9. Źródła

1. OpenStax. University Physics Vol. 2. Ohm's Law. https://openstax.org/books/university-physics-volume-2/pages/9-4-ohms-law
2. OpenStax. Anatomy and Physiology. The Action Potential. https://openstax.org/books/anatomy-and-physiology/pages/12-4-the-action-potential
3. American Heart Association. Electrocardiogram. https://www.heart.org/en/health-topics/heart-attack/diagnosing-a-heart-attack/electrocardiogram
4. PhysioNet. MIT-BIH Noise Stress Test Database. https://physionet.org/content/nstdb/1.0.0/

5. OpenStax. [Physics 13.2: Wave properties](https://openstax.org/books/physics/pages/13-2-wave-properties-speed-amplitude-frequency-and-period), EN.
6. NI. [Acquiring an Analog Signal: Bandwidth, Nyquist Sampling Theorem, and Aliasing](https://www.ni.com/en/shop/data-acquisition/measurement-fundamentals/analog-fundamentals/acquiring-an-analog-signal--bandwidth--nyquist-sampling-theorem-.html), EN; materiał techniczny o zjawisku matematycznym, nie o aparaturze medycznej.

7. OpenStax. [University Physics Volume 1: Simple Harmonic Motion](https://openstax.org/books/university-physics-volume-1/pages/15-1-simple-harmonic-motion), EN.
8. BIPM. [SI prefixes](https://www.bipm.org/en/measurement-units/si-prefixes/), EN.

9. OpenStax. [College Physics 2e, 20.5](https://openstax.org/books/college-physics-2e/pages/20-5-alternating-current-versus-direct-current), definicja RMS, EN.
10. OpenStax. [Fizyka dla szkół wyższych. Tom 2, 15.2](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-2/pages/15-2-proste-obwody-pradu-zmiennego), pojęcie wartości skutecznej, PL; oba źródła odczytano 27.12.2026. Wyłącznie odsyłacze, nie instrukcja obwodu.

11. OpenStax. [University Physics Volume 1, 1.6 Significant Figures](https://openstax.org/books/university-physics-volume-1/pages/1-6-significant-figures), EN.
12. NIST. [Measurement Uncertainty](https://www.nist.gov/glossary-term/39291), EN. Oba odsyłacze odczytano 27.12.2026.

Dostęp 24.12.2026; nowe odsyłacze odczytano 27.12.2026. Recenzja specjalistyczna i próba importu Moodle pozostają konieczne.
