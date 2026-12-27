# 📄 7.11. Ćwiczenie formujące: kolejność odczytu i zakres nagłówków w dostępnej dokumentacji

**Powiązanie programowe:** [7.11 Bezpieczeństwo, dokumentacja i przekazanie pacjenta](../7_11_bezpieczenstwo_dokumentacja_i_przekazanie_pacjenta.md), wyłącznie efekt dotyczący ustrukturyzowanej informacji. Jest to samodzielny materiał formujący, nieoceniany. Wszystkie przykłady to wymyślone opisy kartonowych teczek, pomieszczeń szkoleniowych i kart archiwalnych. Nie wykorzystujemy osób, danych medycznych, zdarzeń klinicznych, żadnych stanów nagłych, leczenia, progów ani instrukcji medycznych. Nie jest to także instrukcja informatyczna wdrożenia systemu. Materiał wymaga recenzji dydaktycznej przed wykorzystaniem.

## 🎯 Cele uczenia się

- Odtworzysz sensowną kolejność lektury dwukolumnowej karty bez zależności od układu przestrzennego.
- Rozpoznasz, który nagłówek dotyczy konkretnego pola tabeli, również wtedy, gdy pod tym samym nagłówkiem znajduje się kilka kolumn.
- Sporządzisz jednoznaczny opis linearny, z zachowaniem identyfikatorów, relacji grupowych i zakresu uwag.
- Rozróżnisz zachowanie wszystkich znaków od zachowania ich znaczenia i relacji.
- Porównasz równoważne prezentacje bez uznawania wyłącznie jednego porządku odczytu za obowiązkowy.

Wykonuj zadania na papierze albo w dowolnym edytorze tekstu, w którym możesz zapisać osobne zdania. Nie jest wymagany czytnik ekranu, specjalistyczny program, urządzenie medyczne ani udział innej osoby. Przeznacz około 50 minut. Najpierw wykonaj stacje samodzielnie, a następnie otwórz [klucz](7_11_praktyka_kolejnosc_odczytu_klucz.md). Możesz wybrać wersję całkowicie tekstową.

## 1. Teoria — struktura, sens i dostępność

Dokument o identycznym wyglądzie dla dwóch odbiorców nie musi być identycznie odczytywany. W zwykłym dwukolumnowym układzie tekstu osoba czytająca wzrokowo może zauważyć osobne nagłówki, odstępy i ścieżkę od góry do dołu. Jeżeli ten sam tekst zostanie przedstawiony wyłącznie jako ciąg kolejnych zdań, instrukcja lub nazwa pola może stracić powiązanie ze swoją sekcją. W efekcie wszystkie wyrazy przetrwają przepisywanie, ale relacje pomiędzy nimi mogą zostać zmienione.

W wytycznych W3C WAI kryterium WCAG 1.3.2 dotyczy zachowania sensownej sekwencji wtedy, kiedy kolejność wpływa na znaczenie. Nie oznacza ono, że każdy dokument ma dokładnie jedną słuszną kolejność wszystkich elementów. Dwie niezależne sekcje mogą niekiedy nastąpić po sobie w odwróconej kolejności bez utraty treści. Natomiast zdanie wprowadzające zakres i odnoszące się do niego pola muszą zachować czytelną relację. Podobnie w tabeli wartość powinna mieć możliwy do określenia związek z właściwym wierszem oraz nagłówkiem kolumny. Jako przykład WAI przedstawia także tabelę z nagłówkami wielopoziomowymi i opisuje potrzebę powiązania komórek z kilkoma nagłówkami.

Wyobraź sobie tabelę kart z liczbą egzemplarzy w dwóch papierowych szufladach. Sama liczba 4 nie informuje, której karty ani szuflady dotyczy. Nawet lista „2, 4, 6, 8” nie wystarcza do odtworzenia danych, jeśli nie wiadomo, w jakiej kolejności liczby pochodzą z wierszy i kolumn. Przy przekształcaniu tabeli w zdania powinniśmy zachować nie tylko wartość, lecz także jej pełny kontekst.

