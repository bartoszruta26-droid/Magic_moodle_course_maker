# 1.10. Dokumentacja medyczna — ćwiczenie edukacyjne: odniesienie notatki do fragmentu

> **Zakres:** samodzielny moduł niekliniczny przyporządkowany punktowi 1.10 planu kursu. Wszystkie eksponaty to wymyślone papierowe napisy. Nie opisują żadnej osoby, dziecka, opiekuna, dokumentacji zdrowotnej, stanu zdrowia ani zdarzenia medycznego. Nie jest to instrukcja prowadzenia dokumentacji medycznej, przepis prawny, procedura, sposób identyfikowania człowieka czy porada. Przed wykorzystaniem w rzeczywistym nauczaniu wymagana recenzja specjalisty. 

## 🎯 Co będziemy umieli?

Rozróżnimy treść fragmentu, jego miejsce, otoczenie słowne oraz wydanie źródła. Zobaczymy, że identyczna treść może wystąpić dwukrotnie w jednym tekście, a niezmieniony napis może zmienić położenie po dodaniu wiersza. Zbudujemy uzasadnienie odnoszące się do drukowanych kart, nie do domniemanej intencji ich autora. Odróżnimy komentarz o całym dokumencie od komentarza dotyczącego jednego wycinka. Wykażemy na konkretnym kontrprzykładzie, dlaczego jeden rodzaj oznaczenia nie wystarcza do rozstrzygnięcia każdego problemu.

Uczymy się samodzielnego rozumowania o zapisach, istotnego dla umiejętności czytania materiałów kursowych. Nie ćwiczymy wypełniania kart osób. Nie stosujemy rzeczywistych dokumentów. W całym rozdziale słowo „karta” oznacza jedynie wydruk z fikcyjnymi słowami, figurami lub kolorami. Pojęcia dotyczą relacji między tekstami, a nie prawa dostępu do danych. Nie przekazujemy żadnych wskazówek dotyczących dokumentacji zdrowotnej.

## 📚 Teoria: przedmiot odniesienia i jego opis

W3C opublikowało 23 lutego 2017 r. rekomendację Web Annotation Data Model. W tym modelu wyróżniane są m.in. treść adnotacji oraz zasób będący jej celem. Rozdział 4.2 opisuje różne sposoby określania części zasobu. Interesuje nas wyłącznie pojęciowa różnica pomiędzy wskazaniem na podstawie tekstu a wskazaniem na podstawie miejsca. Nie uczymy implementacji tego standardu, nie piszemy kodu, nie konfigurujemy aplikacji. Model W3C stanowi inspirację dla autorskiego materiału papierowego.

Notatka może mówić o całym wydruku albo odnosić się do jednego zdania. Tekst notatki niekoniecznie powtarza treść wskazanego zdania. W zdaniu „przy tym napisie brakuje symbolu” treścią notatki jest uwaga o napisie, nie sam napis. Jeżeli ten sam napis znajduje się w dwóch częściach strony, odbiorca potrzebuje dodatkowej informacji, aby rozstrzygnąć, której dotyczy uwaga. Wybór fragmentu i treść uwagi to dwie niezależne informacje. Komentarz może się zmienić przy zachowaniu tego samego fragmentu albo fragment może się zmienić przy zachowaniu komentarza.

TextQuoteSelector w modelu W3C może zawierać dokładny wycinek tekstu wraz z jego bezpośrednim otoczeniem. W naszym modelu papierowym odpowiada mu wskazanie poszukiwanego słowa oraz słowa bezpośrednio przed nim i za nim. Używamy jedynie prostych wymyślonych wyrazów. Jeżeli dwa miejsca mają te same sąsiednie słowa, nasza reguła nadal nie daje jednoznacznego wyniku. Nie wolno uznać pierwszego dopasowania za odpowiedź tylko dlatego, że znajduje się wcześniej.

