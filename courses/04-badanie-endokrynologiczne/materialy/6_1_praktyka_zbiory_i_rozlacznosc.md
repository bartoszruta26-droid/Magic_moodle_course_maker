# 6.1 🧩 Praktyka formująca: alternatywy zgodne z opisem i granice rozłączności

Materiał samodzielny, nieoceniany, do modułu 6, temat 6.1: wprowadzenie do rozumowania różnicowego. Ćwiczymy logikę zbiorów na papierowych kartach fikcyjnych obiektów. Nie są to dane medyczne, symptomy, rozpoznania ani kryteria badań. Żaden zbiór nie oznacza grupy chorych, a żaden symbol nie jest progiem klinicznym. Wykonanie ćwiczeń nie wymaga i nie upoważnia do wykonywania procedur, badań ani indywidualnej oceny zdrowia.

## 🎯 Cel

Uczestnik odróżnia możliwość współwystępowania od rozłączności alternatyw, część wspólną od sumy, dopełnienie od braku informacji, a także jedyność zgodnej opcji w zadanym modelu od dowodu, że model obejmuje wszystkie możliwości. Potrafi przygotować czytelną tabelę relacji między kartami, wskazać kontrprzykład dla zbyt silnego twierdzenia, a na końcu opisać granicę wniosku. Są to kompetencje przydatne przy krytycznym czytaniu uporządkowanych opisów, lecz nie zastępują kompetencji medycznych. Wykonuj zadania indywidualnie, na kartce, bez rzeczywistych dokumentów.

## 📖 Pojęcia: zbiory i język alternatyw

Zbiór jest kolekcją elementów zdefiniowanych w danym modelu. Jeżeli A zawiera karty z gwiazdką, a B karty z trójkątem, ta sama karta może należeć do obu zbiorów. Nie należy zakładać, że zbiory są rozłączne tylko dlatego, że mają inne nazwy. W tabeli dwóch kategorii A i B mogą pojawić się cztery kombinacje: tylko A, tylko B, A i B równocześnie, żadna z nich. Rozłączne są wtedy cztery pola tabeli, a niekoniecznie pierwotne zbiory A i B. Rozróżnienie jest ważne, ponieważ można przygotować wyczerpującą klasyfikację dokumentów poprzez kombinacje cech, nie twierdząc, że same cechy się wykluczają.

Jeżeli w umowie znamy cały zbiór U kart, suma A ∪ B obejmuje karty należące do co najmniej jednego z tych zbiorów. Iloczyn A ∩ B obejmuje karty należące do obu. Różnica A minus B obejmuje tylko A bez B. Dopełnienie A w U jest zbiorem kart z U, które nie należą do A. Zapis „brak danych o przynależności” nie jest równoważny stwierdzeniu „karta nie należy do A”. Dlatego w odczycie niepełnej dokumentacji możemy potrzebować trzeciego oznaczenia: T (potwierdzono członkostwo w danym fikcyjnym modelu), N (potwierdzono brak członkostwa), B (brak rozstrzygającej informacji).

| Stan A | Stan B | Wniosek przy kompletnych etykietach |
|---|---|---|
| T | T | obie cechy, część wspólna |
| T | N | tylko A |
| N | T | tylko B |
| N | N | żadna, dopełnienie sumy |
| T | B | na pewno w sumie; część wspólna nieustalona |
| N | B | na pewno poza częścią wspólną; suma nieustalona |
| B | B | przynależność do sumy i części wspólnej nieustalona |

Przy dwóch pełnych etykietach obowiązuje klasyczna, dwuwartościowa logika. Gdy wprowadzamy B, nie tworzymy nowego stanu rzeczy; opisujemy niepełną wiedzę o karcie. Taka tabela nie jest zbiorem kryteriów diagnostycznych. Nie wolno zamieniać abstrakcyjnych etykiet na rzeczywiste choroby lub wyniki.

Pojęcie „jedyna opcja” wymaga też ustalenia zakresu porównania. Jeżeli sprawdziliśmy trzy kartonowe pudełka i tylko jedno spełnia opis, możemy wskazać jedyne zgodne pudełko spośród tych trzech. Nie wynika z tego, że w innych pokojach nie ma pudełka o takich samych cechach. Możliwość nie dowodzi istnienia; zgodność z opisem nie jest potwierdzeniem rzeczywistego mechanizmu. W ćwiczeniach wolno twierdzić wyłącznie to, co zostało zdefiniowane przez kartę i zakres.

## 🗺️ Diagram i materiały

[Autorska infografika SVG](6_1_praktyka_zbiory_i_rozlacznosc.svg) • [Interaktywny H5P](../h5p/6_1_praktyka_zbiory_i_rozlacznosc.h5p) • [Klucz do ćwiczeń](6_1_praktyka_zbiory_i_rozlacznosc_klucz.md) • [Samosprawdzenie GIFT – odczyt tekstowy, bez importu](6_1_praktyka_zbiory_i_rozlacznosc_samosprawdzenie.gift).

