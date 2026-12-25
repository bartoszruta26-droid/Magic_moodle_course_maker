# 11.4 — Zadanie oceniane: całkowita wymiana żetonów a użyteczna część modelu wentylacji

📚 Powiązanie: [11.4 Pacjent z otyłością i zespołem hipowentylacji](../../11_4_pacjent_z_otyloscia_i_zespolem_hipowentylacji.md), moduł 11, 80 minut. Materiał do recenzji pulmonologicznej i dydaktycznej. Ćwiczenie sprawdza teorię różnych wielkości wentylacyjnych i praktyczną umiejętność czytania gotowych kart. Wszystkie dane, jednostki i sytuacje są fikcyjne. Nie stosujemy faktycznych parametrów oddechowych, objętości gazu, urządzeń medycznych ani prób klinicznych.

## 1. Cele i instrukcja

Uczestnik rozróżnia całkowitą ilość przenoszonych w modelu żetonów od ich części docierającej do oznaczonego celu. Umie wykazać, że identyczna całkowita ilość w okresie nie gwarantuje identycznej ilości w części użytecznej, a taki sam udział niewykorzystanych jednostek nie gwarantuje tej samej ilości bezwzględnej. Potrafi obliczyć sumę dla kolejnych umownych cykli, odróżnić średnią indywidualnych proporcji od proporcji sum, sprawdzić kompletność obu składników oraz bezpiecznie opisać braki w dokumentacji. Nie wyprowadza z modelu diagnozy klinicznej ani zaleceń dotyczących sposobu oddychania.

Przygotuj papierowe kartoniki reprezentujące żetony Z, pięć pustych kart i kalkulator. Pracuj wyłącznie na liczbach podanych w zadaniach. Nie przenoś ich na litry, mililitry, oddechy na minutę ani wartości ciśnienia CO₂. Nie wykonuj prób wstrzymywania oddechu, celowego przyspieszania lub spowalniania oddychania, pomiarów gazometrii, regulacji urządzeń PAP, NIV, tlenu, CPAP lub jakiegokolwiek leczenia. W tym ćwiczeniu nie wykorzystujemy realnych danych pacjentów ani uczestników. W przypadku rzeczywistego nagłego pogorszenia, ciężkiej duszności lub zaburzeń świadomości właściwa pomoc medyczna ma pierwszeństwo przed kompletowaniem arkusza.

## 2. Teoria wprowadzenia

Wentylacja minutowa i wentylacja pęcherzykowa nie są tym samym. W klasycznym ujęciu fizjologicznym wentylacja minutowa odnosi się do całkowitej objętości gazu przemieszczającego się w jednostce czasu. Część tej objętości przypada na przestrzeń martwą, czyli część, która nie uczestniczy w wymianie gazowej. Ilość gazu osiągającego obszar użytecznej wymiany nie wynika z samej całkowitej objętości [1]. Znaczenie ma również charakter i rozmieszczenie wentylacji, perfuzja, metabolizm oraz inne czynniki fizjologiczne. Nasz kartonikowy model izoluje wyłącznie arytmetyczny problem podziału wielkości na składniki. Nie odwzorowuje dróg oddechowych, przepływu gazów, rzeczywistego czasu oddechu, odpowiedzi organizmu ani zależności pozwalającej obliczyć PaCO₂.

Zespół hipowentylacji otyłościowej jest odrębnym problemem klinicznym od samej otyłości oraz od samego obturacyjnego bezdechu sennego. ATS i NICE wskazują znaczenie informacji o wymianie gazowej w czuwaniu, zaburzeniach oddychania podczas snu i indywidualnym kontekście [2,3]. W dokumentacji należy odróżnić te dane od informacji o przybliżonym utlenowaniu. W szczególności pojedynczy wynik SpO₂ nie jest pomiarem PaCO₂ ani dowodem, że hipowentylacja nie występuje. Dobór metod, interpretacja wyników i ustalenie rozpoznania należą do kompetentnego zespołu. Prowadzący nie wykorzystuje tej pracowni do omawiania indywidualnego dawkowania tlenu, wyboru ustawień urządzeń albo wskazywania osobom z otyłością sposobu zmniejszania masy ciała.