TextPositionSelector wskazuje zakres na podstawie pozycji w zdefiniowanym ciągu. W rekomendacji W3C pozycje odnoszą się do znaków Unicode. Nasza papierowa gra używa zamiast znaków wyłącznie ponumerowanych słów. To świadome uproszczenie dydaktyczne, którego nie należy utożsamiać ze standardem. Każde słowo mieści się w jednej komórce. Numerację od zera lub od jednego musimy podać jawnie; w tym rozdziale liczymy od jednego. Gdy ktoś doda słowo na początku ciągu, wszystkie dalsze miejsca zmieniają numery, ale słowa mogą pozostawać dokładnie takie same.

Wydanie źródła oznacza w tym rozdziale konkretny wydruk, np. P albo Q. Nie zakładamy historycznej ciągłości dwóch wydań, o ile nie ma jej napisanej w treści zadania. To, że wydanie Q nosi podobny tytuł, nie dowodzi identyczności wszystkich fragmentów. W3C rozróżnia m.in. stan zasobu od sposobu wskazania jego części. Nasz papierowy kod wydania pozwoli badać tę różnicę bez użycia systemów elektronicznych.

| Pole | Co opisuje | Czego nie rozstrzyga samo |
|---|---|---|
| T — treść | dokładny ciąg znaków lub słów | które wystąpienie wybrano |
| P — pozycja | miejsce w ułożonym ciągu | czy treść jest taka sama w innym wydaniu |
| O — otoczenie | bezpośredni poprzednik i następnik | czy nie powtarza się cały wzór |
| W — wydanie | konkretną kartę, do której należą dane | czy komentarz ma uzasadnienie |

Wiersze tabeli nie są etapami żadnego zadania klinicznego. Są czterema współrzędnymi opisu fikcyjnej karteczki. Ich wzajemna zgodność daje możliwość wybrania miejsca na wydruku, lecz nawet doskonała zgodność nie dowodzi prawdziwości komentarza. Komentarz zawierający „ten kwadrat jest czerwony” może być błędny, choć miejsce wskazanego kwadratu jest jednoznaczne. Odniesienie można więc ocenić niezależnie od treści twierdzenia. 

![Cztery pola odniesienia: tekst, miejsce, otoczenie i wydanie](assets/01_10_tpow.svg)

Alternatywa tekstowa: na karcie P fraza BETA pojawia się po ALFA i po DELTA. Pole T daje oba miejsca; pole P daje drugą komórkę; pole O wybiera sąsiedztwo DELTA i OMEGA; pole W wskazuje konkretny wydruk. Nie zakładamy, że wszystkie pola opisują to samo wystąpienie.

```mermaid
flowchart TD
 A["📄 Umowna karta P lub Q"] --> B["T: jaki napis?"]
 A --> C["P: które miejsce?"]
 A --> D["O: jakie sąsiedztwo?"]
 A --> E["W: które wydanie?"]
 B --> F["Porównanie możliwych miejsc"]
 C --> F
 D --> F
 E --> F
 F --> G["Jedno, wiele albo brak zgodnych miejsc"]
 G --> H["Oddzielnie: czy komentarz jest uzasadniony?"]
```

Alternatywa: najpierw ustalamy kartę i niezależne pola odniesienia, potem porównujemy ich zgodność. Wynik może obejmować jedno miejsce, kilka miejsc lub żadnego miejsca. Ocena treści uwagi pozostaje osobną kwestią.

## 📝 Przykład rozwiązany

Eksponat P składa się z sześciu komórek:

| Miejsce | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| P | ALFA | BETA | GAMMA | DELTA | BETA | OMEGA |

Notatka X brzmi: „Obok napisu jest figura”. Jej opis celu podaje: tekst BETA, poprzednik DELTA, następnik OMEGA, wydanie P. Sam napis BETA występuje na miejscach 2 i 5. Dopiero otoczenie rozróżnia te dwa miejsca. Poprzednik komórki 2 to ALFA, następnik to GAMMA, więc nie pasują. Poprzednik komórki 5 to DELTA, następnik to OMEGA, więc pasują. Rozwiązanie: notatka X opisuje miejsce 5 na karcie P, jeśli podane pola dotyczą jednego miejsca.

Następnie drukowana jest karta Q:

| Miejsce | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Q | START | ALFA | BETA | GAMMA | DELTA | BETA | OMEGA |

