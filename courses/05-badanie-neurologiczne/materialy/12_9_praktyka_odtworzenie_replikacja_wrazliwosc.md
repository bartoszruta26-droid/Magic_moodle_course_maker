# 12.9. 🧩 Praktyka formująca: odtwarzalność analizy, replikacja, odporność i uogólnienie

**Powiązanie z programem:** moduł 12, temat 12.9 „Nowe i eksperymentalne metody diagnostyczne” – w szczególności pojęciowy kontekst walidacji nowych technologii. Cel: rozróżnienie czterech różnych pytań o jakość wniosku badawczego: ponowna analiza tego samego materiału, niezależne nowe dane, zmiana sposobu analizy i rozszerzenie kontekstu. 

**Bezpieczeństwo:** wszystkie przykłady to całkowicie fikcyjny konkurs archiwów papierowych. Nie dotyczą badań ludzi, obrazu medycznego, biomarkerów, procedur diagnostycznych, parametrów, urządzeń, danych zdrowotnych ani oceny technologii klinicznej. Nie wykonujemy żadnych rzeczywistych badań. Wnioski dotyczą wyłącznie jawnych tabel i opisów fikcji. Materiał nie jest oceniany.

## 📖 Cztery różne sposoby sprawdzania twierdzeń

Raport National Academies of Sciences, Engineering, and Medicine (NASEM) z 2019 r. rozróżnia odtwarzalność obliczeniową (reproducibility) oraz replikowalność (replicability). Pierwsza dotyczy uzyskania zgodnego wyniku z tych samych danych, sposobu analizy i warunków; druga — zgodności rezultatów odrębnych badań dotyczących tego samego pytania, z danymi pozyskiwanymi samodzielnie. Terminologia różni się między dziedzinami i dlatego zawsze warto zdefiniować używane słowa. W tym ćwiczeniu przyjmujemy jawnie konwencję NASEM. Uogólnienie (generalizability) dotyczy zasięgu wniosku poza badanym kontekstem. Z kolei odporność wniosku na zmianę uzasadnionych założeń analizy jest pytaniem o jego wrażliwość, nie samym powtórzeniem identycznej analizy.

W nauce zgodność przy ponownym przeliczeniu może ujawnić, że opisane obliczenia są wystarczająco kompletne, aby otrzymać poprzedni wynik. Nie oznacza automatycznie, że dobór materiału, interpretacja lub założenia były trafne. Replikacja może dostarczyć dodatkowego świadectwa na rzecz wniosku przy odrębnych danych, ale także nie potwierdza wszystkich warunków jego stosowania. Rozbieżność może wymagać wyjaśnień, nie stanowi sama w sobie dowodu błędu czy nieuczciwości. W ćwiczeniu nie oceniamy wiarygodności jakiejkolwiek realnej osoby lub pracy naukowej.

Wprowadzamy umowne nazwy:
- **O – odtworzenie:** ten sam materiał D0 i ta sama jawna reguła R0;
- **R – replikacja:** odrębnie utworzony materiał D1 i ta sama kwestia badawcza;
- **W – wrażliwość:** ten sam materiał i porównanie wyniku przy R0 z wynikiem pod zmienioną regułą R1;
- **U – uogólnienie:** pytanie, czy wniosek dotyczy innego rodzaju katalogu lub warunków niż te, które opisano.

| Pytanie | Materiał | Reguła | Co się sprawdza? |
|---|---|---|---|
| O | ten sam | ta sama | zgodność ponownej analizy |
| R | odrębny | porównywalna, to samo pytanie | zgodność w nowych danych |
| W | ten sam | alternatywna | zależność wniosku od wyboru reguły |
| U | inny kontekst | jawnie określona | zakres przenoszenia wniosku |

Pytania mogą się nakładać. Niezależne badanie w nowym kontekście może jednocześnie dotyczyć replikacji oraz uogólnienia. Nie trzeba przypisywać każdej aktywności tylko jednej litery. Ważne, żeby odróżnić jej cel od rzeczywiście dostępnego wyniku. 

```mermaid
flowchart TD
 D["Materiał i reguła"] --> O["O: ten sam materiał, ta sama reguła"]
 D --> R["R: odrębny materiał, to samo pytanie"]
 D --> W["W: ten sam materiał, zmieniona reguła"]
 O --> U["U: zakres wniosku"]
 R --> U
 W --> U
```

Alternatywa: najpierw ustal materiał, pytanie i regułę. Odróżnij analizę na tych samych danych, dane niezależne i zmianę reguły. Na końcu rozważ, czy rzeczywiście sprawdzono inny kontekst. Żaden wynik nie rozstrzyga wszystkich czterech kwestii bez dodatkowych informacji.

![Cztery sposoby sprawdzania twierdzeń](../assets/12_9_praktyka_mapa_odtworzenie_replikacja.svg)

## 🛠️ Rozwiązany przykład