W grze B oznacza całkowitą liczbę żetonów przeniesionych w pojedynczym cyklu umownym. D oznacza liczbę żetonów zaliczonych w tym samym cyklu do części niewykorzystanej, a A = B−D jest użyteczną liczbą żetonów. Przyjmujemy, że 0 ≤ D ≤ B, oraz że B i D odpowiadają temu samemu cyklowi. Dla n identycznych cykli liczymy całkowite B × n, niewykorzystane D × n i użyteczne (B−D) × n. Jeśli cykle nie są identyczne, sumujemy indywidualne B oraz D dla nich i odejmujemy te dwie sumy. Widać, że nazwa „całkowita ilość” nie opisuje automatycznie użytecznej ilości.

Wskaźnik udziału części niewykorzystanej w pojedynczym cyklu to D/B, o ile B jest dodatnie. Łączny udział dla kilku cykli to suma D podzielona przez sumę B. Średnia z ilorazów D/B dla każdego cyklu osobno może dać inną liczbę, ponieważ ich mianowniki często są różne. Żadna z tych liczb nie jest tym samym co bezwzględna liczba D. To rozróżnienie jest ważne przy czytaniu tabel, porównywaniu różnych okresów lub omawianiu zmian udziału i ilości bezwzględnej.

### Rozwiązany przykład

| Model | n cykli | B na cykl [Z] | D na cykl [Z] | Suma B | Suma D | Suma A |
|---|---:|---:|---:|---:|---:|---:|
| M | 4 | 12 | 3 | 48 | 12 | 36 |
| N | 8 | 6 | 3 | 48 | 24 | 24 |
| O | 4 | 18 | 3 | 72 | 12 | 60 |

M i N mają identyczną całkowitą ilość 48 Z. Użyteczna część wynosi jednak odpowiednio 36 i 24 Z. Łączny udział D w M to 12/48 = 25%, a w N 24/48 = 50%. Dla O łączna niewykorzystana ilość jest identyczna jak w M, lecz udział wynosi 12/72 = około 16,67%. W jednym porównaniu identyczna suma B nie oznacza identycznej A, w drugim identyczna suma D nie oznacza identycznego udziału D. Nie ustalamy, że którykolwiek wzorzec oznacza określony stan zdrowia albo zalecany sposób oddychania.

```mermaid
flowchart TD
    A["Ustal cykl, wersje i okres"] --> B["Sprawdz pare B i D"]
    B --> C{"Obie liczby znane i 0 <= D <= B?"}
    C -->|Tak| E["Policz A = B - D"]
    C -->|Nie| F["Oznacz brak lub niespojnosc"]
    E --> G["Zsumuj porownywalne cykle"]
    G --> H["Oddziel ilosc od udzialu"]
    F --> I["Przekaz ograniczenia"]
    H --> I
```

Alternatywa tekstowa: sprawdź identyfikator, wersję i okres cyklu. Zweryfikuj, czy B i D są znane, oraz czy spełniają regułę gry. Przy kompletnych parach oblicz A i zsumuj porównywalne cykle. Oddziel ilość od proporcji. Przy braku lub sprzeczności odnotuj ograniczenie. Nie wykorzystuj diagramu do prowadzenia badania czy doboru leczenia.

## 3. Sześć zadań — 12 pkt

**1. Dwie identyczne sumy (2 pkt).** M ma 5 cykli B = 10, D = 2. N ma 10 cykli B = 5, D = 2. Oblicz całkowite B, D oraz A w obu modelach. Wyjaśnij różnicę w A mimo identycznego całkowitego B.

**2. Taki sam udział (2 pkt).** Karta P zawiera 3 cykle B = 8, D = 2; karta Q zawiera 6 takich samych cykli. Oblicz udział D w obu modelach oraz bezwzględne sumy niewykorzystane. Czy identyczny odsetek D oznacza jednakową ilość D w całym okresie?

**3. Dwa mianowniki (2 pkt).** Cykl X1 ma B = 4 i D = 2, cykl X2 ma B = 12 i D = 2. Oblicz średnią dwóch indywidualnych proporcji D/B oraz proporcję sum. Podaj całkowite A. Wyjaśnij, dlaczego te dwie proporcje nie są sobie równe.

