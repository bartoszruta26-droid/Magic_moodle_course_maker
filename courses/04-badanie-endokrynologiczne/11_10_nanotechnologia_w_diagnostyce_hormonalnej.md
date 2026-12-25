# 11.10. Nanotechnologia w diagnostyce hormonalnej

> Materiał dydaktyczny do niezależnej recenzji klinicznej, laboratoryjnej i regulacyjnej. Ćwiczenia wyłącznie na papierze lub w arkuszach z syntetycznymi danymi. Nie przygotowujemy nanomateriałów ani próbek biologicznych, nie używamy prototypów na ludziach, nie rozpoznajemy chorób i nie modyfikujemy terapii.

## 11.10.1. Cele i organizacja

Po zajęciach uczestnik rozróżnia technologię czujnika od jego zastosowania klinicznego, rozpoznaje kluczowe elementy biosensora i platformy mikroprzepływowej, analizuje wybrane parametry jakości analitycznej, wskazuje zagrożenia związane z interferencjami, bezpieczeństwem materiałów oraz zmianą rodzaju próbki. Potrafi ocenić, czy opublikowana praca opisuje eksperyment, ocenę działania analitycznego lub wiarygodną ocenę kliniczną.

Przygotować syntetyczne raporty A i B, kalkulator, arkusz kontroli, publiczne opisy badań i przepisy. Czas: 120 minut. Działania nie obejmują projektowania rzeczywistych urządzeń do diagnostyki człowieka ani wytwarzania produktów leczniczych.

## 11.10.2. Nanoczujniki, biosensory i lab-on-a-chip

Nanomateriały mogą zmieniać właściwości optyczne, elektryczne, powierzchniowe i transportowe układu pomiarowego. W biosensorze analit jest rozpoznawany przez odpowiedni element, a zmiana przetwarzana na sygnał. Mikroprzepływ umożliwia organizowanie transportu małych objętości i etapów pomiaru w urządzeniu, ale niewielka objętość próbki ani czas analizy nie dowodzą same przez się odpowiedniej jakości pomiaru.

| Pojęcie | Istota | Pytanie kontrolne |
|---|---|---|
| Nanostruktura | Element materiału o właściwościach związanych z małą skalą | Czy materiał zachowuje stabilność w czasie i różnych partiach? |
| Warstwa rozpoznająca | Element reagujący na analit, np. przeciwciało lub aptamer | Czy reaguje także z innymi substancjami? |
| Przetwornik | Zamiana zjawiska na sygnał elektryczny lub optyczny | Czy sygnał nie zależy nadmiernie od temperatury lub matrycy? |
| Mikroprzepływ | Transport i przetwarzanie małych objętości | Czy opóźnienie i przepływ zmieniają odczyt? |
| Lab-on-a-chip | Integracja etapów analizy na platformie | Czy cała procedura, wraz z kontrolą jakości, została oceniona? |
| Oprogramowanie | Interpretacja sygnału i prezentacja wyniku | Czy rozpoznaje błąd, brak sygnału i zakres poza kalibracją? |

W endokrynologii istotne są m.in. rytmy dobowe, materiał biologiczny, stan fizjologiczny, leki i metoda. Prototyp mierzący kortyzol w pocie nie jest automatycznie równoważny oznaczeniu w ślinie, surowicy lub moczu. Zdolność detekcji hormonu nie jest równoznaczna ze zdolnością rozpoznania choroby, stanu stresu czy wskazania leczenia.

```mermaid
flowchart TD
 A[Deklarowane przeznaczenie i rodzaj próbki] --> B[Warstwa rozpoznająca]
 B --> C[Przetwornik i sygnał]
 C --> D[Kalibracja i kontrola jakości]
 D --> E{Czy pomiar jest technicznie wiarygodny?}
 E -->|Nie| F[Wynik nieważny i wyjaśnienie]
 E -->|Tak| G[Ocena w granicach zwalidowanego przeznaczenia]
```

Opis alternatywny: sygnał z warstwy rozpoznającej podlega kalibracji i kontroli jakości; nawet wiarygodny technicznie wynik można interpretować wyłącznie w zakresie właściwego zastosowania.

## 11.10.3. Pracownia I. Krytyczne czytanie badań (30 min)

Trzy publikacje pierwotne przedstawiają różne podejścia do detekcji kortyzolu:

- Weng i wsp. opisali przenośną platformę mikroprzepływową do oznaczeń kortyzolu w pocie, wykorzystując sygnał fluorescencyjny [1].
- Sullivan i wsp. badali elektrochemiczny biosensor z nanocząstkami polimerowymi rozpoznającymi kortyzol; w abstrakcie opisano wyniki m.in. w surowicy wzbogaconej o analit i warunkach przepływu [2].
- W badaniu czujników wykorzystujących ruch cząstek analizowano opóźnienie sygnału przy zmieniających się stężeniach [3].

Wszystkie przykłady są publikacjami badawczymi. Z abstraktu nie wynika automatycznie dopuszczenie wyrobu do użytku klinicznego, przydatność do rozpoznawania konkretnej choroby ani bezpieczeństwo długotrwałego stosowania u pacjentów. Każdy uczestnik zapisuje rodzaj próbki, typ badania, deklarowane zastosowanie, zmierzoną właściwość i pytanie otwarte. Nie przenosi wartości liczbowych raportowanych dla jednego urządzenia na inne.

| Pytanie do publikacji | Jak rozpoznać odpowiedź |
|---|---|
| Czy badano próbki naturalne czy sztucznie wzbogacone? | Odczytać metodologię, nie tylko deklarację odzysku |
| Czy porównano z metodą odniesienia? | Sprawdzić rodzaj, zakres i niezależność porównania |
| Czy uwzględniono interference i matrycę? | Znaleźć warunki i zakres testów |
| Czy badano powtarzalność? | Rozróżnić powtórzenia z tej samej i różnych serii |
| Czy wykazano korzyść kliniczną? | Wymaga danych odpowiednich dla populacji i celu |
| Czy potwierdzono status regulacyjny? | Sprawdzić właściwe dokumenty, nie wyłącznie artykuł |

## 11.10.4. Pracownia II. Liczbowa jakość analityczna (35 min)

Syntetyczny raport: hipotetyczny czujnik generuje wyniki 98, 100, 102, 100 w jednostkach umownych dla materiału o wartości odniesienia 100. Nie są to kliniczne stężenia kortyzolu.

1. Średnia: (98 + 100 + 102 + 100)/4 = 100.
2. Próbkowe odchylenie standardowe: pierwiastek z ((−2)² + 0² + 2² + 0²)/(4−1) = √(8/3) ≈ 1,633.
3. Współczynnik zmienności (CV): 1,633/100 × 100% ≈ 1,63%.
4. Błąd systematyczny dla tego zestawu: (100−100)/100 × 100% = 0%. Nie dowodzi braku błędu w całym zakresie pomiarowym.
5. Odzysk: w odrębnej sztucznej próbce przed dodaniem analitu wynik wynosi 40 jednostek, po dodaniu 20 powinien wynieść 60, uzyskano 59. Odzysk dodanego analitu = (59−40)/20 × 100% = 95%. Nie liczymy 59/60 jako odzysku dodatku.

LoD (granica wykrywalności) i LoQ (granica oznaczalności) to odrębne parametry. Wynik wykryty poniżej potwierdzonej granicy oznaczalności nie powinien być interpretowany jak ilościowe oznaczenie o zwalidowanej dokładności. Nie stosujemy wartości arbitralnie jako progów klinicznych.

## 11.10.5. Pracownia III. Czułość analityczna a diagnostyczna (25 min)

W drugim, całkowicie fikcyjnym badaniu porównano klasyfikację urządzenia z niezależną klasyfikacją odniesienia u 100 hipotetycznych przypadków: 20 prawdziwie dodatnich, 5 fałszywie ujemnych, 10 fałszywie dodatnich i 65 prawdziwie ujemnych.

- Diagnostyczna czułość: 20/25 = 80%.
- Diagnostyczna swoistość: 65/75 ≈ 86,67%.
- Dodatnia wartość predykcyjna: 20/30 ≈ 66,67%.
- Ujemna wartość predykcyjna: 65/70 ≈ 92,86%.

Wartości predykcyjne zależą od częstości stanu w badanej populacji i od sposobu doboru próby. Zjawiska te są odrębne od zdolności detekcji małych ilości analitu. Nie wolno stosować tej symulacji jako testu chorobowego.

## 11.10.6. Pracownia IV. Ocena bezpieczeństwa i bariery wdrożenia (30 min)