Nagłówek grupy bywa kolejną warstwą. Nagłówek „szafa A” rozciągnięty nad kolumnami P i Q tworzy parę „szafa A, P” i „szafa A, Q”. W sąsiedniej szafie B także mogą być lokalne kolumny P i Q. Nie należy usuwać z opisu słowa „szafa”, ponieważ nazwy P i Q w dwóch grupach są takie same. Tę sytuację można porównać do adresu: kluczowe może być zarówno oznaczenie miejsca, jak i oznaczenie części tego miejsca.

Kolejność odczytu i zakres nagłówków są odrębnymi relacjami. Można zachować wszystkie nagłówki, lecz odczytać dwa wiersze jako jeden, albo odczytać właściwy wiersz, lecz zgubić nazwę grupy. W modelu papierowym rozpoznajemy takie przypadki bez konieczności używania technologii wspomagającej. W rzeczywistym pliku cyfrowym właściwy wygląd ani nasz papierowy model nie dowodzi poprawności dostępu za pomocą konkretnego narzędzia. Do tego potrzebna byłaby odrębna ocena właściwego formatu i środowiska; nie wykonujemy jej w tym ćwiczeniu.

| Rodzaj informacji | Pytanie kontrolne | Przykład bez danych osobowych |
|---|---|---|
| Sekcja | Do której części należy zdanie? | opis zestawu A, nie B |
| Nagłówek wiersza | Czego dotyczy komórka? | karta R |
| Nagłówek kolumny | Jakie pole odczytano? | liczba teczek |
| Nagłówek grupy | W jakiej części istnieje pole? | szafa P, nie Q |
| Uwaga | Jakiego zakresu dotyczy? | tylko karta C, nie wszystkie |
| Kolejność logiczna | Co nadaje kolejnemu zdaniu znaczenie? | warunek przed przypisaną wartością |

## 2. Rozwiązany przykład W — jedna tablica i dwie reprezentacje

Archiwum szkolne W zawiera kartoteki A i B. Na kartce widzimy tabelę:

| Kartoteka | Półka L | Półka M |
|---|---|---|
| A | 2 | 5 |
| B | 4 | 1 |

Podpis: liczby oznaczają teczki. Uwaga U1: półka M kartoteki A ma oznaczenie „do opisania”. Są to neutralne symbole.

Odczyt pierwszy rozpoczyna się od A: „Kartoteka A: półka L, 2 teczki; półka M, 5 teczek, do opisania”. Następnie B: „Kartoteka B: półka L, 4 teczki; półka M, 1 teczka”. Odczyt drugi rozpoczyna się od półki L: „Na półkach L: kartoteka A, 2 teczki; kartoteka B, 4 teczki”. Potem półki M: „Na półkach M: kartoteka A, 5 teczek, do opisania; kartoteka B, 1 teczka”. Obie wersje zachowują cztery relacje i informację U1, pomimo odmiennej kolejności.

Odczyt trzeci, niepoprawny, brzmi „2, 5, 4, 1, do opisania”. Nie wiadomo, czy liczby pochodzą z kolejności wierszowej czy kolumnowej i do którego pola należy uwaga. Jeśli odbiorca dopisze „do opisania” do B/M tylko dlatego, że to ostatnia liczba w ciągu, zmieni treść pierwotnego dokumentu.

Możemy wykonać kontrolę polegającą na odtworzeniu tabeli z przekazanego tekstu. Z dwóch pierwszych realizacji da się zrekonstruować wszystkie cztery komórki i uwagę. Z trzeciej realizacji nie da się tego zrobić jednoznacznie. To kontrola znaczenia w fikcyjnym modelu, a nie test zgodności prawnej dostępu cyfrowego.

