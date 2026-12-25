# 12.4. 🧮 Zadanie oceniane: wynik przesiewu, ryzyko w grupie i konsekwencje wyboru mianownika

**Czas:** 75 minut pracy pisemnej. **Zaliczenie:** 12 punktów. Powiązanie z lekcją 12.4 „Badania przesiewowe i wczesne wykrywanie”. Wszystkie dane, przypadki, wielkości grup i wyniki są fikcyjne. Nie oceniamy rzeczywistych programów, pacjentów ani wskazań do NDTK. Zadanie nie uprawnia do rozpoznawania choroby, interpretacji obrazów lub zmiany planu badań.

## 🎯 Oczekiwane efekty

Po zakończeniu potrafisz odróżnić odsetek udziału w badaniu od ryzyka zdarzenia w kohorcie, wyjaśnić znaczenie doboru mianownika w badaniu losowym i w porównaniach obserwacyjnych, obliczyć różnicę ryzyka w punktach procentowych oraz względną różnicę ryzyka. Rozpoznajesz sytuację, w której przydział do programu jest znany, ale udział w nim nie jest kompletny. Uzasadniasz, dlaczego wyniki osób, które zdecydowały się na udział, nie mogą bez dodatkowych założeń zastąpić wyników wszystkich początkowo przydzielonych osób.

## 📖 Wprowadzenie teoretyczne

Miarę liczbową zawsze należy czytać wraz z określeniem zdarzenia, grupy, czasu obserwacji i sposobu zbierania danych. W badaniach losowych przydział do określonej strategii różni się od faktycznego wykonania procedury. Osoba przydzielona do strategii zapraszania do badań może nie skorzystać z zaproszenia. Osoba przydzielona do grupy porównawczej może w rzeczywistości odbyć inne badanie z powodu objawów. Takie zdarzenia odnotowuje się, zamiast usuwać osoby z głównej analizy tylko dlatego, że postąpiły inaczej niż zakładano.

Analiza według przydzielonych grup pozwala zachować podstawową zaletę losowego przydziału przy ocenie strategii. Odpowiada na pytanie o wyniki strategii przy uwzględnieniu rzeczywistej realizacji, a niekoniecznie o biologiczny efekt pojedynczej procedury u każdej osoby. Osobna analiza według tego, co rzeczywiście zrobiono, może być pomocna do opisu uczestnictwa, ale jest wrażliwa na różnice między osobami uczestniczącymi i nieuczestniczącymi. Osoby chętnie korzystające z profilaktyki mogą różnić się od innych między innymi stanem zdrowia, dostępnością świadczeń lub zachowaniami. Nie dowodzi to, że każda obserwowana różnica wynika z jednej określonej cechy.

Wskaźnik przeżycia liczony od rozpoznania należy odróżnić od ryzyka zgonu w obserwowanej populacji. Wcześniejsze wykrycie może przesunąć początek liczenia okresu przeżycia, nawet jeśli czas zgonu pozostaje ten sam. Również odsetek wykrytych zmian oraz odsetek wykonanych badań dostarczają innych informacji niż ryzyko zgonu. Do oceny klinicznej skuteczności przesiewu potrzebne są wiarygodne dowody porównawcze oraz uwzględnienie korzyści i szkód. Liczby poniżej są stworzone jedynie w celu sprawdzenia umiejętności analizy.

## 🔄 Model grup porównawczych

```mermaid
flowchart TD
 A["Losowy przydział w badaniu"] --> B["Grupa zaproszona do przesiewu"]
 A --> C["Grupa porównawcza"]
 B --> D["Obserwuj wszystkich przydzielonych"]
 C --> E["Obserwuj wszystkich przydzielonych"]
 D --> F["Policz zdarzenia w ustalonym okresie"]
 E --> F
 F --> G["Porównaj ryzyko w grupach"]
 G --> H["Oceń niepewność i ograniczenia"]
```

