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

## 9. Źródła

1. OpenStax. University Physics Vol. 2. Ohm's Law. https://openstax.org/books/university-physics-volume-2/pages/9-4-ohms-law
2. OpenStax. Anatomy and Physiology. The Action Potential. https://openstax.org/books/anatomy-and-physiology/pages/12-4-the-action-potential
3. American Heart Association. Electrocardiogram. https://www.heart.org/en/health-topics/heart-attack/diagnosing-a-heart-attack/electrocardiogram
4. PhysioNet. MIT-BIH Noise Stress Test Database. https://physionet.org/content/nstdb/1.0.0/

Dostęp 24.12.2026. Recenzja specjalistyczna i próba importu Moodle pozostają konieczne.

## 10. 🧭 Rozszerzenie: od różnicy potencjałów do wiarygodnego opisu wykresu

**Cel praktyczny:** uczestnik potrafi odtworzyć z papierowych danych wartość względną sygnału, odróżnić przesunięcie poziomu odniesienia od zmiany amplitudy, rozpoznać brak wspólnego początku czasu i przygotować uczciwą notatkę o ograniczeniach porównania. Czas: 90–110 minut (30 minut teorii, 40 minut pracy z kartami, 30 minut zadań i analizy źródeł).

**Materiały:** kartka w kratkę, dwie kartki reprezentujące różne opisy danych, linijka, ołówek i kalkulator. Wszystkie wartości, jednostki umowne i wykresy w tym rozszerzeniu są fikcyjne. Nie stosujemy elektrod, baterii, przewodów, generatorów, bodźców, aparatury do pomiarów biologicznych ani procedur na uczestnikach. Nie jest to ćwiczenie w konstruowaniu, sprawdzaniu lub dobieraniu parametrów urządzeń medycznych.

### 10.1. Różnica potencjałów i punkt odniesienia

Potencjały elektryczne można porównywać dopiero po ustaleniu, co oznacza przyjęty punkt odniesienia. Napięcie między dwoma punktami jest różnicą ich potencjałów, a jego znak zależy od kolejności odejmowania i przyjętej konwencji znaków [5]. Jeżeli obu wartościom potencjału w modelu przypiszemy tę samą stałą zmianę liczbową, wspólne przesunięcie nie zmienia ich różnicy. Jeśli zmienimy kolejność punktów, znak różnicy zmienia się, chociaż jej wartość bezwzględna pozostaje taka sama.

Przykład bez aparatury: modelujemy hipotetyczne punkty A i B jako dwie etykiety liczbowe na papierze. Odczyty mają jednostkę umowną j. Dla A zapisano 7 j względem R, dla B 3 j względem tego samego R. Różnica A minus B wynosi 4 j. Gdy w nowym układzie opisu zapisano A jako 17 j i B jako 13 j, ich różnica nadal wynosi 4 j. Ten rachunek modeluje zmianę wspólnego odniesienia, nie zmianę stanu organizmu.

W biofizyce często pojawia się potencjał błonowy, definiowany w przyjętej konwencji jako potencjał po stronie wewnętrznej minus potencjał po stronie zewnętrznej błony. To wyspecyfikowana różnica, a nie ogólny pomiar „energii człowieka”. Sytuacje, w których wykres ma znak ujemny, nie powinny być interpretowane jako stan z definicji szkodliwy czy nieprawidłowy. W praktyce klinicznej sposób odniesienia ma znaczenie dla odczytu dokumentacji. W ćwiczeniu nie odtwarzamy jednak pomiarów żadnej struktury biologicznej.

### 10.2. Mechanizm biologiczny a zarejestrowany sygnał

Błona komórkowa utrzymuje odmienną organizację środowiska wewnętrznego i zewnętrznego. Jony mogą przemieszczać się zgodnie z działaniem gradientów oraz dostępnością dróg transportu. Różnice potencjałów wynikają ze współdziałania szeregu procesów, a nie z istnienia jednego abstrakcyjnego zasobu energii. W spoczynku nadal zachodzą procesy transportowe; określenie „spoczynkowy” oznacza w tym kontekście pewien stan czynnościowy, nie całkowity bezruch wszystkich składników.