W fikcyjnym muzeum postawiono pytanie „jaka część kolorowych plakatów spełnia jawnie określony warunek”. Zasada R0 oznacza przyjmowanie tylko plakatu, którego opis zawiera jednocześnie symbol K i L. Zasada R1 oznacza przyjmowanie plakatu z przynajmniej jednym z tych symboli. Symbole są umowne, nie są wskaźnikami zdrowotnymi.

| Plakat D0 | K | L |
|---|---|---|
| A | tak | tak |
| B | tak | nie |
| C | nie | tak |
| D | nie | nie |
| E | tak | tak |
| F | tak | nie |

Według R0 spełnia warunek A oraz E. Dla tej kolekcji odpowiedź brzmi 2/6. W innym egzemplarzu tabeli W0, będącym dokładną kopią D0 z zachowanymi identyfikatorami, przy R0 otrzymujemy również 2/6. To odtworzenie obliczenia, lecz nie odrębna obserwacja zjawiska. Nie powinno się twierdzić, że sześć kopii stanowi sześć nowych plakatów.

Z D0 i R1 otrzymujemy A, B, C, E, F, a więc 5/6. To pytanie o wrażliwość wyniku na definicję. Nie jest ono odtworzeniem analizy R0, ponieważ celowo zmieniono regułę. W osobnym archiwum D1 znaleziono sześć innych plakatów, których opis został przygotowany niezależnie w fikcyjnej narracji; według R0 trzy spośród nich zawierają oba symbole. Takie odrębne dane odpowiadają pytaniu o replikację, ale nie rozstrzygamy statystycznej zgodności 2/6 i 3/6. Nie znamy niepewności, nie określono też kryterium podobieństwa wyniku. 

Fikcyjna gazeta twierdzi następnie, że dwa opisy plakatów pozwalają wyciągać identyczne wnioski o medale wystawowe. Medale stanowią inny rodzaj katalogu, nie obejmuje ich opisane pytanie. To problem zakresu uogólnienia, a nie zwykłego ponownego przeliczenia tabel. Właściwa notatka brzmi: „D0 odtworzono przy R0; porównano R0 i R1 dla D0; istnieje niezależny zestaw D1 w tym samym temacie, ale nie określono zgodności w sensie statystycznym. Brak danych o medalach”.

## 📝 Praca samodzielna na pięciu stacjach

W kartach poniżej odczytuj wyłącznie podane informacje. Żadna czynność nie wymaga pozyskiwania rzeczywistych danych ani pracy na realnych technologiach.

### A. Dokładna kopia i ponowne opracowanie

W zespole archiwalnym D0 zawiera plakaty A, B, C i D; według R0 warunek opisowy spełniają A i D. Inny zespół otrzymał dokładną kopię D0 i przy dokładnie tej samej regule wskazał A oraz D. Trzeci zespół otrzymał D0, ale przy zmienionej regule R1 wskazał A, B oraz D. Czwarty zespół otrzymał D2, które jest kopią D0 z przemianowanymi identyfikatorami M, N, O, P; jawna tabela zamiany A→M, B→N, C→O, D→P. Przy R0 wskazano M oraz P.

Ustal, które przypadki badają odtworzenie analizy, który wrażliwość na regułę, a który w ogóle jest tylko reprezentacją już istniejącego materiału dostosowaną do innej nomenklatury. W szczególności wyjaśnij, czy różne nazwy identyfikatorów w D2 wskazują nową niezależnie utworzoną próbę. Przygotuj krótką etykietę „dane oryginalne/kopia/odrębne dane” dla każdej sytuacji. Nie traktuj liczby zespołów jako liczby niezależnych źródeł materiału. Wskaż, o jakiej właściwości wniosku nie mówi nawet pełna zgodność drugiego i czwartego zestawienia.

### B. Niezależny materiał, lecz inne pytanie

Fikcyjna kolekcja G0 zawiera plakaty z pierwotnego archiwum. Postawione pytanie dotyczy tego, czy plakat spełnia jednocześnie dwie umowne cechy brzegowe K i L. Zbiór G1 to odrębna kolekcja niezależnie opisana przez innego narratora, z analogicznym pytaniem i porównywalną regułą. Zbiór G2 jest także niezależny, lecz jego pytanie brzmi, czy na plakatach widnieje symbol M, który nie pojawia się w definicji K i L. Dla każdego z trzech zbiorów redaktor podaje wynik 4/8.

Określ, które zestawienia dotyczą próby replikacji pierwotnego pytania. Czy identyczny odsetek w G2 wystarczy, żeby uważać go za potwierdzenie wyniku G0? Opisz znaczenie niezależnego materiału i wspólnego pytania jako dwóch osobnych warunków. Czy sama zgodność 4/8 dla G0 i G1 dowodzi trafności całej koncepcji plakatu? W zadaniu nie znamy reprezentatywności, jakości opisów ani niepewności, więc wniosek powinien pozostać opisowy. Napisz dwa zdania do gazety, która pomyliła wspólny wynik liczbowy z identycznym znaczeniem.

### C. Zmiana reguły, wynik ten sam i inny

W archiwum J0 zastosowano R0 „K oraz L”, R1 „K lub L (co najmniej jedno)” i R2 „K oraz L oraz brak M”.

