# 14.7 — Zdarzenie, dotarcie i następstwo: rozumienie różnicy między raportem a wynikiem

🧩 **Samodzielna praktyka formująca bez oceny** do modułu etyki, błędów i bezpieczeństwa. Wszystkie przykłady dotyczą papierowych plansz fikcyjnej wystawy oraz ich wersji. Nie opisują pacjentów, rzeczywistych zdarzeń zdrowotnych, badań, procedur, terapii ani zasad odpowiedzialności prawnej. Nie wykonujemy żadnych działań klinicznych ani kontaktu z rzeczywistymi osobami. Nie stosujemy naszej umownej tabeli do kwalifikowania rzeczywistych incydentów. Materiał do recenzji dydaktycznej; nie jest instrukcją raportowania w placówkach medycznych.

## Dlaczego opis zdarzenia nie przesądza o jego następstwie?

W ramach koncepcyjnych WHO dotyczących bezpieczeństwa pacjenta rozróżnia się sytuację stwarzającą możliwość niepożądanego zdarzenia, zdarzenie niedocierające do pacjenta, zdarzenie bez stwierdzonej szkody oraz zdarzenie, któremu towarzyszy szkoda. Niektóre różnice dotyczą etapu przebiegu, inne następstwa. Systemy uczenia się z raportów są przedmiotem odrębnych opracowań WHO i powinny służyć wyciąganiu uzasadnionych wniosków, nie tylko liczeniu wpisów. Nie odtwarzamy rzeczywistych przykładów klinicznych WHO, nie uczymy się reakcji medycznej ani postępowania w rzeczywistych sytuacjach. Zamiast tego używamy zamkniętego, dowolnie wymyślonego modelu dokumentacyjnego. Jego cel dydaktyczny to odróżnienie stwierdzenia, że pewna wersja planszy została błędnie przygotowana, od stwierdzenia, że dotarła na wystawę, a potem od stwierdzenia, że wystąpiła opisana konsekwencja.

W naszym fikcyjnym procesie autor planszy może zapisać jej lokalną kopię. Wybrany plik reprezentujemy wyłącznie kartką z numerem wersji. Miejscem docelowym jest tablica ekspozycji, nie osoba. Problemem może być wpisanie przedwcześnie wersji próbnej do papierowej kolejki ekspozycji, podczas gdy uzgodniona w scenariuszu wersja ma inny numer. Następstwo rozumiemy w bardzo wąski sposób: niezgodność podpisu widoczna na fikcyjnej tablicy. Nie oznacza ono szkody zdrowotnej, zagrożenia dla życia lub wartości moralnej. To tylko informacja o kolejnej części modelu.

Rozróżniamy trzy zmienne:

| Pole | Pytanie |
|---|---|
| Z | Czy w karcie potwierdzono zdarzenie polegające na niezgodnym wybraniu wersji? |
| D | Czy niezgodny wybór dotarł do docelowego miejsca ekspozycji? |
| N | Czy wykazano określone następstwo w docelowej ekspozycji? |

Dla każdej zmiennej oznaczamy T – potwierdzenie, N – jawnie stwierdzony brak, B – brak informacji. Uwaga: aby odróżnić pole N od wartości N, w tabelach stosujemy nazwę pola „następstwo”. Dla niezgodnego wyboru, który nie dotarł na ekspozycję, z definicji nie możemy opisać następstwa w tej ekspozycji jako rzeczywiście zaistniałego w wyniku tego wyboru. Nie wynika z tego, że w całej historii projektu nie występowały inne skutki, np. ponowne przygotowanie kartki. Tych innych następstw nie obejmujemy definicją w tym ćwiczeniu.

Jeśli karta potwierdza niezgodny wybór i jego dotarcie, ale nie opisuje następstwa, pozostaje ono B. Nie można automatycznie uznać, że nie wystąpiło. Gdy nie potwierdzono zdarzenia, nie budujemy historii jego dalszego przebiegu wyłącznie na podstawie możliwości. W tym modelu stosujemy własne nazwy: H – opisana możliwość bez zdarzenia, P – zdarzenie przed dotarciem, D0 – dotarcie z potwierdzonym brakiem określonego następstwa, D1 – dotarcie z potwierdzonym następstwem, D? – dotarcie z brakiem danych o następstwie. Osobno U oznacza przebieg nierozstrzygnięty, gdy nie można ustalić dotarcia. Są to symbole dydaktyczne, nie klasyfikacja prawna czy ryzyka zdrowotnego.