**4. Brak danych, niespójny zapis (2 pkt).** Karta U1 ma B = 10, D nieznane. Karta U2 ma B = 7, D = 9. Karta U3 ma B = 0, D = 0. Wyjaśnij, czy dla każdej karty można podać prawidłowe A i udział D. W U1 zastosuj wyłącznie podaną regułę 0 ≤ D ≤ B i określ zakres możliwego A. W U2 nie poprawiaj arbitralnie wartości.

**5. Późniejsze uzupełnienie (2 pkt).** Trzy cykle z tego samego okresu C1, C2, C3 mają odpowiednio B/D: 8/2, 8/2 i 8/U. Oblicz udział kompletnych par oraz A dla udokumentowanej części. Wersja v2 dodaje brakujące D w C3 jako 3. Oblicz sumę A i kompletność po korekcie. Czy dopisanie brakującej liczby oznacza zmianę stanu fizjologicznego lub wydłużenie okresu?

**6. Komunikacja i bezpieczeństwo (2 pkt).** Fikcyjna karta W dotyczy osoby z otyłością zgłaszającej nagłą ciężką duszność i trudność w utrzymaniu świadomości. Dawny wydruk przedstawia korzystną SpO₂, lecz nie zawiera aktualnych danych o wentylacji. Napisz dwa lub trzy zdania o priorytecie pomocy oraz o rodzaju informacji zawartych w wydruku. Nie formułuj rozpoznania, nie przypisuj objawów masie ciała, nie zalecaj leków ani zmiany ustawień urządzeń. W przypadku bezpośredniego zagrożenia w Polsce właściwy jest kontakt 112 lub 999 [4].

## 4. 🔗 Materiały publiczne i międzynarodowe

1. [Arterial Blood Gases](https://www.ncbi.nlm.nih.gov/books/NBK371/), Clinical Methods, NCBI Bookshelf, 1990, EN — historyczne źródło podstaw fizjologii wentylacji; nie aktualne zalecenie leczenia.
2. [Evaluation and Management of Obesity Hypoventilation Syndrome](https://pmc.ncbi.nlm.nih.gov/articles/PMC6680300/), oficjalna wytyczna ATS, 2019, EN — kontekst oceny OHS przez specjalistę.
3. NICE [NG202](https://www.nice.org.uk/guidance/ng202/resources/obstructive-sleep-apnoeahypopnoea-syndrome-and-obesity-hypoventilation-syndrome-in-over-16s-pdf-66143711375557#page=23), UK, EN, 2021 — rozróżnienie zaburzeń oddychania w czasie snu i czuwania.
4. [Pogotowie i numer alarmowy](https://pacjent.gov.pl/pogotowie-i-numer-alarmowy), PL — właściwe wezwanie pomocy.
5. [Obstrukční spánková apnoe](https://www.nzip.cz/clanek/2587-obstrukcni-spankova-apnoe), NZIP, CS, 2025 — edukacja o niejednorodności zaburzeń snu, nie rozpoznanie OHS.
6. Ministerstwo Zdrowia Słowacji, [Syndróm spánkového apnoe obštrukčného typu u dospelých](https://www.health.gov.sk/Zdroje?%2Fdokumenty%2FSDTP%2Fstandardy%2F15-5-2021%2F23_3_Syndrom-spankoveho-apnoe-obstrukcneho-typu-u-dospelych-Pneumologia-a-ftizeologia.pdf=#page=5), SK — porównanie kontekstu OSA, nie polski protokół medyczny.
7. National Health Commission, [materiał o diagnostyce zaburzeń snu](https://www.nhc.gov.cn/cms-search/downFiles/9944cdd142574ea59c541d552fe345a9.pdf#page=339), ZH, 2022 — rozpoznanie terminologii OHS, bez przenoszenia progów czy procedur.
8. [Dead space, Minute Ventilation & Alveolar Ventilation](https://www.youtube.com/watch?v=7yijZJt1eec), YouTube, EN, 2021 — opcjonalny materiał do porównania języka edukacji; nie odtwarzano wideo ani chronionej muzyki, sprawdzono jedynie publiczny opis.

Data sprawdzenia odnośników: 25.12.2026. Terminologia i kontekst obcojęzycznych źródeł nie zastępują specjalistycznej interpretacji. Karty nie są rzeczywistą metodą pomiaru ani kliniczną korekcją wentylacji.
