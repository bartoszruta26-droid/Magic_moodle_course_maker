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


## 17. 🧮 Pracownia agregacji: średnia z wartości a średnia z serii

**Rozszerzenie niezależne od wcześniejszej analizy czasu i luki w zapisie.** Uczymy się rozpoznawać jednostkę agregacji w papierowych modelach liczbowych. Wartości są wyłącznie fikcyjnymi liczbami w jednostce umownej j. Nie stanowią napięć, natężeń, odczytów narządów ani danych biologicznych. Nie podłączamy aparatury, nie dobieramy parametrów urządzeń, nie wykonujemy pomiarów, stymulacji, badań i nie diagnozujemy. Nie przedstawiamy średniej umownego sygnału jako wskaźnika zdrowia.

### 17.1. Co jest jednostką obserwacji w raporcie?

W pracy z dokumentacją biofizyczną często występują zestawienia składające się z kilku serii, okien lub niezależnie opisanych zbiorów. Sama informacja, że obliczono „średnią”, nie mówi, czy każdy zachowany punkt miał taki sam udział w wyniku, czy każdą serię potraktowano jednakowo. Te dwie reguły agregacji odpowiadają różnym pytaniom i mogą dawać różne wartości, nawet gdy dane źródłowe są identyczne.

OpenStax w rozdziale o miarach tendencji centralnej przedstawia średnią arytmetyczną jako sumę obserwacji podzieloną przez ich liczbę. Jeżeli wartość występuje wielokrotnie, można wykorzystać jej liczebność jako wagę. Dokumentacja statystyczna NIST przedstawia średnią ważoną jako iloraz sumy iloczynów wartości i wag oraz sumy wag. Są to definicje matematyczne, nie zalecenia kliniczne. Wybór wagi trzeba uzasadnić celem, a nie korzystnym wyglądem wyniku.

Jeżeli seria A ma n_A punktów i średnią m_A, a seria B ma n_B punktów i średnią m_B, to przy założeniu, że są to rozłączne, porównywalne zbiory o tej samej definicji wielkości, średnia wszystkich punktów wynosi:

**m_p = (n_A × m_A + n_B × m_B) / (n_A + n_B).**

Natomiast średnia z dwóch średnich serii, przy jednakowej wadze każdej serii, wynosi:

**m_s = (m_A + m_B) / 2.**

Drugi wzór nie jest z natury błędny. Jest jednak błędem opatrzenie m_s etykietą „średnia wszystkich obserwacji”, jeśli serie mają różne liczebności. Analogicznie m_p nie jest równą średnią serii, jeżeli jedna z nich jest znacznie liczniejsza. Liczba punktów nie określa samoistnie jakości informacji, wielkości efektu, niezależności obserwacji ani reprezentatywności. Nie używamy jej jako zastępczej wagi klinicznej.

Wprowadzamy cztery pola robocze modelu J/N/W/G:

| Pole | Pytanie |
|---|---|
| J — jednostka | Co jest pojedynczym elementem w danym obliczeniu: punkt czy seria? |
| N — liczebność | Ile rozłącznych, porównywalnych elementów uwzględniono? |
| W — waga | Czy każda wartość ma równą wagę, czy każda seria? |
| G — granica | Co opisuje wynik, a czego nie można z niego wnioskować? |

[Autorska mapa J/N/W/G](assets/10_1_mapa_agregacji.svg). Alternatywa: J wskazuje przedmiot agregacji, N liczebność, W zasadę ważenia, G granicę interpretacji. Grafika przedstawia abstrakcyjne znaki, nie przebieg biologiczny.

```mermaid
flowchart TD
 A[Fikcyjne zbiory liczb] --> J[J: punkt czy seria]
 J --> N[N: rozlacznosc i liczebnosc]
 N --> B{Porownywalna definicja danych?}
 B -->|Nie| C[Raportuj osobno]
 B -->|Tak| W[W: jawna regula wagi]
 W --> D[Wykonaj rachunek]
 D --> G[G: zakres wyniku i ograniczenia]
 C --> G
```

Alternatywa: wybieramy jednostkę agregacji, sprawdzamy rozłączność i liczebność. Jeśli dane nie są porównywalne, opisujemy je oddzielnie. W przeciwnym razie wybieramy i uzasadniamy regułę wag. Po rachunku wskazujemy granice wyniku. Nie wyprowadzamy wniosków o narządach, osobach ani stanie zdrowia.