## 📝 Przykład rozwiązany W

W1: w papierowym katalogu dostępne są dwie podobnie nazwane wersje. Karta wprost stwierdza, że nie wybrano niezgodnej wersji. W2: wybrano niezgodną wersję, lecz w scenariuszu potwierdzono, że nie trafiła na tablicę. W3: niezgodna wersja trafiła na tablicę, ale zawierała identyczny podpis jak wersja uzgodniona; karta potwierdza brak określonego następstwa. W4: niezgodna wersja dotarła na tablicę i spowodowała widoczną niezgodność podpisu. W5: wiadomo, że niezgodna wersja dotarła, ale jej treści w ekspozycji nie opisano.

| Karta | Z | D | Następstwo | Kategoria modelowa |
|---|---|---|---|---|
| W1 | N | N | N | H |
| W2 | T | N | N | P |
| W3 | T | T | N | D0 |
| W4 | T | T | T | D1 |
| W5 | T | T | B | D? |

W1 opisuje możliwość, ale karta zaprzecza zaistnieniu danego zdarzenia. W2 i W3 nie mają określonego następstwa w ekspozycji, lecz różnią się etapem: W2 nie dotarło, W3 dotarło. Nie należy łączyć obu kart pod jednym hasłem „nic się nie wydarzyło”, ponieważ obie opisują dokonany niezgodny wybór. W5 nie jest równoważne W3: brak danych o następstwie nie jest potwierdzeniem jego braku. Kolejność kategorii nie służy punktacji szkody; model nie zawiera skali nasilenia, oceny osoby ani przyczyn. Jednostkami są wyłącznie papierowe zdarzenia i raporty o nich.

```mermaid
flowchart TD
 Z["📝 Czy zdarzenie potwierdzone?"] -->|N: możliwość opisana| H["H: brak zdarzenia"]
 Z -->|T| D["Czy dotarło na tablicę?"]
 Z -->|B| U["U: nierozstrzygnięte"]
 D -->|N| P["P: przed dotarciem"]
 D -->|B| U
 D -->|T| N["Czy następstwo potwierdzone?"]
 N -->|N| D0["D0: brak wskazanego następstwa"]
 N -->|T| D1["D1: następstwo potwierdzone"]
 N -->|B| DU["D?: brak informacji"]
```

Alternatywa: najpierw ustal, czy zdarzenie zostało potwierdzone, później czy dotarło do ekspozycji, następnie czy określone następstwo opisano. Brak danych na dowolnym etapie zachowaj jako brak, nie jako domniemaną odpowiedź. To drzewo jest wyłącznie klasyfikacją fikcyjnych kart.

## 🔎 Stacje praktyczne A–F

Przygotuj dla każdej stacji tabelę i krótkie zdania. Nie uzupełniaj jej danymi z rzeczywistych zdarzeń, nie podejmuj żadnego działania dotyczącego ludzi. W odpowiedzi zachowuj zdania źródłowe, informacje obliczone i kwestie nierozstrzygnięte jako trzy różne elementy.

### A. Cztery wpisy, cztery statusy

A1 opisuje podobne etykiety, lecz potwierdza wybór zgodny z uzgodnieniem. A2 opisuje niezgodny wybór, który według karty nie dotarł. A3 opisuje niezgodny wybór, który dotarł; podpis był zgodny z uzgodnieniem, co potwierdzono. A4 opisuje niezgodny wybór, dotarcie i niezgodny podpis. Wypełnij pola Z, D i następstwo, nazwij cztery kategorie. Wyjaśnij różnicę między A1 i A2 oraz między A2 i A3, nie używając oceny typu „drobne” czy „poważne”. Wskaż, która z kart opisuje rzeczywiście widoczne następstwo. Napisz jedno zdanie, które poprawnie informuje, że A2 i A3 różnią się historią mimo potwierdzonego braku niezgodnego podpisu w obu kartach. Nie wprowadzaj rzeczywistych przykładów klinicznych.

### B. Brak wpisu na różnych etapach