Karta Q zawiera te same słowa z dodatkowym START na początku. Poprzedni numer 5 kieruje teraz do DELTA, a nie do BETA. Otoczenie DELTA i OMEGA określa miejsce 6. Nie mówimy, że notatka X automatycznie dotyczy Q. Wiemy jedynie, że na Q istnieje jeden fragment odpowiadający jej warunkom tekstowym. Do potwierdzenia relacji historycznej między wydrukami potrzebna byłaby dodatkowa jawna informacja, której w tym ćwiczeniu nie ma.

Co się zmienia, gdy notatka X zawiera nie numer 5, ale numer 2? Wtedy na P warunek miejsca i otoczenia wskazują różne wystąpienia. Właściwa odpowiedź nie polega na poprawieniu liczby według własnego upodobania. Właściwa odpowiedź opisuje niezgodność pól. Nadanie pierwszeństwa otoczeniu może być osobną umowną regułą zadania, ale tu nie zostało ustanowione.

Ostatnie pytanie brzmi: czy obok napisu na P rzeczywiście jest figura? Nie mamy obrazu figury ani mapy położenia. Możemy wskazać, gdzie kieruje notatka, lecz nie możemy sprawdzić jej twierdzenia. To celowa luka. Znalezienie fragmentu i sprawdzenie komentarza nie są tym samym osiągnięciem.

## 🧩 Stacje ćwiczeniowe

Pracuj wyłącznie na podanych wydrukach. Zapisuj konkretne miejsca lub zbiory miejsc. Każdy warunek rozpatruj osobno, zanim porównasz wyniki. Nie wykonuj pomiarów, nie używaj aplikacji, nie twórz ani nie analizuj rzeczywistej dokumentacji. Wszystkie odpowiedzi można zapisać zwykłym tekstem.

### Stacja 1. Powtórzenie nie jest tożsamością wystąpienia

Karta A: RYBA, KOLO, MOST, LAS, KOLO, CHMURA, KOLO, GORA.

Na kartach pomocniczych umieszczono trzy adnotacje:
- X: napis KOLO, karta A, bez innych pól.
- Y: napis KOLO, miejsce 5, karta A.
- Z: napis KOLO, poprzednik CHMURA, następnik GORA, karta A.

Zadania:
1. Dla każdej adnotacji wypisz wszystkie miejsca zgodne z podaną treścią. Zwróć uwagę, że treść KOLO występuje trzy razy, niezależnie od parametrów dodatkowych.
2. Odrębnie wypisz miejsca pasujące do dodatkowych pól Y i Z; wskaż, w których adnotacjach możliwe jest dokładnie jedno miejsce, a w których nie.
3. Napisz dwa zdania o różnicy pomiędzy wspólną treścią wszystkich adnotacji a ich różnym odniesieniem. Użyj konkretnych numerów z karty A.
4. Redaktor fikcyjnego katalogu twierdzi, że wystarczy powtórzyć słowo KOLO, aby wyznaczyć miejsce. Przygotuj kontrprzykład, wskazując dwie odrębne komórki.
5. Opracuj drugi opis miejsca 2, który nie korzysta z numeru komórki, lecz z otoczenia. Porównaj go z Y. Czy oba opisy odnoszą się do różnych wystąpień?

### Stacja 2. Zmiana układu a zmiana treści

Karta B: FIG, LAS, MOST, RYBA, BLA, LAS, WODA.
Karta C: FIG, NOWE, LAS, MOST, RYBA, BLA, LAS, WODA.
Karta D: FIG, NOWE, LAS, MOST, RYBA, BLA, SKALA, WODA.

Opis pierwotny dotyczy B: napis LAS, poprzednik BLA, następnik WODA, miejsce 6. Karty C i D są jedynie niezależnymi wydrukami, nie udokumentowanymi zmianami B.