```mermaid
flowchart TD
 A["📋 Tabela W: A/B, L/M"] --> B["Odczyt według wierszy"]
 A --> C["Odczyt według kolumn"]
 B --> D["4 pola z pełnymi nazwami + uwaga A/M"]
 C --> D
 A --> E["Same wartości: 2, 5, 4, 1"]
 E --> F["❔ Nie można przypisać relacji bez konwencji"]
```

**Tekstowy odpowiednik:** dwa różne pełne opisy zachowują wszystkie cztery komórki i zakres uwagi. Nienazwana lista liczb nie gwarantuje prawidłowego odtworzenia tabeli.

![Cztery pola: tabela, wiersze, kolumny oraz nieoznaczona lista](7_11_praktyka_kolejnosc_odczytu.svg)

## 3. Stacja A — dwa niezależne bloki w jednej kartce

Na papierze widnieją dwie kolumny. Lewy blok A ma nagłówek „Archiwum A”, niżej A1: „teczka 3”, A2: „status gotowa”, A3: „uwaga tylko A1: brak obwoluty”. Prawy blok B ma nagłówek „Archiwum B”, niżej B1: „teczka 7”, B2: „status robocza”, B3: „uwaga tylko B1: etykieta w przygotowaniu”. Zapis jest fikcyjny, bez ukrytych zależności pomiędzy blokami.

1. Sporządź liniową wersję, czytając cały blok A przed B. Nadaj każdej uwadze pełne określenie pola, by odbiorca nie potrzebował położenia tekstu na kartce.
2. Przygotuj wersję z całym B przed A. Czy zmieniła się treść kart? Wskaż elementy, których nie wolno przenosić bez kontekstu, oraz te, których kolejność może się zmienić.
3. Porównaj zapis „Archiwum A, Archiwum B, teczka 3, teczka 7, gotowa, robocza, brak obwoluty, etykieta w przygotowaniu”. Wyjaśnij, dlaczego komplet znaków nie wystarcza. Przedstaw dwa odmienne przyporządkowania statusów zgodne z samą listą bez zadanej konwencji.
4. Dopisz fikcyjną uwagę A4: „Słowo gotowa odnosi się do etykiety, nie do całej teczki”. Zaproponuj miejsce uwagi w wersji tekstowej oraz odrębny zapis zakresu. Nie zmieniaj słowa gotowa.
5. Druga kopia bloku B ma status zapisany między tytułem A i A1, ale zawiera wyraźne oznaczenie B2. Czy relacja może pozostać możliwa do odtworzenia mimo zmienionej kolejności? Wyjaśnij różnicę między możliwością odzyskania relacji i wygodą lektury.
6. Zapisz krótki samosprawdzian: odbiorca bez rysunku ma odtworzyć trzy pola A oraz trzy B. Sporządź sześć pytań o konkretne wartości i zakresy. Nie pytaj o to, gdzie na kartce leżało dane zdanie.

## 4. Stacja B — nagłówki grupowe

Fikcyjna kartoteka B zawiera dwie szafy, każda ma półki P i Q. Każda komórka oznacza liczbę kartek. Nazwy dwóch zestawów to R i S. W tabeli płaskiej pełne nagłówki zapisano jawnie.

| Zestaw | Szafa A, P | Szafa A, Q | Szafa B, P | Szafa B, Q |
|---|---:|---:|---:|---:|
| R | 2 | 3 | 7 | 1 |
| S | 4 | 0 | 6 | 5 |