B1 potwierdza niezgodny wybór, ale nie wiadomo, czy wersja dotarła na tablicę; brak informacji o następstwie. B2 potwierdza wybór i dotarcie, ale nie zna treści podpisu. B3 opisuje podobne etykiety, nie informując, czy wybór zgodny lub niezgodny wykonano. B4 potwierdza niezgodny wybór i brak dotarcia, lecz dokument nie opisuje innych następstw przygotowania wersji. Oznacz trzy pola. W B4 uwzględnij zawężoną definicję następstwa w ekspozycji. Wyjaśnij, dlaczego B1 i B2 nie mogą być połączone w jedną klasę potwierdzonego dotarcia. Dlaczego B3 nie jest automatycznie H? Napisz osobno trzy pytania wyłącznie o brakujące informacje w tych kartach – o wybór, dotarcie i podpis – bez proponowania działań wykonawczych.

### C. Dwie wersje tej samej historii

Karta C-v1 potwierdza niezgodny wybór i dotarcie, ale nie zawiera informacji o podpisie. Karta C-v2, jawnie oznaczona jako opis tego samego zdarzenia, uzupełnia potwierdzony fakt: podpis na tablicy był zgodny. W odrębnym scenariuszu D-v1 ma identyczną strukturę jak C-v1, a D-v2 uzupełnia informację, że podpis był niezgodny. Zapisz klasy w obu wersjach obu kart. Czy powstały cztery różne zdarzenia, czy dwie historie w dwóch wersjach? Wyjaśnij, dlaczego zmiana statusu następstwa w uzupełnionym raporcie nie musi oznaczać nowego zdarzenia. Podpisz pierwotne i uzupełnione wersje, nie poprawiając po cichu pierwszego wiersza. Co dokładnie wiadomo w C-v2 i D-v2, czego nie wiedzieliśmy w v1? Nie twórz dat ani przyczyn nieobecnych w zadaniu.

### D. Raport i mianownik

Fikcyjny organizer ma osiem potwierdzonych zdarzeń niezgodnego wyboru: trzy P, dwa D0, jedno D1, jedno D? i jedno U. Opisał też dwie sytuacje H, dla których potwierdzono brak zdarzenia. Oblicz liczbę zdarzeń, liczbę wszystkich kart i liczbę potwierdzonych dotarć (D0, D1, D?). Podaj liczbę potwierdzonych następstw oraz liczbę potwierdzonych braków następstwa wśród dotarć. Wyjaśnij, dlaczego u niektórych kart nie można rozstrzygnąć następstwa. Sporządź osobny opis dwóch mianowników: wszystkie potwierdzone zdarzenia oraz potwierdzone dotarcia. Jeżeli nie ma informacji o całkowitej liczbie wszystkich przygotowanych plansz, czy można obliczyć częstość niezgodnych wyborów w całym procesie? Uzasadnij bez wyznaczania progów lub wskaźników medycznych.

### E. Ta sama ekspozycja, odmienna droga

Karta E1 potwierdza niezgodny wybór przed ekspozycją, który nie dotarł, i osobny zgodny plik o właściwym podpisie na tablicy. E2 potwierdza, że niezgodna wersja dotarła na tablicę, podpis był identyczny z uzgodnionym. E3 potwierdza niezgodny wybór, dotarcie i widoczną niezgodność podpisu, potem w osobnym późniejszym zapisie opisano zgodny podpis. Porównaj stan końcowy trzech scenariuszy i klasy pierwotnego zdarzenia. Czy późniejsze poprawienie podpisu pozwala zamienić E3 na D0? Wyjaśnij różnicę między następstwem w chwili zdarzenia a późniejszym końcem historii. Przygotuj trzy neutralne zapisy zawierające zarówno wiersz pierwotny, jak i datownik umowny „później” tam, gdzie jest uzasadniony. Nie zakładaj poprawy samego procesu na podstawie poprawionego końca.

### F. Korekta raportu bez obwiniania