1. Wskaż miejsca wyznaczane przez sam numer 6 we wszystkich trzech kartach. Następnie wypisz miejsca tekstu LAS w każdej karcie. W każdym przypadku podaj jawnie nazwę karty.
2. Wypisz miejsca, w których na danej karcie zgadza się jednocześnie tekst LAS i obydwa słowa otoczenia.
3. Osobno wyznacz miejsca, gdzie zgadzają się słowa otoczenia BLA oraz WODA, bez wymogu treści LAS. Czy wynik różni się od odpowiedzi na poprzednie pytanie?
4. Ułóż dwa krótkie opisy: pierwszy mówi o przemieszczeniu zgodnego fragmentu między B i C jako porównaniu wydruków, drugi o rozbieżności treści między B i D. Nie twierdź, że ktoś dokonał rzeczywistej edycji.
5. Oceń zdanie „brak dopasowania w D dowodzi nieprawdziwości notatki o B”. Wskaż, której karty dotyczy zdanie źródłowe, a której próba dopasowania.

### Stacja 3. To samo otoczenie, dwa miejsca

Karta E: START, ALFA, KOT, BETA, DELTA, ALFA, KOT, BETA, META.
Karta F: START, ALFA, KOT, BETA, DELTA, ALFA, KOT, OMEGA, META.

Opis R: tekst KOT, poprzednik ALFA, następnik BETA, bez wskazania wydania.
Opis S: tekst KOT, poprzednik ALFA, następnik BETA, wydanie E, miejsce 7.
Opis V: tekst KOT, poprzednik ALFA, następnik BETA, wydanie F, miejsce 7.

1. Dla R rozważ obie karty. Zapisz odpowiedź jako pary nazwy karty i numeru komórki. Nie łącz miejsc o identycznym numerze.
2. Wyjaśnij, które pole w S eliminuje jeden z dwóch wyników na E. Czy samo podanie wydania E rozwiązuje problem?
3. Dla V sprawdź każdy warunek osobno i określ, czy istnieje choć jedno miejsce spełniające wszystkie warunki.
4. Zaproponuj opis R wyznaczający jedno miejsce bez numeru, przy założeniu, że wydanie F jest jawnie określone.
5. Sformułuj ograniczenie tej metody: co mogłoby się wydarzyć, gdyby karta F zawierała po raz drugi identyczną trójkę słów?

### Stacja 4. Co jest celem, a co twierdzeniem?

Karta G: na pierwszym polu napis SOWA i symbol trójkąta; na drugim polu napis LIS i symbol koła; na trzecim polu napis SOWA i symbol kwadratu.
Karta H: na pierwszym polu napis SOWA i brak symbolu; na drugim polu napis LIS i symbol koła; na trzecim polu napis SOWA i symbol kwadratu.

| Notatka | Opis celu | Treść uwagi |
|---|---|---|
| A | G, miejsce 1 | znajduje się tu kwadrat |
| B | G, miejsce 3 | znajduje się tu kwadrat |
| C | H, napis LIS | znajduje się tu koło |
| D | H, napis SOWA | znajduje się tu kwadrat |
| E | G, miejsce 4 | znajduje się tu trójkąt |

1. Osobno ustal, czy cel każdej uwagi jest jednoznaczny na podstawie wydruku.
2. Tam, gdzie cel jest jednoznaczny i występuje na karcie, porównaj treść uwagi ze wskazanym polem. Odpowiedź zapisz w dwóch kolumnach: odniesienie oraz zgodność twierdzenia.
3. Dla D wskaż dwa różne miejsca, z których tylko jedno odpowiada treści uwagi. Czy dopasowanie komentarza do symbolu pozwala bez kolejnej informacji uznać miejsce za pierwotny cel?
4. Porównaj A i B: obie uwagi mają jasno wskazane miejsce i identyczną treść. Dlaczego ocena treści jest różna?
5. Zaproponuj opis D jednoznacznie wskazujący pierwsze pole H, pozostawiając treść uwagi bez zmian. Wyjaśnij, dlaczego poprawa opisu celu nie naprawia niezgodnej uwagi.

### Stacja 5. Rozpoznawanie sprzecznych warunków

Karta J: LUNA, KAM, MOST, KAM, NOC.
Karta K: LUNA, KAM, MOST, KAM, RANO.