Materiał OpenStax [6] przedstawia zmiany przepuszczalności błony oraz rolę kanałów w przekazywaniu informacji w układzie nerwowym. Dla pojedynczego modelowego neuronu potencjał czynnościowy ma charakter inny niż lokalne, stopniowane zmiany potencjału. Nie wolno przekładać tego na prostą interpretację, że zwiększenie amplitudy zagregowanego sygnału powierzchniowego jest proporcjonalnym wzrostem aktywności wszystkich komórek, siły mięśni, sprawności narządu czy stanu zdrowia.

Możliwa jest sytuacja, w której dwa wykresy przedstawiają ten sam rodzaj zjawiska, ale różnią się źródłem sygnału, otoczeniem, sposobem odniesienia albo przetwarzania. Możliwa jest również sytuacja odwrotna: dwa podobne wykresy powstały w różnych warunkach i nie reprezentują tego samego mechanizmu. Podobieństwo obrazu nie jest niezależnym dowodem równoważności biologicznej.

### 10.3. Wielkość bezwzględna, amplituda, zakres i częstotliwość

**Poziom odniesienia** to umownie określona wartość, względem której opisujemy odchylenia sygnału. **Amplituda** regularnego, symetrycznego przebiegu jest największym odchyleniem od jego poziomu środkowego. **Zakres międzyszczytowy** jest różnicą maksimum i minimum określonego odcinka. Dla symetrycznego przebiegu, którego obydwa skrajne punkty zarejestrowano, zakres międzyszczytowy jest dwukrotnością amplitudy. Przy wykresie niesymetrycznym lub niepełnej obserwacji nie możemy bez dodatkowych założeń korzystać z tej relacji. Definicje okresu i amplitudy w modelach drgań przybliża OpenStax [7].

**Częstotliwość zdarzeń** opisuje liczbę cykli w jednostce czasu (dla przebiegu okresowego). Samo przesunięcie krzywej do góry nie musi zmieniać okresu ani liczby cykli. **Częstotliwość próbkowania** to częstotliwość uzyskiwania kolejnych odczytów, nie częstotliwość zjawiska. Jeśli zapis obejmuje tylko fragment cyklu, nie wolno oznaczać nieobserwowanego okresu jako zera; należy wskazać powód braku wyniku.

Wykresy sporządzone z tymi samymi danymi mogą wyglądać inaczej, gdy zmienił się zakres osi, powiększenie, jednostka, kierunek osi lub interpolacja graficzna. Porównanie obrazu powinno więc obejmować legendę, opis osi i sposób pozyskania danych. NIST [8] wskazuje, że wartość pomiaru wymaga określenia wielkości mierzonej oraz odpowiedniego odniesienia, a ocena wyniku wiąże się z niepewnością. Samo pokazanie wartości z dwiema cyframi po przecinku nie zapewnia takiej dokładności pomiaru.

## 11. 🧪 Pracownia IV: porównaj dwa przebiegi papierowe

Uczestnik otrzymuje poniższą fikcyjną tablicę. Są to dowolne liczby umowne, a nie sygnały EKG, EEG, EMG ani dane pochodzące z organizmu.

| Czas umowny (s) | Seria A (j) | Seria B (j) |
|---:|---:|---:|
| 0,0 | 10 | 30 |
| 0,5 | 12 | 32 |
| 1,0 | 10 | 30 |
| 1,5 | 8 | 28 |
| 2,0 | 10 | 30 |
| 2,5 | 12 | 32 |

**Krok 1 — kontrola tabeli.** Jednostka pozioma jest określona, zapis zawiera sześć odczytów na każdą serię. Różnica czasu pomiędzy kolejnymi punktami to 0,5 s. Czas pomiędzy pierwszym i ostatnim wierszem wynosi 2,5 s, a nie 3 s. To ważne rozróżnienie między liczbą próbek a liczbą odstępów pomiędzy nimi.

**Krok 2 — zakres odnotowanych wartości.** W A maksimum 12 j, minimum 8 j, rozstęp 4 j. W B maksimum 32 j, minimum 28 j, rozstęp 4 j. Obliczone wartości środkowe skrajnych punktów wynoszą odpowiednio 10 j i 30 j. W modelu, w którym odczyty są skrajnymi punktami przebiegu symetrycznego, odpowiada to amplitudzie 2 j. Bez tego założenia mówimy ostrożnie jedynie o rozstępie dostępnych próbek.