1. Napisz osiem osobnych zdań: każde ma nazywać zestaw, szafę, półkę i liczbę kartek. Sprawdź, czy każde zdanie można zrozumieć wyrwane z kolejności.
2. Zmień organizację opisu: najpierw cała szafa B, później szafa A. Zachowaj wszystkie pola i jednostkę. Porównaj sposób, w jaki łatwiej odnaleźć zawartość R, z tym, w jaki łatwiej odnaleźć wszystkie półki jednej szafy.
3. Wersja B3 ma nagłówki P, Q, P, Q bez wyraźnie zapisanej przynależności do szaf. Zestaw R ma 2,3,7,1. Podaj dwa odmienne przypisania tych liczb do szaf, które pozostają możliwe bez informacji o kolejności grup.
4. Opisujący kartę B4 wycina kolumny szafy B i nazywa wynik „wszystkie szafy”. Popraw tytuł wycinka tak, aby odpowiadał rzeczywistemu zakresowi. Odtwórz wyłącznie wartości z wycinka i wskaż, czego nie powinieneś uzupełniać.
5. Opis B5 zamienia zero dla S/A/Q na puste pole. Wyjaśnij różnicę między znaną liczbą zero i pustym polem nieoznaczonym przez legendę. Nie domyślaj się wartości z pozostałych liczb.
6. Przygotuj dwie mniejsze tabele po jednej na szafę. Zachowaj tytuł każdej i pełne nazwy zestawów. Wyjaśnij, w którym przypadku takie rozdzielenie zachowuje wszystkie relacje, a kiedy potrzebne są jeszcze jawne identyfikatory.

## 5. Stacja C — zakres uwag

Archiwum C przedstawia kartę R z polami L: „zielona”, M: „niebieska” oraz kartę S z polami L: „żółta”, M: „biała”. Kolory są słowami, nie wymagamy ich wizualnego rozpoznania. Uwaga C1: „Wszystkie pola sekcji C są przykładami”. Uwaga C2: „R/L: etykieta tymczasowa”. Uwaga C3: „S: pochodzenie z segregatora Z”. Każda uwaga ma inny zakres.

1. Narysuj tabelę czterech komórek i dopisz stosowne uwagi. Rozróżnij cechę sekcji, cechę całego wiersza oraz cechę pojedynczej komórki. 
2. Przygotuj cztery samodzielne zdania przedstawiające dane, a przy każdym zapisz odziedziczone informacje. Zwróć uwagę, że te same słowa pojawią się w kilku zdaniach, lecz nie zmienia to liczby pierwotnych uwag.
3. Uwaga C2 zostaje przypadkowo umieszczona pod wierszem S bez oznaczenia R/L. Wskaż możliwe błędne interpretacje. Przywróć dokładny identyfikator zakresu, nie zmieniając samej treści uwagi.
4. Zestawienie C4 podaje „S/L żółta, S/M biała; pochodzenie z segregatora Z”. Czy odbiorca powinien sądzić, że istnieją dwa odrębne zapisy pochodzenia? Wyjaśnij różnicę pomiędzy jednym wspólnym zakresem a dwoma wartościami komórek.
5. W nowej wersji C5 uwaga „etykieta tymczasowa” ma dotyczyć wszystkich pól R. Sporządź dwa jawne opisy: pierwszy dla wersji C2, drugi dla C5. Porównaj zakres, nie tylko liczbę wystąpień zdania.
6. Zaproponuj krótki tekstowy nagłówek dla dokumentu zawierającego wyłącznie kartę S. Zachowaj oznaczenie sekcji jako przykładu. Wyjaśnij, dlaczego uwaga R/L nie należy do wycinka.

## 6. Stacja D — próba rekonstrukcji i dwie wersje

Karta D1. Zestaw U: pole X ma A, pole Y ma B. Zestaw V: X ma C, Y ma D. Uwaga „tylko U/Y: tekst odręczny”. Karta D2 ma ten sam układ znaków, ale odwróconą kolejność zestawów. D3 kolejność wierszy zachowuje, ale podaje nagłówki Y i X zamiast X i Y bez przestawienia wartości. D4 podaje kolejno „U, A, B, V, C, D, tekst odręczny”.