Rozporządzenie (UE) 2017/746 obejmuje wyroby medyczne do diagnostyki in vitro, zależnie od deklarowanego przeznaczenia i zakresu regulacji [4]. Ocenę działania analitycznego i klinicznego, interferencji, stabilności oraz ryzyka należy odnieść do właściwego produktu. W przypadku urządzeń do pomiarów bezpośrednio na ciele może być konieczna odrębna kwalifikacja. Nie przyjmować automatycznie, że każdy biosensor jest IVD.

Nanotechnologia jest również badana w kontekście dostarczania leków. FDA podkreśla konieczność charakterystyki nanomateriałów, ich kontroli oraz powiązania cech z bezpieczeństwem i skutecznością produktu leczniczego [5]. Nie należy utożsamiać danych o nośniku leku z danymi o czujniku diagnostycznym. Eksperymentalna platforma transportu substancji nie jest upoważnieniem do samodzielnego przygotowania lub podawania leku.

### Karta ryzyka

| Zagrożenie | Pytanie do zespołu oceniającego |
|---|---|
| Interferencja lub nieswoista adsorpcja | Jak określono selektywność dla właściwej matrycy? |
| Starzenie i różnice partii | Jak wykazano stabilność i porównywalność? |
| Opóźnienie sygnału | Czy przy zmianach stężenia odczyt jest nadal odpowiedni dla celu? |
| Kontakt z człowiekiem lub środowiskiem | Czy oceniono narażenie, biokompatybilność i utylizację? |
| Błąd oprogramowania | Jak użytkownik dowiaduje się o błędzie i braku wiarygodnego wyniku? |
| Nadinterpretacja reklamy | Czy deklaracja kliniczna ma potwierdzenie dla konkretnego przeznaczenia? |

### Sześć przypadków z kluczem

| Przypadek fikcyjny | Odpowiedź |
|---|---|
| Prototyp ma niski LoD, ale nie ma danych klinicznych | Nie deklarować rozpoznawania chorób. |
| Czujnik potu jest porównywany z badaniem surowicy bez uzasadnienia | Odróżnić matryce i wymagać odpowiedniej walidacji. |
| Wynik jest poniżej LoQ | Nie podawać go jako dokładnej liczby bez właściwych danych i reguł. |
| Dwie serie urządzenia mają różne wyniki | Rozpoznać ryzyko odtwarzalności; wyjaśnić przed wykorzystaniem. |
| Reklama nazwała eksperymentalny nośnik leku gotową terapią | Nie stosować; odróżnić etap badań od dopuszczenia. |
| Osoba chce zastąpić diagnostykę laboratoryjną aplikacją z prototypem | Skierować do właściwej oceny medycznej, nie zalecać prototypu. |

## 11.10.7. Ocena i odbiór

Arkusz 20 pkt: rozróżnienie technologii i przeznaczenia (3), analiza publikacji (4), poprawne obliczenia (5), matryca i interferencje (3), bezpieczeństwo i kwalifikacja regulacyjna (3), opis ograniczeń (2). Błąd krytyczny: zalecenie prototypu w rzeczywistej diagnostyce, zmiana terapii lub wytwarzanie materiałów w ramach warsztatu. Narzędzie szkoleniowe nie zostało zwalidowane klinicznie.

## Bibliografia (Vancouver)

1. Weng X, Fu Z, Zhang C, Jiang B, Jiang H. A Portable 3D Microfluidic Origami Biosensor for Cortisol Detection in Human Sweat. Anal Chem. 2022;94:3526–3534. https://pubmed.ncbi.nlm.nih.gov/35170939/
2. Sullivan MV, Klein M, Murali Mohan J, Shen AQ. Highly sensitive, real-time cortisol sensing with molecularly imprinted polymer nanoparticles on graphene electrodes in a microfluidic biosensor. Talanta. 2026;299:129141. https://pubmed.ncbi.nlm.nih.gov/41289779/
3. Real-time continuous monitoring of dynamic concentration profiles studied with biosensing by particle motion. 2023. https://pubmed.ncbi.nlm.nih.gov/37772830/
4. Parlament Europejski i Rada. Rozporządzenie (UE) 2017/746. Załącznik I; załącznik XIII. https://eur-lex.europa.eu/eli/reg/2017/746
5. Food and Drug Administration. Considerations for Drug Products that Contain Nanomaterials. https://www.fda.gov/drugs/cder-small-business-industry-assistance-sbia/considerations-drug-products-contain-nanomaterials

Dostęp 25.12.2026. Recenzja kliniczna i techniczna oraz próba importu Moodle pozostają otwarte.