```mermaid
flowchart TD
 U["U: sześć kart"] --> A["tylko A: 2"]
 U --> C["A i B: 1"]
 U --> B["tylko B: 2"]
 U --> N["żadna: 1"]
 A --> S["A lub B: 5"]
 C --> S
 B --> S
```

Alternatywa tekstowa: sześć kart rozdzielamy do czterech nieprzecinających się pól o liczebnościach 2,1,2,1; pięć kart należy do sumy A i B, jedna do części wspólnej. H5P otwiera cztery punkty mapy; cztery fazy przedstawiają kolejne pola, animacja trwa jednorazowo cztery sekundy, dwa pytania dają feedback. Możesz pominąć ruch i korzystać z tekstu oraz nieruchomych slajdów. Pakiet treści wymaga bibliotek i późniejszego sprawdzenia działania w Moodle.

## ✍️ Przykład rozwiązany W: te same liczebności zbiorów, inne wspólne elementy

Na stoliku leży sześć ponumerowanych kart. W modelu W1 zbiór A = 1,2,3, B = 3,4,5. Karta 6 nie ma żadnej z cech. Krok pierwszy: wypisz część wspólną (3). Krok drugi: odczytaj tylko A (1,2) i tylko B (4,5). Krok trzeci: połącz te trzy rozłączne pola; dostajesz pięć kart w sumie, bez podwójnego policzenia karty 3. Krok czwarty: w dopełnieniu sumy zostaje karta 6. Zapisz 3+3−1=5, a nie 6. Oznaczenia liczbowe są identyfikatorami, nie wartościami cechy.

W modelu W2 A = 1,2,3, B = 1,2,4. Mamy po trzy karty w A i B, tak samo jak w W1, ale część wspólna zawiera dwie karty. Suma liczy cztery, a nie pięć. Dopełnienie obejmuje karty 5 i 6. Sam fakt, że w obu modelach A i B mają po trzy elementy, nie rozstrzyga, czy to te same karty. Poprawnym pytaniem jest „które karty należą jednocześnie do A i B?”. Wymaga ono powiązania etykiety z konkretną kartą.

W trzeciej wersji jest sześć kart i znamy jedynie ich etykiety A: 1,2,3 należą, pozostałe nie. W B potwierdzono 3 i 4; dla kart 5 i 6 brak informacji; 1 i 2 na pewno nie należą do B. Część wspólna zawiera dokładnie kartę 3. Suma na pewno zawiera 1,2,3,4, może także zawierać 5 i 6. Jej liczebność na podstawie tych danych leży w zbiorze możliwości 4,5,6. Nie zapisujemy arbitralnie 4 jako wyniku, ani nie uznajemy kart nieoznaczonych za obiekty na pewno poza B. To dobry sposób ćwiczenia zakresu twierdzeń bez rzeczywistego zastosowania klinicznego.

## 🔎 Sześć zadań samodzielnych

### A. Cztery pola tabeli

Na kartce oznacz osiem fikcyjnych obiektów K1–K8. A zawiera K1,K2,K4,K6; B zawiera K2,K3,K4,K7. Utwórz tabelę czterech pól: tylko A, obie etykiety, tylko B, żadna. W każdym polu wpisz identyfikatory i liczebność. Następnie zapisz sumę i część wspólną wraz z dopełnieniem sumy. Wytłumacz partnerowi, dlaczego 4+4 nie daje ośmiu różnych członków sumy. Bez zmiany etykiet rozdziel karty do dwóch rzędów oznaczonych „w sumie” i „poza sumą”. Czy każda karta znalazła się dokładnie w jednym rzędzie?

### B. Alternatywa zwykła a dokładnie jedna

Zbiory w nowej talii sześciu kart P1–P6: X = P1,P3,P5; Y = P3,P4,P5. Trzy osoby opisują warunek selekcji: A mówi „X lub Y”; B mówi „dokładnie jeden z X lub Y”; C mówi „X i Y”. Zapisz osobno, które karty wybiera każda, i policz ich liczebność. Jeśli instrukcja „lub” nie zawiera dodatkowego ograniczenia, przyjmij zwykłą alternatywę w logicznym sensie. Porównaj z potocznym użyciem „albo”, które może być niejednoznaczne. Zaproponuj komunikat jednoznaczny dla każdej osoby i sprawdź, czy karta P5 pojawia się na listach A, B i C.

### C. Brak danych nie jest brakiem cechy

Oznacz sześć kart R1–R6 w tabeli:

| karta | A | B |
|---|---|---|
| R1 | T | T |
| R2 | T | B |
| R3 | N | T |
| R4 | N | B |
| R5 | B | N |
| R6 | B | B |

Dla każdej karty wpisz status „na pewno”, „na pewno nie”, „nieustalone” dla sumy i części wspólnej. Oblicz najmniejszą i największą możliwą liczebność obu zbiorów bez wymyślania brakujących danych. Rozważ, czy jednoczesna największa suma i największa część wspólna są możliwe w tej tabeli. Dla uzasadnienia wybierz hipotetyczne uzupełnienia braków; oznacz je jako wariant, a nie fakt. Przeformułuj stwierdzenie „w R4 nie występuje B” tak, aby pozostawić rzeczywiście nieustalony status.