Alternatywa tekstowa: osoby są losowo przydzielone do dwóch strategii. Obserwacja obejmuje wszystkich pierwotnie przydzielonych, niezależnie od tego, czy skorzystali z zaproszenia. Określamy zdarzenia, obliczamy ryzyko w dwóch grupach i dopiero wtedy porównujemy wyniki z uwzględnieniem niepewności.

## ✏️ Przykład rozwiązany (nieoceniany)

W fikcyjnej symulacji badania przydzielono 500 osób do strategii A i 500 do strategii B. W grupie A wykonano zaplanowane badanie u 350 osób. W jednakowym okresie z pełną obserwacją odnotowano 10 określonych zdarzeń w grupie A i 15 w grupie B. Nie mamy informacji o rozkładzie zdarzeń pomiędzy uczestnikami i nieuczestnikami grupy A.

Udział w programie A: 350/500 = 70%. Ryzyko zdarzenia A: 10/500 = 2%; w B: 15/500 = 3%. Różnica ryzyka, liczona B minus A, to 3% − 2% = 1 punkt procentowy. Względna różnica względem B wynosi (3% − 2%)/3% ≈ 33,3%. Obie miary opisują te same dane w odmienny sposób, nie są wymienne. Nie dzielimy 10 przez 350, ponieważ 10 zdarzeń dotyczy całej grupy, nie tylko uczestników. Nie przypisujemy zdarzeń osobom, których status nie został podany.

Wskaźnik 33,3% względnej różnicy może wyglądać na dużo większy niż 1 punkt procentowy. Nie ma tu sprzeczności: pierwszy odnosi się do ryzyka w grupie B, drugi oznacza różnicę wartości. Wnioski kliniczne z prawdziwego badania wymagałyby znajomości definicji zdarzenia, obliczeń niepewności, czasu obserwacji, kompletności danych i tego, czy wyniki są odpowiednie dla danej populacji.

## 🧪 Zadania oceniane

### A. Dane z przydziału (4 punkty)

W modelowym badaniu losowo przydzielono po 2000 osób do dwóch strategii. Pełne dane o jasno zdefiniowanym zdarzeniu X uzyskano po wspólnym okresie obserwacji. Wszystkie osoby w obu grupach zostały w analizie. W strategii A 1300 osób wykonało planowane badanie. Łącznie wystąpiło 30 zdarzeń X. W strategii B odnotowano 42 zdarzenia X. Nie podano ilu osobom w grupie B wykonano jakiekolwiek obrazowanie.

1. Oblicz odsetek osób z wykonanym planowanym badaniem w A.
2. Oblicz ryzyko X w A i B, z mianownikami.
3. Podaj różnicę ryzyka B minus A w punktach procentowych i względną różnicę względem B. Zaokrąglij do jednego miejsca dziesiętnego tam, gdzie potrzeba.
4. Wytłumacz, dlaczego dzielenie 30 przez 1300 nie daje ryzyka X uczestników i jakie dane umożliwiłyby jego obliczenie.

### B. Tabela obserwacyjna (3 punkty)

W odrębnym fikcyjnym rejestrze 600 osób samodzielnie zdecydowało się na udział, a 400 nie uczestniczyło. Obserwacja miała jednakowy okres i w tym ćwiczeniu była kompletna. Wśród uczestników było sześć zdarzeń X, wśród pozostałych osiem.

1. Oblicz ryzyko X dla obu grup.
2. Porównaj różnicę bezwzględną i wskaż, dlaczego sam wybór udziału nie jest równoważny losowemu przydziałowi.
3. Napisz dwa zdania do przykładowego raportu, w których nie przypisujesz obserwowanej różnicy przyczynowo przesiewowi.

### C. Brak wyniku obserwacji (3 punkty)

W jeszcze innym modelu grupa R i S liczą po 100 osób. W R u 90 osób udokumentowano status X: 5 miało zdarzenie, 85 nie. W S wszystkim 100 osobom przypisano potwierdzony status X, w tym 7 zdarzeń.