**Krok 3 — różnica między seriami.** B minus A daje 20 j w każdym dostępnym wierszu. Na papierze jest to zgodne ze stałym przesunięciem liczbowym. Nie wiadomo jednak, czy przyczyną jest zmienione odniesienie, inny sposób raportowania lub inna właściwość sygnału. Sama stała różnica nie rozstrzyga przyczyny. Zgaś hipotetyczny wniosek „B jest silniejsza biologicznie” i zastąp go opisem tego, co odczytano.

**Krok 4 — okres.** W tabeli wzorzec wartości A powtarza się po 2 s, podobnie w B. Jest to obserwacja zgodności punktów z założonym modelem okresowym; czas i kształt pomiędzy próbkami nie zostały przedstawione. W przeciwieństwie do ruchu harmonicznego o znanej funkcji, same punkty nie dowodzą kompletnego przebiegu ciągłego.

### 11.1. Pracownia V: dwa początki czasu

W kolejnym fikcyjnym zestawie kanał X zawiera znaczniki czasu 0, 1, 2 s, a zaobserwowane wydarzenie zapisano przy 2 s. W kanale Y znaczniki czasu również brzmią 0, 1, 2 s; wydarzenie zapisano przy 1 s. W obydwu raportach nie podano daty, wspólnego zdarzenia początkowego ani metody synchronizacji.

Autor sprawozdania chce napisać „Y wystąpiło o sekundę wcześniej niż X”. Czy jest to uzasadnione? Nie, jeśli najpierw nie potwierdzono, że zera czasowe obu zapisów są wspólne. Jeśli źródło dokumentacji potwierdzi wspólny początek oraz wymaganą jakość znaczników, różnica odczytanych chwil wyniesie jedną sekundę w podanym modelu. Bez takiego potwierdzenia należy podać osobno chwile względem różnych zegarów oraz brak możliwości ustalenia kolejności bezwzględnej. Nie instruujemy synchronizacji ani kalibracji rzeczywistej aparatury.

## 12. 🗺️ Diagram rzetelnej analizy

```mermaid
flowchart TD
    A["Papierowy zbiór fikcyjnych danych"] --> B["Sprawdź jednostkę i punkt odniesienia"]
    B --> C["Sprawdź czas, warunki i kompletność"]
    C --> D{"Czy porównanie jest uzasadnione?"}
    D -->|Tak w modelu| E["Oblicz wskazaną wielkość"]
    D -->|Brak informacji| F["Zapisz ograniczenie porównania"]
    E --> G["Oddziel rachunek od wyjaśnienia biologicznego"]
    F --> G
    G --> H["Notatka bez diagnozy i procedury"]
```

**Tekst alternatywny:** w pierwszej kolejności sprawdzamy jednostkę i odniesienie, następnie znaczniki czasu, warunki i kompletność. Jeśli porównanie jest zasadne w modelu, obliczamy określoną miarę; jeśli nie, opisujemy brak. W obu przypadkach odróżniamy wynik rachunku od hipotezy o biologicznym mechanizmie. Zapis końcowy nie jest diagnozą ani instrukcją procedury klinicznej.

## 13. 🛡️ Bezpieczeństwo oraz krytyka materiałów komplementarnych

Fikcyjna reklama produktu podaje, że „podwyższona częstotliwość sygnału” oznacza wzrost „energii życiowej”. W ogłoszeniu brak jednostek, definicji częstotliwości, populacji badanej, opisu metody oraz dowodu poprawy funkcji organizmu. Pochodzenie twierdzenia może być kulturowe, filozoficzne, religijne lub komercyjne, ale żadne z nich nie zastępuje walidacji pomiaru i oceny klinicznej. Współczesna bioelektryczność bada mierzalne zjawiska fizyczne; nie wynika z niej automatyczne potwierdzenie każdej praktyki nazwanej bioenergetyczną.