| ID | K | L | M |
|---|---|---|---|
| J1 | + | + | − |
| J2 | + | + | + |
| J3 | + | − | − |
| J4 | − | + | − |
| J5 | − | − | − |
| J6 | − | − | + |

Odszukaj zestawy identyfikatorów dla R0, R1 i R2. Porównaj ich liczność i przynależność konkretnych kart. Ustal, czy zmiana reguły przy tym samym zbiorze tworzy odrębne dane. Wymyśl jeszcze regułę R3 „K i nie L lub L i nie K”. Pokaż, że może dawać identyczną liczbę kart jak R0, lecz nie te same identyfikatory. R3 jest tylko umowną alternatywą katalogową, nie twierdzeniem o rzeczywistej metodzie. Wyjaśnij, czego nie możemy powiedzieć o odporności wniosku, jeżeli porównamy tylko liczby końcowe bez kategorii i identyfikatorów. 

### D. Inny kontekst i granica uogólnienia

W fikcyjnym projekcie P0 zaobserwowano w określonym katalogu dużych plakatów, że cztery spośród ośmiu spełniają R0. P1 powstało jako niezależne opracowanie innego katalogu dużych plakatów i także daje 4/8. P2 obejmuje katalog miniaturowych pocztówek. Zapisano dla niego 1/8 przy takiej samej nominalnej regule. Jednak w P2 nie podano, czy wszystkie symbole były równie czytelne jak na dużych plakatach. 

Porównaj P0 i P1: czy chodzi o odtworzenie na tych samych danych, czy o próbę replikacji? Następnie porównaj P0 i P2. Który zestaw wprowadza inny kontekst? Czy wynik P2 jest automatycznie dowodem nieprawdziwości wcześniejszego wyniku? Wypisz dwa pytania o porównywalność zakresu, nie proponując rzeczywistych testów ani parametrów technologii. Przygotuj wniosek ograniczony do tego, co odczytano. 

### E. Krytyka zbyt szerokiego podsumowania

W fikcyjnej notatce prasowej czytamy: „Wynik J0 został przeliczony przez trzy zespoły z kopii tej samej tabeli. Dlatego wynik metody został niezależnie zreplikowany trzykrotnie i dotyczy wszystkich możliwych katalogów. Gdy inna reguła dała odmienny rezultat, oznaczało to, że autorzy poprzedniej wersji kłamali”.

Rozdziel zdanie na fakty, twierdzenia niewynikające ze źródła i nieuzasadnione przypisania zamiaru. Przygotuj trzy odrębne zdania:
1. o odtworzeniu na pierwotnym materiale;
2. o tym, czego potrzeba do rozpoznania próby replikacji na odrębnych materiałach, bez przeprowadzania rzeczywistych badań;
3. o statusie wniosku w zmienionej regule i możliwym zakresie uogólnienia. 
Na koniec wyjaśnij, dlaczego różnica wyniku pod zmienioną regułą nie jest dowodem, że ktoś działał nieuczciwie. Wymyśl krótki neutralny podpis dla niezgodnego wyniku, pozostawiający możliwość zbadania przyczyny przez właściwy zespół bez wyciągania wniosku o osobie.

## 🎞️ Powtórzenie H5P

[Mapa O/R/W/U](../h5p/12_9_praktyka_mapa_odtworzenie_replikacja.h5p): cztery pola odkrywane, cztery slajdy, opcjonalna jednorazowa czterosekundowa animacja, trzy pytania i informacje zwrotne. Pełny tekst i SVG zastępują odtwarzanie. Nie testowano renderowania w Moodle.

[Klucz](12_9_praktyka_odtworzenie_replikacja_wrazliwosc_klucz.md) i [samotest](12_9_praktyka_odtworzenie_replikacja_wrazliwosc_samotest.md).

## 📚 Źródła i materiały

- NASEM, [Reproducibility and Replicability in Science – raport, 2019](https://www.nationalacademies.org/read/25303/chapter/4), EN; definicje i granice.
- [NASEM Highlights](https://nap.nationalacademies.org/resource/25303/R%26R.pdf), 2019, EN; zarys pojęć. 

Publiczne multimedia (zweryfikowane metadane; odtwarzania i licencji do kopiowania nie potwierdzono):
- Miguel Ángel Martínez Beneito, Sociedad Española de Bioestadística, [Mi investigación no es reproducible ¿debería estar preocupado?](https://www.youtube.com/watch?v=hwXr9aaXyEk), ES, 03.01.2022, wykład metodologiczny, Hiszpania.
- Gonzalo Arrondo, Universidad de Navarra, [La replicabilidad de resultados, clave para la calidad de la investigación](https://www.youtube.com/watch?v=Fysx-LBu6K4), ES, 09.03.2018, materiał popularnonaukowy, Hiszpania.
- National Academies Press, [interactive quiz: reproducibility & replicability](https://nap.nationalacademies.org/resource/25303/interactive/quiz/quiz.html), EN, materiały raportu 2019, quiz dydaktyczny, USA. Nie kopiujemy quizu, wykorzystujemy wyłącznie definicje.