### 17.2. Rozwiązany przykład: dwie serie o różnych liczebnościach

Fikcyjna karta A zawiera 2, 4 j, karta B zawiera 8, 8, 10, 10, 10, 8 j. W A mamy dwa punkty i sumę6 j, zatem m_A=3 j. W B mamy sześć punktów i sumę54 j, czyli m_B=9 j. Oba zbiory w modelu mają taką samą definicję jednostki, są rozłączne, a pozycje są obserwacjami wyłącznie abstrakcyjnymi.

| Seria | Liczba | Suma [j] | Średnia [j] |
|---|---:|---:|---:|
| A | 2 | 6 | 3 |
| B | 6 | 54 | 9 |
| Wszystkie punkty | 8 | 60 | 7,5 |

Średnia punktowa 60/8=7,5 j. Średnia serii (3+9)/2=6 j. To nie jest błąd kalkulatora. W pierwszej regule B odpowiada za sześć z ośmiu obserwacji, w drugiej B odpowiada za jedną z dwóch serii. Średnia punktowa przesuwa się w stronę wartości liczniejszej serii. Jeśli celem raportu jest opis każdego zarejestrowanego punktu w tym konkretnym zbiorze, odpowiednia jest pierwsza reguła. Jeśli celem jest jednakowa reprezentacja dwóch serii, druga reguła odpowiada temu założeniu. Obie liczby trzeba odpowiednio podpisać.

Teraz zmień jedynie liczebności, nie wartości typowe: A otrzymuje sześć liczb, każda 3 j; B dwie liczby, każda 9 j. Suma wynosi 18+18=36 j, liczba8, m_p=4,5 j, m_s=6 j. Obie wartości średnich serii pozostały takie same, zmieniła się ich liczebność. Nie można z różnicy 7,5→4,5 j wyprowadzić wniosku, że każda seria zmalała. Odmienny jest skład zbioru punktów. W modelu papierowym nie mówi to nic o jakości fizjologicznej ani o efekcie jakiejkolwiek terapii.

### 17.3. Laboratorium agregacji sześciu osobnych serii

Zespół otrzymuje dwa zbiory zbiorczego raportu. W każdym występują grupy L, M, H o tej samej umownej definicji wielkości, z zastrzeżeniem, że nie ma podstawy do interpretowania ich biologicznie. Wszystkie wartości są wymyślone. Karta przedstawia liczebność oraz średnią każdej grupy; nie zawiera rozkładów wartości wewnątrz grup.

| Grupa | n V1 | m V1 [j] | n V2 | m V2 [j] |
|---|---:|---:|---:|---:|
| L | 2 | 2 | 6 | 3 |
| M | 2 | 5 | 2 | 6 |
| H | 6 | 8 | 2 | 9 |

W V1 suma punktowa =2×2+2×5+6×8=62 j, liczebność 10, średnia 6,2 j. Średnia z trzech grup = (2+5+8)/3=5 j. W V2 suma =6×3+2×6+2×9=48 j, liczebność 10, średnia 4,8 j. Średnia grup = (3+6+9)/3=6 j.

Zauważ pozornie paradoksalny wynik: średnia każdej grupy rośnie o 1 j, a średnia wszystkich punktów spada o 1,4 j, ponieważ rośnie udział grupy L, zaś maleje H. Średnia grup przy równych wagach rośnie o 1 j. Wniosek „wartość spadła we wszystkich grupach” jest błędny. Wniosek „wartość wzrosła w każdej obserwacji” także jest nieuzasadniony, bo mamy tylko średnie grup, nie pary indywidualnych obserwacji. Można powiedzieć, że w modelu wzrosły trzy średnie grupowe i spadła średnia punktowa. Opisujemy obie reguły oraz zmieniony skład grup.

Przerysuj tę tabelę na papier i zaznacz 10 umownych żetonów dla V1 oraz 10 dla V2, po jednym dla każdego punktu. Każdemu żetonowi przypisz średnią odpowiedniej grupy, wyraźnie zaznaczając, że to wizualizacja wkładu grupy do średniej, nie odtworzenie rzeczywistych punktów. Nie wolno uważać żetonów powielonej średniej za dane źródłowe o zerowej zmienności. Ten model ujawnia różnicę między odzyskaniem sumy z dokładnej średniej grupy a odtworzeniem rozkładu poszczególnych wartości.