Notatka X: wydanie J, pozycja 2, tekst KAM, poprzednik MOST, następnik NOC.
Notatka Y: wydanie J, pozycja 4, tekst KAM, poprzednik MOST, następnik NOC.
Notatka Z: wydanie K, pozycja 4, tekst KAM, poprzednik MOST, następnik NOC.

1. Zbuduj tabelę z osobnymi kolumnami dla wydania, miejsca, treści i otoczenia. W każdym wierszu wyznacz miejsca pasujące do poszczególnych pól, łącznie z informacją, które pola mają wspólny wynik.
2. Porównaj X i Y. Wskaż różnicę między nimi bez przypisywania autorowi żadnej intencji.
3. Porównaj Y i Z. Czy zachowanie numeru i napisu wystarcza, aby wszystkie pola pozostały zgodne?
4. Wyobraź sobie osobną umowną regułę, według której przy sprzeczności odpowiedz „brak wspólnego miejsca”. Zastosuj ją do wszystkich trzech notatek.
5. Podaj krótkie wyjaśnienie, dlaczego wybór wartości najbardziej prawdopodobnej nie jest tu potrzebny. Dane są zamkniętym, skończonym modelem; nie mamy rozkładu prawdopodobieństwa ani informacji o intencji.

## 🔑 Klucz i wyjaśnienia

### Stacja 1

Samo T odpowiada miejscom 2, 5 i 7 dla wszystkich trzech notatek. X nie daje dodatkowych warunków, więc wynik to cały zbiór trzech miejsc. Dla Y pozycja 5 wyznacza miejsce 5; jednocześnie znajduje się tam KOLO. Dla Z otoczenie CHMURA–GORA wyznacza miejsce 7; komórka 7 zawiera KOLO. Y i Z odnoszą się zatem do różnych wystąpień tego samego słowa. Samo KOLO nie rozstrzyga, np. miejsca 2 i 5 są odrębne. Opis miejsca 2 bez numeru może używać otoczenia RYBA–MOST i treści KOLO na A. To inny cel niż Y. Wspólna treść nie jest wystarczająca do odróżnienia trzech wystąpień.

### Stacja 2

Numer 6 odpowiada na B napisowi LAS, na C i D napisowi BLA. Sam tekst LAS znajduje się na B w miejscach 2 i 6, na C w 3 i 7, na D w 3. Wspólny warunek tekstu oraz otoczenia BLA–WODA spełnia B6 i C7; na D nie spełnia go żadne miejsce. Bez wymogu treści LAS, samo otoczenie pasuje do B6, C7 i D7, gdzie jest SKALA. Porównanie B z C pokazuje przesunięcie odpowiedniej trójki słów o jedną komórkę, ale nie stwierdza historycznej edycji. B i D zawierają różną treść w trójce o podanym otoczeniu. Brak dopasowania na D nie obala twierdzenia o B, ponieważ nie ma dodatkowego założenia o tym samym wydaniu. Rozróżnienie kart jest tutaj rozstrzygające.

### Stacja 3

R pasuje do E3, E7 i F3. Na E oba miejsca mają identyczne otoczenie, więc samo podanie E ich nie rozróżnia. S dodaje pozycję 7, a pozostałe pola są tam zgodne; wynik E7. V zawiera niezgodność: na F7 jest KOT po ALFA, ale następnik to OMEGA. Na F3 zgadza się otoczenie i treść, lecz pozycja nie. Zatem nie istnieje wspólne miejsce. R z określeniem wydania F wyznacza F3 bez numeru. Gdyby na F powtórzono całą trójkę, powstałaby wieloznaczność. Krytyka nie dotyczy otoczenia jako takiego, lecz zakresu informacji w konkretnym wydruku.

### Stacja 4

| Notatka | Odniesienie | Ocena twierdzenia |
|---|---|---|
| A | jedno, G1 | niezgodne: trójkąt zamiast kwadratu |
| B | jedno, G3 | zgodne |
| C | jedno, H2 | zgodne |
| D | dwa, H1 albo H3 | nieustalone w odniesieniu do pierwotnego celu |
| E | brak | brak miejsca do porównania |

