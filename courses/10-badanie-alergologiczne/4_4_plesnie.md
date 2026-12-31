# 4.4. Pleśnie – badanie alergologiczne pacjenta

## Cele i organizacja
90 minut (45 teoria, 45 praktyka). Uczestnik rozpoznaje wzorce ekspozycji, dobiera badania, interpretuje uczulenie w kontekście objawów i identyfikuje wskazania do pilnej konsultacji. Materiał szkoleniowy, nie zastępuje indywidualnej decyzji klinicznej.

## 1. Ekologia i mechanizmy
Grzyby mikroskopowe uwalniają zarodniki i fragmenty grzybni. Alternaria alternata i Cladosporium herbarum występują często na zewnątrz, natomiast Aspergillus i Penicillium mogą występować również wewnątrz budynków. Podział nie jest bezwzględny. Wilgoć, przecieki, kondensacja i materia organiczna sprzyjają wzrostowi. Wdychane białka mogą indukować odpowiedź typu 2, produkcję IgE i aktywację mastocytów; mediatory powodują świąd, kichanie, wydzielanie śluzu i skurcz oskrzeli. Nie każda reakcja na zawilgocenie jest alergią: możliwe są podrażnienie, zakażenie i inne mechanizmy immunologiczne.

## 2. Wywiad ukierunkowany
Ustal początek, czas trwania, sezonowość, miejsce i powtarzalność objawów. Zapytaj o piwnice, łazienki, zalania, zapach stęchlizny, wentylację, kompost, rolnictwo, magazyny i remonty. Porównaj dni pracy, weekendy i urlop. Ustal obecność astmy, mukowiscydozy, rozstrzeni oskrzeli, immunosupresji, gorączki, krwioplucia i utraty masy ciała. Zbierz historię leków, zaostrzeń, hospitalizacji i wcześniejszych wyników. Nie zalecaj celowego powrotu do szkodliwej ekspozycji dla potwierdzenia związku.

## 3. Badanie przedmiotowe i bezpieczeństwo
Oceń stan ogólny, częstość oddechów, tętno, saturację, zdolność mówienia, wysiłek oddechowy, nos, spojówki i osłuchiwanie płuc. Prawidłowe osłuchiwanie nie wyklucza astmy. Narastająca duszność, sinica, zaburzenia świadomości lub znaczne krwioplucie wymagają pilnej oceny ratunkowej (112/999 w Polsce). Gorączka i objawy oddechowe u osoby z istotną immunosupresją wymagają pilnej diagnostyki zakażenia; nie przypisuj ich automatycznie alergii.

## 4. Dobór i interpretacja badań
| Badanie | Zastosowanie | Ograniczenie |
|---|---|---|
| SPT z kontrolami | Uczulenie natychmiastowe | Zmienność ekstraktów, wpływ leków |
| sIgE | Celowana ocena uczulenia | Wynik dodatni nie dowodzi choroby |
| Spirometria z próbą rozkurczową | Zmienna obturacja | Wynik prawidłowy między epizodami nie wyklucza astmy |
| FeNO | Wsparcie oceny zapalenia typu 2 | Nie identyfikuje alergenu |
| Morfologia | Eozynofilia i różnicowanie | Nieswoista, zależna od leczenia |
| IgG przeciw Aspergillus | Podejrzenie ABPA lub wybranych innych chorób | Nie służy do rozpoznania zwykłej alergii IgE |
| TK klatki | Wskazania specjalistyczne, np. ABPA | Nie jest rutynowym badaniem nieżytu nosa |

SPT wykonuje przeszkolony personel z zabezpieczeniem ratunkowym; interpretuj względem kontroli i protokołu. Nie odstawiaj samodzielnie leków koniecznych do kontroli astmy. Przy rozbieżności wywiadu i testów rozważ inne alergeny, niealergiczny nieżyt, ograniczenia ekstraktu i konsultację specjalistyczną. Prowokacje wyłącznie w odpowiednio wyposażonej jednostce.

## 5. Diagnostyka molekularna
Alt a 1 jest istotnym markerem uczulenia na Alternaria i pokrewne grzyby; Alt a 6 i Cla h 8 (enolazy) mogą wykazywać reaktywność krzyżową. Asp f 1, Asp f 2, Asp f 3, Asp f 4 i Asp f 6 pomagają scharakteryzować odpowiedź na Aspergillus; nie zastępują kryteriów ABPA. Interpretuj dostępność i właściwości konkretnego testu. Nie przewiduj ciężkości choroby wyłącznie na podstawie stężenia sIgE.