### 17.4. Pracownia zakresu: etykieta nie gwarantuje agregowalności

Cztery fikcyjne karty opisują wielkości p, q, r, s:

| ID | Etykieta pola | Pojęcie | Liczebność |
|---|---|---|---:|
| P | 4 j | umowna wartość X | 3 |
| Q | 6 j | umowna wartość X | 2 |
| R | 6 j | umowny rozstęp X | 4 |
| S | 8 j | nieokreślona wielkość | 5 |

W P i Q podano średnią tej samej umownej wartości oraz wiadomo, że obserwacje nie pokrywają się. Możemy połączyć P i Q: (3×4+2×6)/5=24/5=4,8 j. R ma identyczną liczbę i jednostkę jak Q, ale jest rozstępem, a nie średnią. Nie wolno potraktować jej jako kolejnej średniej. S nie ma zdefiniowanego pojęcia; sama etykieta jednostki nie wystarcza do ustalenia porównywalności. Nie obliczamy zbiorczej średniej czterech kart pod etykietą X.

W innym wariancie P i Q są częściowo powielone: dwie obserwacje z Q są już uwzględnione w P. Nie wystarczy policzyć 24/5, bo liczniki obejmują powtórzenie tych samych punktów. Jeśli obie obserwacje Q rzeczywiście są częścią P, wynik dla zbioru unikalnych punktów P∪Q jest średnią P, czyli4 j przy trzech punktach. Jeżeli wiadomo tylko, że „występują powtórzenia”, lecz nie wiadomo które, nie rekonstruujemy liczby i sumy unikalnych wartości. W raporcie zapisujemy brak niezbędnej informacji i osobne podsumowania. To ćwiczenie o duplikacji danych w fikcyjnych tabelach, nie instrukcja przetwarzania danych urządzeń medycznych.

### 17.5. Zaokrąglenie i informacja o rozkładzie

Jeżeli średnią grupową 1,26 j zapisano z dokładnością do jednej cyfry po przecinku jako1,3 j, iloczyn liczebności i podanej średniej może odtwarzać sumę tylko w przybliżeniu. Nie możemy udawać, że przez pomnożenie zaokrąglonego wyniku odzyskaliśmy dokładne wartości. Na kartach F1, F2 podano n=10, średnia1,3 j i n=10, średnia2,2 j. Średnia z tych podsumowań wynosi1,75 j, ale nie jest to potwierdzenie dokładnej średniej wszystkich pierwotnych punktów z dokładnością do dwóch miejsc. Oryginał może zawierać informacje utracone przez zaokrąglenie. Jeżeli znamy tylko zaokrąglone średnie, w raporcie nazywamy obliczenie przybliżeniem na podstawie tych podsumowań.

Dwa zbiory X=[0,0,8,8] i Y=[3,3,5,5] mają średnią4 j, ale rozstępy odpowiednio8 i2 j. Równa średnia nie oznacza identycznego przebiegu, rozkładu ani zmienności. Wprowadzenie wag nie odzyskuje nieobserwowanych cech. W przypadku rzeczywistych danych biofizycznych interpretacja wymagałaby właściwych metod, kompetencji i udokumentowanych danych. Nie podejmujemy takiej interpretacji w ćwiczeniu.

### 17.6. Zadania samodzielne, klucz i rubryka ✅

1. Seria A zawiera 4 punkty o średniej2 j, B 2 punkty o średniej8 j. Oblicz średnią wszystkich punktów oraz równą średnią serii. Wyjaśnij różnicę.
2. V1 ma grupy L: n=2,m=2 i H: n=8,m=8. V2 ma L: n=8,m=3 i H: n=2,m=9. Oblicz średnie punktowe oraz równe średnie grup. Czy obie miary się zmieniają w tym samym kierunku?
3. Karta K podaje średnią5 j, a karta M rozstęp5 j. Obie zawierają n=4. Czy można obliczyć wspólną średnią5 j na podstawie tych kart? Uzasadnij.
4. Dwie karty mają po trzy obserwacje, ale dokładnie jedna z nich występuje w obu. Jedna karta ma sumę12, druga sumę18 j. Czy można wyliczyć dokładną sumę unikalnych wartości bez znajomości powtórzonej wartości? Jaka jest liczba unikalnych obserwacji?
5. Zapis reklamowy mówi „po zmianie udziału serii spadła średnia punktowa, a więc zdrowie poprawiło się”. Przeredaguj go tak, aby wniosek dotyczył wyłącznie liczb i składu zbioru.

