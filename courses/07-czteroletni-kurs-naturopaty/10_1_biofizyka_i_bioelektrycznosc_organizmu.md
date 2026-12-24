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