Dobra notatka w fikcyjnym audycie brzmi: „Nie określono mierzonej wielkości ani jednostki; przedstawione dane nie pozwalają ocenić relacji z wynikiem zdrowotnym. Potrzebne są sprawdzalne definicje, wyniki niezależnej oceny i opis ograniczeń”. Brak takiej dokumentacji nie uzasadnia stosowania produktu zamiast opieki medycznej. Nie przeprowadzamy diagnostyki z wykresu konsumenckiego ani nie formułujemy na jego podstawie zaleceń dotyczących aktualnego leczenia.

Rzeczywiste metody pomiarowe i oddziaływania terapeutyczne mają określone warunki, ryzyka, przeciwwskazania i wymagania jakościowe; nie przenosimy wartości z fikcyjnego zbioru na urządzenia medyczne. Nie oceniamy interakcji lekowych przez interpretację wykresu. W razie pojawienia się ciężkich objawów, wymienionych w części 4, priorytetem jest właściwa pilna pomoc, nie ponowny odczyt urządzenia czy próba działania metodą komplementarną.

## 14. ✍️ Praca własna oraz odpowiedzi z uzasadnieniem

1. Dwie wartości w jednostce umownej wynoszą P = 14 i Q = 9 względem wspólnego R. Oblicz P minus Q, Q minus P, a następnie obie różnice po dodaniu do P i Q po 100 j.
2. W dwóch fikcyjnych seriach zarejestrowano skrajne pary 40 i 44 oraz 70 i 74 j. Oblicz oba rozstępy i wyjaśnij, dlaczego samo porównanie maksimów nie dowodzi większej amplitudy.
3. Zarejestrowano pięć próbek w chwilach 0,0; 0,2; 0,4; 0,6 i 0,8 s. Jaki jest odstęp i czas pomiędzy pierwszą a ostatnią próbką? Dlaczego nie wynosi on jednej sekundy?
4. Dwa wykresy mają punkt charakterystyczny odpowiednio przy 3 s i 5 s; raporty wskazują różne lokalne początki, bez wspólnej referencji. Zapisz poprawny sposób opisania obu momentów, bez zakładania kolejności.
5. Materiał promocyjny głosi: „im większa amplituda sygnału, tym zdrowsza osoba”. Podaj dwa pytania weryfikujące, co znaczy amplituda oraz jaki jest dowód związku z wynikiem zdrowotnym.

### Klucz

1. P minus Q = 5 j; Q minus P = −5 j. Po wspólnej zmianie 114 minus 109 = 5 j, 109 minus 114 = −5 j. Zmiana wspólnego zera nie zmienia różnicy; odwrócenie kolejności zmienia znak.
2. Oba zakresy wynoszą 4 j. Maksima różnią się o 30 j, lecz bez informacji o odniesieniu i symetrii nie można z nich wyprowadzić większej amplitudy.
3. Odstęp wynosi 0,2 s, cztery odstępy łącznie 0,8 s. Liczba odstępów między pięcioma próbkami jest o jeden mniejsza od liczby próbek.
4. Pierwsze zdarzenie zarejestrowano 3 s po początku pierwszego raportu, drugie 5 s po początku drugiego. Bez wspólnej referencji nie można twierdzić, że pierwsze poprzedziło drugie o 2 s.
5. Jak zdefiniowano amplitudę, jej jednostkę i punkt odniesienia? Czy rzeczywiście wykazano związek tej miary ze z góry określonym, istotnym wynikiem zdrowotnym, i w jakiej populacji? Warto także zapytać o niezależną walidację, sposób badania i niepewność. Nie można z takiej reklamy wyprowadzić diagnozy.

**Kryteria samooceny (10 punktów, niezależne od części 8):** poprawne znaki i jednostki (0–2), rozróżnienie poziomu i zakresu (0–2), analiza osi czasu (0–2), ograniczenie wniosków do danych (0–2), analiza źródła i bezpieczeństwo (0–2). Pełne 2 punkty za poprawną, uzasadnioną odpowiedź, 1 za częściową, 0 za błąd lub brak odpowiedzi. Każde proponowanie rzeczywistej stymulacji lub diagnozowania z modelu wymaga korekty ćwiczenia niezależnie od punktów.

## 15. 📚 Słownik i podsumowanie