1. Odtwórz D1 i D2 jako dwie tabele z pełnymi nagłówkami. Porównaj zestaw relacji oraz uwagę. Czy koniecznie trzeba zachować kolejność U, potem V, by zachować znaczenie?
2. Odtwórz D3. Wskaż dokładnie, które relacje zmieniły się względem D1. Czy poprawna kolejność wszystkich liter jest wystarczająca?
3. D4 nie ma jawnej konwencji odczytu ani zakresu uwagi. Napisz dwa kompletnie opisane warianty, które można by wytworzyć z takiego ciągu. Wskaż kluczowe różnice.
4. Zaproponuj sposób przekazania D1, w którym na pierwszym miejscu znajduje się pole Y dla obu zestawów, a później X. Każdej wartości ma towarzyszyć identyfikator zestawu i pola. Uwaga pozostaje przy U/Y.
5. Pomyśl o odbiorcy, który słyszy tylko pojedyncze zdanie bez poprzedniego kontekstu. Zaznacz w swoim tekście wszystkie odwołania typu „ten”, „tamten”, „tu” oraz „poniżej”. Zastąp je pełnym oznaczeniem, jeśli znaczenie mogłoby się zgubić.
6. Zapisz kryterium własnej próby odtworzenia: cztery relacje oraz dokładny zakres jednej uwagi. Wyjaśnij, czego nie sprawdza ta próba, np. działania konkretnego czytnika, kontrastu albo nawigacji klawiaturą.

## 7. Multimedia oraz samosprawdzenie

[Pakiet interaktywnej mapy H5P](../h5p/7_11_praktyka_kolejnosc_odczytu.h5p) obejmuje cztery hotspoty, cztery plansze, autorską animację GIF 4 klatek po 1,8 sekundy bez pętli, trzy pytania i feedback. Tekstowy odpowiednik wszystkich plansz pozostaje dostępny niezależnie od animacji. Jest to zweryfikowany statycznie pakiet treści, nie test renderu konkretnego Moodle. [Dwanaście pytań samosprawdzenia](7_11_praktyka_kolejnosc_odczytu_samosprawdzenie.gift) stanowi osobny zestaw, nie bank oceniania.

### 📚 Źródła i materiały pomocnicze

- [W3C WAI: Understanding Success Criterion 1.3.2 Meaningful Sequence](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html): źródło dotyczące sekwencji; [PDF3](https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF3.html) omawia przykład układu wielokolumnowego. Nie twierdzimy, że sama kartonowa próba potwierdza zgodność z WCAG.
- [WAI Tables Tutorial](https://www.w3.org/WAI/tutorials/tables/): [Two Headers](https://www.w3.org/WAI/tutorials/tables/two-headers/), [Multi-Level Headers](https://www.w3.org/WAI/tutorials/tables/multi-level/) i [Irregular Headers](https://www.w3.org/WAI/tutorials/tables/irregular/), omówienia zależności między komórkami i nagłówkami.
- [Muzeum POLIN, Podręcznik dla twórców dostępnych cyfrowo treści](https://polin.pl/pl/podrecznik-dla-tworcow-dostepnych-cyfrowo-tresci), PL, szerszy kontekst dostępności.

Publiczne multimedia: [Introduction to Web Accessibility and W3C Standards](https://www.youtube.com/watch?v=20SHvU2PKsM), W3C WAI, EN, 04.12.2017, ogólna dostępność; [Introduction to accessible tables and a screen reader demo](https://www.youtube.com/watch?v=ACmYzyN0b3U), Pope Tech, EN, 13.09.2022, demonstracja kontekstu nagłówków; [Tablas accesibles](https://www.youtube.com/watch?v=6U43DRpWes0), Información y TIC, ES, 2020, pomocnicze omówienie tabel.

Sprawdzono publiczne metadane 27.12.2026, nie pełne odtworzenie i nie dostępność napisów. WAI deklaruje możliwość wykorzystania pierwszego filmu z odsyłaczem, jednak nie pobieramy ani nie kopiujemy żadnego filmu, muzyki i grafik. Dla pozostałych licencji reprodukcyjnych nie potwierdzono; odsyłacze wystarczą. Schematy oraz zadania są autorskie.