Autor plakatu zebrał A1–A4 i B1–B4, po czym napisał: „skoro w większości kart nie odnotowano niezgodnego podpisu, nie było żadnych problemów; niewypełnione pola są błędami pracowników”. Wskaż dwa odrębne błędy: zrównanie potwierdzonego braku następstwa z brakiem zdarzenia oraz przypisanie przyczyny niewypełnionym polom. Opracuj z tych ośmiu kart tabelę z klasami, zachowując B. Napisz trzyzdaniową poprawkę zawierającą potwierdzone zdarzenia przed dotarciem, dotarcia z różnymi następstwami i nierozstrzygnięte informacje. Nie oceniaj konkretnych postaci. Na końcu podaj pytanie edukacyjne: jakie brakujące pole decyduje o rozróżnieniu B1 a B2? Nie podawaj zaleceń rzeczywistego raportowania.

## 🎨 Wizualne materiały i literatura

[Autorski SVG](14_7_praktyka_zdarzenie_dotarcie_nastepstwo.svg) pokazuje rozgałęzienie kart W1–W5. [Autorski GIF](14_7_praktyka_zdarzenie_dotarcie_nastepstwo.gif) odsłania cztery fazy przez jeden czterosekundowy przebieg bez pętli. Tekstowy odpowiednik w tabeli W nie wymaga odtwarzania GIF. [Klucz](14_7_praktyka_zdarzenie_dotarcie_nastepstwo_klucz.md) i [12 pytań samosprawdzenia](14_7_praktyka_zdarzenie_dotarcie_nastepstwo_samosprawdzenie.gift) stanowią odrębne zasoby, bez oceny.

**H5P: NIEOPERACYJNA SPECYFIKACJA** – brak zweryfikowanego zgodnego lokalnego pakietu bogatego formatu w kursie. Nie zapisano fałszywego .h5p. Projekt do ewentualnego późniejszego wdrożenia:
1. Otwórz pole zdarzenia; przy W1 wybór H odsłania wyjaśnienie, że możliwość nie jest zdarzeniem.
2. Odkryj etap dotarcia W2/W3; poprawne rozróżnienie odsłania P i D0, pomyłka pokazuje brak równoważności obu historii.
3. Odsłoń następstwo W4/W5; odpowiedź „B to brak informacji” daje feedback, że brak nie jest potwierdzonym zerem.
4. Przejdź do korekty C-v1/C-v2, rozpoznaj jedno zdarzenie w dwóch wersjach; feedback wskazuje wspólny identyfikator.
5. Zadanie końcowe: napisz neutralną korektę raportu F, porównaj z kluczem. Nie ma czasu odpowiedzi, dźwięku, migotania ani oceny; alternatywa w pełnym tekście A–F i kolejnych nieruchomych fazach SVG. GIF samodzielny; nie twierdzimy, że działa jako H5P lub Moodle.

Źródła pierwotne: [WHO Conceptual Framework for the International Classification for Patient Safety](https://www.who.int/publications/i/item/WHO-IER-PSP-2010.2); [WHO Incident reporting and learning systems](https://www.who.int/teams/integrated-health-services/patient-safety/research/incident-reporting-and-learning-systems). Wykorzystano ogólne rozróżnienia pojęciowe, bez przykładów i procedur klinicznych.

Publiczne multimedia (sprawdzenie metadanych 27.12.2026; bez pełnego odtworzenia ani powielania):
1. Rzecznik Praw Pacjenta, [Panel 2 Raportowanie zdarzeń niepożądanych](https://www.youtube.com/watch?v=7dqT_ihAoME), 23.09.2025, PL. Pytanie: dlaczego sam raport nie jest synonimem następstwa?
2. AfCOP, Elom Hillary Otchi, [Patient Safety Incidents: Reporting – Learning – Safety Culture](https://www.youtube.com/watch?v=g6YhU6tlw_o), opis EN, Ghana/Afryka, opublikowany ok. dziewięć miesięcy przed sprawdzeniem, dokładna data niepotwierdzona. Pytanie: dlaczego nie wolno domniemywać przyczyn braku raportu?
3. Regional Webinar Series on Patient Safety, [Patient Safety Programme, Incident Reporting & Learning](https://www.youtube.com/watch?v=Lpwz-I30D2s), opis EN, ok. sześć miesięcy przed sprawdzeniem, dokładny autor i data niepotwierdzone. Pytanie: czym różni się zbieranie opisów od uczenia się?

Nie potwierdzono odpowiednich relacji CZ/SK/RU/ZH/JA z jasnymi metadanymi. Nie dodano przypadkowych odsyłaczy. Grafiki są oryginalnym papierowym modelem, nie kopią źródeł.