## 6. Różnicowanie
- Alergiczny nieżyt nosa: świąd, kichanie, wodnisty wyciek, związek z ekspozycją.
- Astma: zmienne świsty, duszność, kaszel, ucisk; potwierdzaj obiektywnie zmienność przepływu.
- ABPA: pogorszenie kontroli astmy, czopy śluzowe, nacieki lub rozstrzenia; wymaga oceny pulmonologicznej.
- Zapalenie płuc z nadwrażliwości: duszność, kaszel, możliwe objawy ogólne, obraz śródmiąższowy; ocena wielodyscyplinarna, IgG wskazuje ekspozycję, nie samą chorobę.
- Inwazyjna grzybica: szczególnie przy immunosupresji; odrębna pilna ścieżka diagnostyczna.
- Podrażnienie i infekcje wirusowe: nie wymagają wykazania IgE.

### ABPA – kryteria ISHAM 2024
Przy chorobie predysponującej lub zgodnym obrazie kliniczno-radiologicznym: sIgE A. fumigatus ≥0,35 kUA/l i IgE całkowite ≥500 IU/ml oraz co najmniej dwa z: swoiste IgG według progu metody, eozynofile ≥500/µl (również historycznie), charakterystyczne obrazowanie. Istnieją wyjątki, m.in. śluz o wysokiej gęstości w TK oraz szczególne sytuacje z niższym IgE. Nie rozpoznawaj ABPA na podstawie pojedynczego wyniku. Szczegóły: moduł 20.6.