H3 odpowiada treści D, ale może nie być zamierzonym celem; H1 nie ma symbolu. Gdy dodamy do D pozycję 1, uzyskujemy jednoznaczne odniesienie, lecz komentarz staje się niezgodny z wydrukiem. Nie naprawiamy twierdzenia, tylko precyzujemy jego cel. A i B różnią się miejscem, a nie tekstem uwagi. W przypadku E nie ma czwartej komórki na G, więc nie oceniamy twierdzenia tak, jakby istniała.

### Stacja 5

Na J tekst KAM występuje w 2 i 4. Otoczenie MOST–NOC wyznacza J4. X ma pozycję J2, więc żadne miejsce nie spełnia jednocześnie wszystkich pól; Y ma J4, które spełnia każdy warunek. Na K tekst KAM występuje w 2 i 4, ale otoczenie MOST–NOC nie występuje; K4 ma następnik RANO. Wyniki to: X brak wspólnego miejsca; Y J4; Z brak wspólnego miejsca. Nie zgadujemy, które pole wpisano omyłkowo. Nie ma informacji o autorze ani o kolejności powstawania kart. Zadanie określa czysto formalne warunki, które można sprawdzić przez porównanie dostępnych symboli.

## ✅ Samoocena

Przyznaj sobie po jednym punkcie za każdą umiejętność: ustalenie karty; wypisanie wszystkich powtórzeń; oddzielenie numeru i tekstu; odczyt sąsiadów; wskazanie wieloznaczności; wykrycie sprzeczności pól; porównanie dwóch wydań; rozróżnienie treści notatki i celu; zachowanie niepewności bez zgadywania; podanie kontrprzykładu; jawne odróżnienie autorskiej numeracji słów od standardu W3C; zapisanie granicy wniosku. Wynik ma znaczenie wyłącznie edukacyjne, nie jest oceną kompetencji zawodowych, osób ani uprawnień.

## 🎮 Interaktywna mapa

[H5P: Treść, pozycja, otoczenie, wydanie](h5p/01_10_tpow.h5p) — cztery pola z opisami, cztery slajdy, opcjonalna jednokrotna animacja i trzy pytania z feedbackiem. Pełny odpowiednik tekstowy dostępny wyżej. Pakiet przeznaczony do recenzji; sprawdzony statycznie, nie importowany do Moodle. 

## 📖 Słownik i źródła

Adnotacja — komentarz powiązany z zasobem. Cel — wskazany zasób lub wycinek. Otoczenie — sąsiadujący tekst. Pozycja — umowne miejsce w określonym ciągu. Wydanie — określony wydruk. Niezgodność — brak miejsca spełniającego wszystkie warunki modelu. 

- W3C, [Web Annotation Data Model](https://www.w3.org/TR/2017/REC-annotation-model-20170223/), 23.02.2017, EN, sekcje 4.2.4 i 4.2.5 oraz States. Oficjalna rekomendacja; inspiracja terminologiczna, nie instrukcja dokumentacji medycznej.
- W3C, [Selectors and States](https://www.w3.org/TR/selectors-states/), EN, nota grupy roboczej. Materiał uzupełniający.
- Hypothesis, [What's the difference between an annotation and a highlight?](https://web.hypothes.is/help/whats-the-difference-between-an-annotation-and-a-highlight/), EN, data nieustalona, dokumentacja publiczna. Rozróżnienie adnotacji dotyczącej fragmentu i strony, nie rekomendacja narzędzia.
- Hypothesis, [Introduction to Hypothesis](https://www.youtube.com/watch?v=KsebBQ8wOCk), 24.02.2023, EN; publiczne metadane filmu, ilustracja ogólnej idei komentarza na marginesie.
- Hypothesis, [Workshop: Annotation Starter Assignments](https://www.youtube.com/watch?v=RGAgUsQvYO8), 01.05.2023, EN; publiczne metadane, kontekst samodzielnego ćwiczenia.
- Materiały multimedialne sprawdzono na poziomie adresów, tytułów, autorów i opisów; nie potwierdzono licencji na kopiowanie ani prawa do dalszej publikacji. Nie dołączono obcych klipów, muzyki, zdjęć ani tekstów. Diagramy i karty są własne, fikcyjne. 