**Klucz:** 1. (4×2+2×8)/6=24/6=4 j; (2+8)/2=5 j. Różne jednostki agregacji. 2. V1 (4+64)/10=6,8 j, V2 (24+18)/10=4,2 j; średnie grup5→6 j. Kierunki są różne. 3. Nie: średnia i rozstęp nie są tym samym pojęciem. 4. Liczba unikalnych obserwacji wynosi5; suma to30 j minus wartość powtórzona. Bez niej wynik sumy ani średniej nie jest określony. 5. „Zmiana składu zbioru wiąże się z różnicą średniej punktowej; dane umowne nie pozwalają oceniać zdrowia”. 

Po 0–2 pkt, maksymalnie10, próg ćwiczeniowy8/10. 0 — błąd lub brak odpowiedzi, 1 — trafny wynik bez uzasadnienia, 2 — odpowiedź poprawna i uzasadniona. Każde proponowanie badania, stymulacji, diagnozy lub oceny zdrowia z liczb fikcyjnych wymaga poprawy niezależnie od punktacji.

### 17.7. Interaktywna mapa i literatura 🌍

[H5P — agregacja J/N/W/G](h5p/10_1_mapa_agregacji.h5p): cztery pola z objaśnieniami, cztery plansze, autorski jednokrotny GIF czterech etapów i trzy pytania ze wskazówkami. J przedstawia pojedyncze umowne punkty i grupy, N liczebność, W odmienne wagi, G granicę interpretacji. Odkrywając objaśnienia, porównaj wagi punktów z wagami grup. Ruchomy obraz można pominąć, korzystając z opisu, statycznej SVG i klucza. Pakiet sprawdzono statycznie, nie zaimportowano do Moodle i nie testowano jego odtwarzacza. Grafiki są oryginalnymi modelami, nie danymi z urządzeń.

- [OpenStax, Introductory Statistics, Measures of the Center of the Data](https://openstax.org/books/introductory-statistics/pages/2-5-measures-of-the-center-of-the-data), EN.
- [NIST, Weighted Mean](https://www.itl.nist.gov/div898/software/dataplot/refman2/ch2/weigmean.pdf), EN, dokumentacja matematyczna; bez stosowania w urządzeniach lub do danych klinicznych.
- [OpenStax, Principles of Data Science, Measures of Center](https://openstax.org/books/principles-data-science/pages/3-1-measures-of-center), EN.

| Publiczny materiał | Autor/dystrybutor, data, język | Pytanie do analizy |
|---|---|---|
| [Średnie](https://pl.khanacademy.org/math/algebra-home/alg-basic-eq-ineq/alg-old-school-equations/v/averages) | Khan Academy, PL, data nagrania niepotwierdzona | Dlaczego iloczyn średniej i liczebności odpowiada sumie w modelu? |
| [Průměr, medián a modus](https://www.youtube.com/watch?v=ZTNFf1v5q9Q) | KhanAcademyCzech, 7 I 2026, CS | Dlaczego średnia nie jest jedyną miarą danych? |
| [1. Promedio ponderado de dos puntos](https://es.khanacademy.org/computing/pixar/environment-modeling-2/mathematics-of-parabolas2-ver2/v/weighted-average-two-points) | Khan Academy/Pixar, ES, data nagrania niepotwierdzona | Jak zmiana wagi wpływa na wartość średnią? |

Sprawdzono publiczne metadane 26 XII 2026; nagrań nie odtwarzano. Dostępność napisów i licencje ponownego użycia niepotwierdzone; wyłącznie odsyłacze, bez kopiowania. Materiały uczą matematyki, nie diagnostyki. Zachowano wcześniejszy rozdział i rozszerzenie z 25 XII w całości; dodana część jest nowym ćwiczeniem agregacji, nie powtórzeniem pracowni czasu. Przed wykorzystaniem konieczna recenzja specjalistyczna i pedagogiczna.