- **Punkt odniesienia:** wartość lub stan przyjęty jako podstawa opisu.
- **Różnica potencjałów:** wynik porównania dwóch potencjałów w określonym porządku.
- **Amplituda:** dla modelu symetrycznego największe odchylenie od wartości środkowej.
- **Rozstęp:** różnica największej i najmniejszej wartości z dostępnego zbioru.
- **Znacznik czasu:** zapis czasu lub chwili względem nazwanego początku lub zegara.
- **Niepewność:** ograniczenie wiedzy o mierzonej wielkości.

Porównanie sygnałów wymaga porównywalnych jednostek, odniesienia, czasu, warunków i jakości. Wykres może ulec zmianie bez zmiany właściwości biologicznej. Jednocześnie brak cechy w pojedynczej próbce nie dowodzi jej nieobecności poza badanym punktem czasu. Najważniejszym rezultatem jest rzetelna analiza danych i umiejętność powiedzenia, czego z nich nie wynika.

## 16. 🌍 Literatura uzupełniająca i materiały wielojęzyczne

5. OpenStax, [Electric Potential and Potential Difference](https://openstax.org/books/university-physics-volume-2/pages/7-2-electric-potential-and-potential-difference), podręcznik fizyki, angielski, ok. 2016, USA; rozróżnienie potencjału i różnicy potencjałów.
6. OpenStax, [The Action Potential, Anatomy and Physiology 2e](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-4-the-action-potential), angielski podręcznik anatomii i fizjologii, ok. 2022; mechanizm, nie procedura.
7. OpenStax, [Simple Harmonic Motion](https://openstax.org/books/university-physics-volume-1/pages/15-1-simple-harmonic-motion), ok. 2016, angielski podręcznik fizyki; definicje okresu i amplitudy.
8. NIST, [Measurement Uncertainty](https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty), strona instytucjonalna USA, angielski, data nieustalona; pojęcia pomiaru i niepewności.
9. Czechy, Encyklopedie fyziky, J. Reichl, [Vzorkování signálu](https://fyzika.jreichl.com/main.article/view/1356-vzorkovani-signalu), czeski artykuł edukacyjny, ok. 2012; analiza rozróżnienia próbek i przebiegu, nie instrukcja techniczna.
10. Słowacja, Uniwersytet Komeńskiego, [Pokojové membránové napätie](https://portal.fmed.uniba.sk/clanky.php?aid=163), słowacki materiał akademicki, ok. 2012; wykorzystać do porównania pojęcia potencjału błonowego, bez odtwarzania procedur.
11. Rosyjski Narodowy Badawczy Uniwersytet Medyczny im. N.I. Pirogowa, [materiał wykładowy z chemii – Мембранный потенциал](https://rsmu.ru/fileadmin/templates/DOC/Faculties/LF/chemistry/lekcii/LF_PF_SF/himiya/himiya_09.pdf#page=18), rosyjski PDF dydaktyczny, ok. 2012; stosować jedynie do analizy różnicy potencjałów i pojęć.
12. Khan Academy Polska, [Potencjał czynnościowy](https://pl.khanacademy.org/science/biology/human-biology/neuron-nervous-system/v/electrotonic-action-potential), polskojęzyczny film edukacyjny, data nieustalona, oraz [nagranie na YouTube](https://www.youtube.com/watch?v=fWytB0S-k0k), ok. 2015, polska wersja przygotowana na zlecenie CFT PAN. Porównaj zmianę potencjału lokalnego z potencjałem czynnościowym.
13. Khan Academy, USA, [Electrotonic and action potentials](https://www.youtube.com/watch?v=kY8FEq0teOs), ok. 2013, angielski film na YouTube; pierwotna wersja lekcji, nie oddzielne badanie.

Adresy i tematykę sprawdzono w wynikach wyszukiwania 25.12.2026. Data przybliżona pochodzi z metadanych. Nie znaleziono w tym przebiegu potwierdzonego odpowiedniego chińskiego ani lokalnego rosyjskiego filmu publicznego. Rosyjski materiał uczelniany uwzględniono w formie tekstowej. Materiały zewnętrzne służą wyłącznie lekturze i analizie definicji; nie pobierano nagrań, nie kopiowano grafik i nie wykonywano opisanych demonstracji.