## 7. Algorytm
```mermaid
flowchart TD
 A[Objawy i ekspozycja] --> B{Stan alarmowy}
 B -->|Tak| C[Pilna pomoc]
 B -->|Nie| D[Wywiad i badanie]
 D --> E{Podejrzenie alergii IgE}
 E -->|Tak| F[Celowane SPT lub sIgE]
 E -->|Nie| G[Różnicowanie]
 D --> H{Objawy dolnych dróg oddechowych}
 H -->|Tak| I[Spirometria i ocena specjalistyczna]
 F --> J[Ocena zgodności klinicznej]
 I --> K{Podejrzenie ABPA lub HP}
 K -->|Tak| L[Diagnostyka pulmonologiczna]
```

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 180" role="img" aria-labelledby="t d">
<title id="t">Ocena alergii na pleśnie</title><desc id="d">Ekspozycja, objawy i wynik testu wymagają wspólnej interpretacji.</desc>
<g fill="#e5eef5" stroke="#315b78"><rect x="10" y="15" width="180" height="45" rx="8"/><rect x="210" y="15" width="180" height="45" rx="8"/><rect x="410" y="15" width="180" height="45" rx="8"/><rect x="180" y="120" width="240" height="45" rx="8"/></g>
<g stroke="#315b78" fill="none"><path d="M100 60 L300 120 M300 60 V120 M500 60 L300 120"/></g>
<g font-size="16" text-anchor="middle" fill="#172c3c"><text x="100" y="43">Ekspozycja</text><text x="300" y="43">Objawy</text><text x="500" y="43">Test uczulenia</text><text x="300" y="148">Znaczenie kliniczne</text></g>
</svg>
```

## 8. Profilaktyka i postępowanie
Usuń przyczynę zawilgocenia, napraw przecieki, zapewnij wentylację i profesjonalną remediację przy rozległych uszkodzeniach. Osoby z astmą lub immunosupresją nie powinny uczestniczyć w usuwaniu pleśni. Widoczna pleśń uzasadnia działania techniczne bez oczekiwania na pomiary zarodników. Nie stosuj rutynowo oznaczeń mykotoksyn w moczu, paneli IgG jako testów alergii ani leczenia przeciwgrzybiczego z powodu samego uczulenia. Leczenie nieżytu i astmy zgodnie z wytycznymi narządowymi; immunoterapia tylko po specjalistycznej kwalifikacji, z uwzględnieniem ograniczonych dowodów dla konkretnych preparatów i kontroli astmy.

## 9. Warsztat
W parach przeprowadź 8-minutowy wywiad i zapisz hipotezę oraz dwie alternatywy. Sporządź dzienniczek: data, miejsce, wilgoć lub praca, objawy 0–3, leki, PEF jeśli zalecony. Porównaj naturalne zmiany ekspozycji bez prowokacji. Zaplanuj kontrolę po 2–4 tygodniach zależnie od ciężkości; wcześniej przy pogorszeniu. Dokumentuj niepewność i kryteria skierowania.

## 10. Przypadki (fikcyjne)
1. Nastolatek ze świstami po pracy w ogrodzie późnym latem, dodatnim Alt a 1. Rozwiązanie: ocena astmy i sezonowości, nie rozpoznawaj na podstawie samego komponentu.
2. Dorosły z nieżytem nosa w zawilgoconym mieszkaniu, ujemne sIgE. Rozwiązanie: remediacja, różnicowanie podrażnienia i innych alergenów; ujemny test nie wyklucza wszystkich uczuleń.
3. Pacjent z astmą, czopami śluzowymi, IgE 1200 IU/ml, sIgE Aspergillus 4 kUA/l, eozynofile 700/µl i rozstrzenia w TK. Rozwiązanie: obraz spełnia zasadnicze i dwa dodatkowe kryteria ABPA; specjalistyczna ocena i wykluczenie alternatyw.
4. Pacjent po transplantacji z gorączką i dusznością. Rozwiązanie: pilna diagnostyka zakażenia, nie ambulatoryjny panel alergiczny.

## 11. OSCE
Stacja 10 minut: pacjent z kaszlem i wilgocią w mieszkaniu. Każde kryterium 0–2 (brak, częściowo, poprawnie): zgoda; ocena alarmowa; chronologia; ekspozycja domowa; zawodowa; choroby i leki; badanie oddechowe; celowane testy; interpretacja IgE; plan i instrukcja bezpieczeństwa. Proponowane zaliczenie 14/20 bez błędu krytycznego. Błąd krytyczny: zignorowanie ciężkiej duszności, zalecenie samodzielnej prowokacji lub opóźnienie pilnej diagnostyki immunosupresji. Próg wymaga walidacji.

## 12. H5P – specyfikacja, nie pakiet
Question Set, cztery pytania jednokrotnego wyboru, informacja zwrotna po odpowiedzi:
1. Dodatnie sIgE oznacza: A uczulenie (poprawna), B pewną chorobę, C zakażenie. Wyjaśnienie: konieczna korelacja kliniczna.
2. Widoczna pleśń: A czekaj na panel mykotoksyn, B usuń przyczynę wilgoci (poprawna), C rutynowo podaj antybiotyk.
3. Astma i czopy śluzowe: A rozważ ABPA (poprawna), B wyłącznie nieżyt nosa, C wyklucz chorobę płuc.
4. Gorączka przy immunosupresji: A odrocz ocenę, B pilna diagnostyka (poprawna), C test skórny jako pierwszy krok.
Dostępność: tekstowe odpowiedniki ilustracji, obsługa klawiaturą, brak limitu czasu, informacja zwrotna niezależna od koloru. Do wykonania: eksport .h5p, sprawdzenie bibliotek i import Moodle.

## 13. Źródła i materiały
- Hurraß i wsp., AWMF 161/001, aktualizacja 2023, publikacja 2024: https://pmc.ncbi.nlm.nih.gov/articles/PMC11097193/ (EN).
- Niemiecka wersja AWMF: https://register.awmf.org/assets/guidelines/161-001l_S2k_Medizinisch-klinische-Diagnostik-bei-Schimmelpilzexposition-in-Innenraeumen_2024-03.pdf (DE).
- ISHAM 2024, Revised clinical practice guidelines for ABPA/ABPM: https://doi.org/10.1183/13993003.00061-2024 (EN; identyfikator z wcześniejszej weryfikacji).
- EAACI Molecular Allergology User's Guide 2.0: https://doi.org/10.1111/pai.13854 (EN; identyfikator z wcześniejszej weryfikacji).
Materiały EN/DE obejmują ilustracje i tabele w dokumentach. Filmy PL/RU/HI/ZH oraz licencje do ponownego wykorzystania pozostają do weryfikacji. Nie kopiować ilustracji bez sprawdzenia licencji.

## 14. Kontrola jakości
Sprawdź rozróżnienie uczulenia, alergii, ABPA i zakażenia; jednostki laboratoryjne; zgodność z lokalnymi procedurami; aktualność źródeł. Niezależna recenzja kliniczna, renderowanie Mermaid/SVG i test Moodle pozostają wymagane przed wdrożeniem.