1. Rozróżnij liczbę osób bez zdarzenia od liczby osób o nieznanym statusie R.
2. Wylicz skrajne możliwe odsetki zdarzeń X w R w całej przydzielonej grupie, jeśli wszystkie nieznane statusy są ujemne albo wszystkie dodatnie. Założenie jest celowo skrajne, nie stanowi oszacowania prawdopodobieństwa.
3. Oceń, czy odsetek 5/90 pozwala samodzielnie potwierdzić mniejsze ryzyko w całej grupie R. Uzasadnij odpowiedź na podstawie zakresu możliwych wartości.

### D. Komunikacja i źródło (2 punkty)

Kolega opracował slajd: „W grupie A 65% osób wykonało badanie, więc ryzyko choroby spadło o 65%”. Drugi slajd mówi: „W tabeli obserwacyjnej uczestnicy mieli mniej zdarzeń; na pewno zadziałał przesiew”. Przepisz każdą tezę jako uczciwą, krótką informację opartą na danych. Nie dopisuj klinicznej skuteczności, niepewności liczbowej, której nie wyliczyliśmy, ani przyczyn, których nie ustalono.

## 🌍 Materiały pomocnicze

- [NCI: What Cancer Screening Statistics Really Tell Us](https://www.cancer.gov/about-cancer/screening/research/what-screening-statistics-mean), artykuł EN, 2017/2018: podstawy interpretacji przeżycia i ryzyka populacyjnego.
- [NCI: National Lung Screening Trial, Q&A](https://www.cancer.gov/types/lung/research/nlst-qa), opis rzeczywistego badania, EN; jego wyniki nie są liczbami z zadania.
- [Mayo Clinic: Lung Cancer Screening](https://www.youtube.com/watch?v=40xZdYNfAVA), USA, film EN, 2011; materiał historyczny o badaniu, nie o dzisiejszych lokalnych kryteriach.
- [ÚZIS, seminarium PREVON](https://www.linkos.cz/onkologicka-prevence/screening/program-screeningu-karcinomu-plic/seminar-k-zavedeni-programu-casneho-zachytu-karcinomu-plic-od-roku-2022/), Czechy, zestaw nagrań CZ, 2021: wybierz prezentację o organizacji i zadaj pytanie o wskaźnik oceny.
- [Akademia NFZ: Rak płuc](https://akademia.nfz.gov.pl/2-onkologia-rak-pluc-rosnace-zagrozenie/), Polska, materiał PL, 2022: odróżnij edukację od oceny efektów programu.
- [BC Cancer: What is Lung Screening?](https://www.bccancer.bc.ca/screening/lung/how-it-works/what-is-lung-screening), Kanada, film dostępny również po mandaryńsku i kantońsku, bez daty filmu w opisie: odróżnij przebieg procedury od dowodu jej skuteczności.
- [China CDC: Learn about lung cancer screening](https://en.chinacdc.cn/health_topics/ncd_surveillance/202304/t20230419_265453.html), Chiny, strona EN, 19.04.2023: porównaj sposób przedstawienia ryzyka i lokalnego kontekstu.

Dostęp do opisów sprawdzono 25.12.2026; nie odtwarzano nagrań. Materiały rosyjskojęzyczne i słowackie uzupełnimy po znalezieniu wiarygodnego źródła odpowiedniego dla interpretacji wskaźników. Nie kopiuj materiałów, nie stosuj ich do indywidualnych decyzji i nie przenoś kryteriów kwalifikacji między krajami.

**Słownik:** ryzyko to odsetek osób, u których wystąpiło zdefiniowane zdarzenie w określonym okresie; udział to odsetek osób, które wykonały określoną czynność; mianownik to grupa, w stosunku do której dokonujemy obliczenia; różnica ryzyka jest wyrażana w punktach procentowych, a względna różnica odnosi się do ryzyka jednej grupy. Klucz i punktacja znajdują się w osobnym pliku prowadzącego.