### D. Zgodność opcji i warunek wyczerpania

W ćwiczeniu pudełkowym opis obiektu mówi jedynie „ma kształt koła i zawiera napis Z”. Lista katalogu podaje cztery możliwości:

| opcja | koło | napis Z |
|---|---|---|
| D1 | T | N |
| D2 | T | T |
| D3 | N | T |
| D4 | T | B |

Na potrzeby ćwiczenia etykiety opisują zgodność z żądaną cechą, nie prawdopodobieństwo. Podziel opcje na te jawnie zgodne z opisem, te sprzeczne z co najmniej jedną informacją i nierozstrzygnięte. Następnie dopisz fikcyjną pozycję D5, której obie etykiety to T. Czy D2 nadal jest jedyną jawnie zgodną opcją? Czy pojawienie się nowej możliwości zmieniło cechy D2? Wyjaśnij różnicę między rozszerzeniem listy i zmianą informacji o poszczególnej karcie. Nie sugeruj żadnej czynności wobec rzeczywistego człowieka.

### E. Dwie wersje listy i audyt nazw

Zbiór U obejmuje S1–S7. Wersja V1: M = S1,S3,S5,S7; N = S2,S3,S5. Wersja V2: M = S1,S3,S5,S7; N = S1,S2,S7. Zapisz osobno cztery pola dla V1 i V2. Czy same liczebności M, N oraz sumy i części wspólnej wystarczą do ustalenia, czy któraś karta zmieniła etykietę? Wskaż karty, dla których zmienił się status N. Wyjaśnij, dlaczego protokół z jednym zdaniem „liczebności bez zmian” byłby niepełny, mimo że jest prawdziwy. Dopisz cel protokołu, określ wersję oraz przedstaw minimalne uzupełnienie w zdaniu sprawdzalnym przez drugą osobę.

### F. Kontrprzykład na własnych kartach

Przygotuj dziesięć kart T1–T10. Zbuduj dwa modele, w których P i Q mają po cztery elementy. W pierwszym modele mają być rozłączne i nie pokrywać całej talii; w drugim mieć część wspólną złożoną z trzech kart. Wypisz oba przykłady, oblicz sumy, a potem sprecyzuj, jakie twierdzenie o liczebności jest obalone przez Twoją konstrukcję. Następnie sprawdź, czy w dowolnym schemacie dwóch czteroelementowych zbiorów w dziesięciu kartach suma może liczyć jedenaście. Uzasadnij nie tylko odwołaniem do skończonej talii, lecz też wskazaniem, ile elementów maksymalnie da się uzyskać, gdy nie ma wspólnych kart. Pokaż partnerowi opis tekstowy i poproś o odtworzenie przykładu bez grafiki.

## 📚 Źródła i multimedia

- [OpenStax Contemporary Mathematics, 1.4 Set Operations with Two Sets](https://openstax.org/books/contemporary-mathematics/pages/1-4-set-operations-with-two-sets), Rice University, EN, 2023 – definicje sumy, przecięcia, dopełnienia.
- [OpenStax, 2.3 Constructing Truth Tables](https://openstax.org/books/contemporary-mathematics/pages/2-3-constructing-truth-tables), EN, 2023 – alternatywa w logice klasycznej.
- [ZPE, Iloczyn i suma przedziałów liczbowych – sprawdź się](https://zpe.gov.pl/a/sprawdz-sie/D1BKe24Jh), PL, data niepotwierdzona, interaktywne ilustracje i ćwiczenia; rozważ diagramy zbiorów, nie przenoś wartości do medycyny.
- [Khan Academy, Intersection and union of sets](https://en.khanacademy.org/math/engageny-alg2/alg2-4/alg2-4a-venn-probability-rules/v/intersection-and-union-of-sets), EN, data niepotwierdzona, lekcja wideo o przecięciu i sumie.
- [Khan Academy, Intersection and union of sets, materiał klasy 11](https://en.khanacademy.org/math/ka-math-class-11/x0419e5b3b578592a%3Asets-ncert-new/x0419e5b3b578592a%3Auntitled-1203/v/intersection-and-union-of-sets-indian-accent), indyjski kontekst edukacyjny, EN, data niepotwierdzona; porównaj oznaczenia.
- [Khan Academy, Properties of Intersection of sets](https://www.khanacademy.org/math/10th-grade-math-foundations/x6c7b196f1c375936%3Adata-and-probability/x6c7b196f1c375936%3Asets-and-subsets-and-the-union-and-intersection-of-sets-using-venn-diagrams-vii-q2-cs4/v/properties-of-intersection-of-sets), EN, data niepotwierdzona, lekcja wideo o własnościach części wspólnej.

Zweryfikowano publiczne opisy i adresy 26.12.2026; nie odtwarzano nagrań, nie potwierdzono licencji każdego nagrania, nie kopiowano grafik ani wideo. Brak potwierdzonych odpowiednich materiałów CZ/SK/RU/ZH/JA oznacza ich pominięcie. Wszystkie wizualizacje tego ćwiczenia są oryginalne. To kursowa praktyka logiczna podlegająca recenzji dydaktycznej, a nie materiał kliniczny.
