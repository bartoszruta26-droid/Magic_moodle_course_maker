# 🧭 1.4. Pracownia formująca: klasy chemiczne i zbiory funkcji

**Zakres:** moduł 1, temat 1.4 „Klasyfikacja i funkcje hormonów”. **Tryb:** samodzielna praktyka formująca, nieoceniana. **Czas orientacyjny:** 140 minut (25 minut wprowadzenia i przykładu, 115 minut praktyki). Po skończeniu otwórz klucz i osobny samotest. Nie potrzebujesz laboratorium, dostępu do danych ani specjalnego oprogramowania. Wszystkie karty K i ich właściwości są wymyślonymi symbolami dydaktycznymi; nie odpowiadają rzeczywistym hormonom, badaniom lub pacjentom. Materiał nie jest instrukcją diagnostyczną, biologiczną ani terapeutyczną.

## 🎯 Co będziesz umieć?

- Rozróżnić klasę chemiczną cząsteczki, źródło opisane w katalogu oraz etykietę funkcji.
- Zbudować tabelę wieloosiową i policzyć unikalne obiekty zamiast liczby przypisań.
- Zinterpretować przypadki z wieloma rolami i z odrębnymi znaczeniami nieobecnych pól.
- Wykazać, czemu zgodność klasy nie gwarantuje zgodności roli, a zgodność roli nie przesądza o klasie.
- Poprawić niejasne zdanie dydaktyczne, bez uogólniania z modelu papierowego na fizjologię człowieka.

## 📖 Wprowadzenie

Klasyfikacja jest odpowiedzią na określone pytanie. Czym jest dana cząsteczka? Gdzie opisano jej powstawanie? Jaką rolę pełni w określonym kontekście? To trzy różne pytania. Gdy porządkujemy hormony według budowy, rozróżniamy między innymi peptydy i białka, pochodne pojedynczych aminokwasów oraz związki pochodzenia lipidowego. W osobnym porządku funkcjonalnym znajdziemy opisy odnoszące się do metabolizmu, wzrostu albo utrzymania równowagi wewnętrznej. Takie zdania mają charakter ogólnego wprowadzenia do terminologii, nie przypisują konkretnemu człowiekowi stanu zdrowia ani nie wyznaczają sposobu postępowania.

To, co należy do jednej kategorii budowy, może być opisywane w literaturze w różnych kontekstach funkcjonalnych. Odwrotnie, wspólny kontekst fizjologiczny bywa związany z wieloma klasami chemicznymi. Nie jest to błąd klasyfikacji: porządki stosują inne kryteria. Dobra tabela przedstawia osie niezależnie, a jej nagłówki wskazują, czego dotyczy pojedynczy wpis. Nie zastępuje się odrębnych osi jednym luźnym określeniem „typ”. Przy nauce endokrynologii taki nawyk chroni przed niepoprawnym przechodzeniem od etykiety do mechanizmu.

W tej pracowni użyjemy papierowych kart. C oznacza wyłącznie klasę modelową A, B lub D, F zbiór ról R, S, T, natomiast Z źródło symboliczne X albo Y. Nie mapuj liter na prawdziwe cząsteczki. Wymyśliliśmy zamknięty słownik, dlatego każde rozstrzygnięte pole C ma jedną wartość, podczas gdy F może zawierać wiele wartości. W prawdziwych bazach opis może mieć inną hierarchię i inny zakres, ale tu reguły są jawne i nie musisz znać nic poza tabelą. Znak ? informuje o braku rozstrzygnięcia; znak ∅ oznacza jawnie pusty zbiór zdefiniowanych etykiet w danym rekordzie. Żaden nie mówi nic o braku rzeczywistych funkcji biologicznych.

## 🔍 Przykład rozwiązany krok po kroku

| Karta | C | F | Z |
|---|---|---|---|
| P1 | A | R, S | X |
| P2 | A | S | Y |
| P3 | B | R | X |
| P4 | B | ∅ | Y |
| P5 | ? | T | X |

Krok pierwszy: licz obiekty. Jest pięć identyfikatorów, wśród nich cztery o znanej klasie (P1–P4). Dwie karty w klasie A i dwie w B dotyczą obiektów o znanej klasie. Nie wolno ani doliczyć P5 do B, ani usunąć P5 z katalogu.

Krok drugi: policz relacje funkcjonalne. P1 ma dwa przypisania, P2 jedno, P3 jedno, P4 zero, P5 jedno. Suma pięć, lecz tylko cztery karty mają co najmniej jedną rolę. W tym przypadku liczba relacji jest równa liczbie kart przypadkiem. To nie jest ta sama jednostka liczenia. Gdy usuniemy drugie przypisanie P1, pozostanie ta sama liczba kart, lecz liczba relacji spadnie do czterech.

Krok trzeci: porównaj R i S. W zbiorze R są P1 i P3. W S są P1 i P2. Ich przecięcie zawiera tylko P1; suma zbiorów obejmuje P1, P2, P3, czyli trzy karty. Karty wspólne licz raz przy pytaniu o zasięg łączny, natomiast w osobnych kolumnach przypisań P1 może być obecna dwukrotnie. Następnie zapisz zdanie z liczbą, jednostką i zakresem: „W tym katalogu trzy z pięciu kart mają etykietę R lub S”. Nie napisz, że opisane obiekty mają w rzeczywistości trzy mechanizmy działania.

Krok czwarty: rozróżnij konteksty. P1 i P2 mają tę samą klasę, lecz tylko P1 ma R. P1 oraz P3 mają R, ale ich klasy się różnią. P5 ma T mimo nieustalonego C. Brak danych na jednej osi nie musi unieważniać znanych danych na pozostałych. P4 ma jawne ∅ w F wyłącznie w granicach słownika R,S,T. To nie znaczy, że hipotetyczna cząsteczka nie może uczestniczyć w innym procesie.

```mermaid
flowchart TD
    K["Identyfikator karty"] --> C["C: jedna klasa lub ?"]
    K --> F["F: zbiór ról, ∅ lub ?"]
    K --> Z["Z: odrębne źródło"]
    C --> V["Tabela wieloosiowa"]
    F --> V
    Z --> V
    V --> W["Wniosek z jawną jednostką i zakresem"]
```

Alternatywa: każda karta prowadzi oddzielnie do pola klasy C, zbioru funkcji F i źródła Z. Trzy pola tworzą tabelę, a wniosek wskazuje jednostkę i zakres. Nie istnieje strzałka prowadząca z klasy do wniosku o określonej funkcji. [Autorska infografika](1_4_praktyka_klasa_i_funkcja.svg). [Ćwiczenie H5P](../h5p/1_4_praktyka_klasa_i_funkcja.h5p) przedstawia tę samą logikę w czterech fazach.

## 🧩 Pracownia 1. Katalog i rozłączne klasy — 20 minut

Wytnij osiem symbolicznych kart lub przepisz ich identyfikatory do tabeli. Nie potrzeba liczb klinicznych.

| Karta | C | F | Z |
|---|---|---|---|
| K1 | A | R, S | X |
| K2 | A | S | Y |
| K3 | B | R, T | X |
| K4 | B | T | X |
| K5 | D | R, S, T | Y |
| K6 | D | ∅ | Y |
| K7 | ? | S | X |
| K8 | B | ? | Y |

1. Ułóż stosy A, B, D oraz „C nieustalone”. Każdy identyfikator przypisz do dokładnie jednego stosu według C. Zanotuj sumę i sprawdź, czy zgadza się z liczbą kart.
2. Przy każdej karcie wpisz liczbę znanych przypisań F albo ?; zaznacz jawnie pusty zbiór. Policz łączną liczbę udokumentowanych par karta–rola oraz liczbę kart o co najmniej jednej udokumentowanej roli.
3. Porównaj znaczenie K6, K7 i K8. Ułóż po jednym ostrożnym zdaniu o każdym polu, które możesz rozstrzygnąć, i o tym, czego nie wiadomo.
4. Redaktor napisał: „Więcej przypisanych funkcji niż obiektów oznacza powielenie cząsteczek”. Wykaż błąd na jednej konkretnej karcie. Popraw zdanie w dwóch wersjach: opis liczby relacji oraz opis liczby obiektów.

**Kryterium samokontroli:** żaden identyfikator nie znika z tabeli, a każde podsumowanie nazywa swoją jednostkę.

## 🧩 Pracownia 2. Przecięcia i wspólna rola — 20 minut

Pracuj nadal na katalogu K1–K8. Na nowej kartce narysuj trzy kolumny R, S, T. Wpisz tylko udokumentowane oznaczenia, nie dodawaj żadnego dla K8. K6 pozostaje poza trzema kolumnami.
1. Zapisz trzy zbiory identyfikatorów. Wyznacz część wspólną R i S, ich sumę, R bez S, następnie część wspólną wszystkich trzech.
2. Porównaj liczbę par udokumentowanych z liczbą kart w sumie R∪S∪T. Wyjaśnij różnicę nie za pomocą ogólnej definicji, lecz wymieniając konkretne karty, które tworzą dodatkowe przypisania.
3. Odpowiedz, ile kart ma znaną klasę i udokumentowaną rolę S. Następnie podaj osobno wynik dla wszystkich kart z udokumentowanym S, także dla K7.
4. Pokaż konkretny kontrprzykład dla zdania „każda karta w R należy do tej samej klasy C”. Pokaż również kontrprzykład dla zdania „każda karta w A ma te same role”. Ułóż poprawne zdania bez twierdzenia, że litery oznaczają konkretne hormony.

## 🧩 Pracownia 3. Macierz klas i ról — 25 minut

Przedstaw katalog w formie macierzy. Wierszami są A, B, D, ?, kolumnami R, S, T. W komórce umieść listę udokumentowanych identyfikatorów. Zrób również kolumny „F jawnie puste”, „F nieustalone”. Nie sumuj R,S,T bez zaznaczenia jednostki. 
1. Zbuduj macierz i wpisz do każdej komórki liczbę kart (zero, gdy nie ma udokumentowanego wpisu), zachowaj listę identyfikatorów.
2. Porównaj wiersz B: ile kart znajduje się w klasie, ile udokumentowanych przypisań, ile kart z przynajmniej jedną udokumentowaną rolą? Czy zerowa komórka w kolumnie S wystarcza do zdania „żadna karta B nie może mieć S”? Wyjaśnij wpływ K8.
3. Zaproponuj podpis wykresu słupkowego pokazującego liczby par w kolumnach F, oraz drugi podpis pokazujący liczbę unikalnych kart w zasięgu łącznym. Wybierz, który będzie właściwy przy pytaniu „ile odrębnych obiektów ma choć jedną rolę?”. 
4. Zamień układ tabeli: kolumny klas, wiersze ról. Co zmienia się wizualnie, a co pozostaje identyczne? Podaj konkretną komórkę przed i po zamianie jako dowód.

## 🧩 Pracownia 4. Aktualizacja słownika i zakres wniosków — 25 minut

W fikcyjnej wersji V2 redaktor wprowadza trzy zmiany zatwierdzone dla katalogu: K7 uzyskuje C=A; K8 uzyskuje F={S}; K5 zachowuje R i T, ale usunięto wcześniejszą etykietę S. Wszystkie identyfikatory, źródła i inne pola pozostają identyczne.
1. Sporządź listę różnic V1→V2 w formacie identyfikator, pole, przed, po. Oznacz odrębnie uzupełnienie brakującej wartości i korektę istniejącej wartości.
2. Policz na nowo stosy C i liczby udokumentowanych par F. Sprawdź, czy liczba par jest taka sama. Jeśli tak, wskaż, dlaczego nadal nie wolno powiedzieć, że zbiory się nie zmieniły. 
3. Porównaj zbiór S przed i po zmianie, wyznacz część wspólną, wejście i wyjście. Wytłumacz różnicę pomiędzy równą liczebnością i tożsamością zbioru.
4. Ktoś prosi o aktualizację samego podsumowania tabeli, bez wskazania wersji. Napisz mu krótkie neutralne wyjaśnienie, dlaczego użytkownik potrzebuje tabeli źródłowej z datowanym identyfikatorem wersji oraz listy różnic. Nie oceniaj osoby; opisz tylko brak informacji.

## 🧩 Pracownia 5. Projekt własnego planu klasyfikacji — 25 minut

Wersja V2 jest aktywnym zestawem w ćwiczeniu. Zaprojektuj arkusz dla fikcyjnej wystawy edukacyjnej z trzema niezależnymi osiami. Nie przepisuj żadnych kart jako nowych obiektów. Zastosuj słownik C/F/Z, zachowaj identyfikatory i wymyśl dodatkową oś E, np. „opis ilustracją” albo „opis tabelą”. Zaznacz, że E nie jest właściwością chemiczną.
1. Wybierz cztery karty, które najlepiej pokazują różnicę między klasą a rolą, i uzasadnij każdy wybór, odwołując się do konkretnych komórek ich rekordów.
2. Dobierz cztery oznaczenia E; dwie karty mogą mieć obie etykiety. Przygotuj legendę, gdzie kolor nie jest jedynym nośnikiem informacji. Użyj identyfikatora oraz tekstu albo kształtu.
3. Oceń dwa opisy wystawy: „Podział na grupy A, B i D opisuje klasy” oraz „Etykieta S opisuje klasę, bo jest częścią tabeli”. Opracuj zwięzły podpis wyjaśniający, dlaczego drugi opis miesza osie.
4. Sformułuj własne pytanie o przecięcie dwóch różnych osi, podaj listę kart oraz związany z nią mianownik. Wyjaśnij, dlaczego odpowiedź dotyczy wyłącznie Twojego mini-zestawu. Porównaj z katalogiem wszystkich ośmiu kart; jakie zdanie trzeba zmienić?

## 📚 Materiały źródłowe i dalsza lektura

Źródło terminologii: [OpenStax, Anatomy and Physiology 2e, §17.2 Hormones](https://openstax.org/books/anatomy-and-physiology-2e/pages/17-2-hormones), Rice University, EN, podręcznik otwarty (CC BY 4.0); [§17.1 Overview of the Endocrine System](https://openstax.org/books/anatomy-and-physiology-2e/pages/17-1-an-overview-of-the-endocrine-system). Własne tabele i grafiki nie kopiują ilustracji źródłowych.

Media uzupełniające (zweryfikowane publiczne metadane 26.12.2026; bez odtwarzania i bez potwierdzenia licencji do ponownego użycia nagrań, nie kopiować):
- [NPTEL-NOC IITM, Hormonal Regulation and Integration of Mammalian Metabolism](https://www.youtube.com/watch?v=K4T2p7WvdcY), 30.04.2021, India, EN. Porównaj sposób porządkowania klas chemicznych; nie stosuj do indywidualnej oceny zdrowia.
- [Fizjologia, Hormony – z czym to się je?](https://www.youtube.com/watch?v=EWRzbNEqKlg), 07.01.2024, PL. Wprowadzenie do właściwości cząsteczek; odróżniaj obrazową analogię od ścisłej definicji.
- [Classes of Hormones: Anatomy and Physiology](https://www.youtube.com/watch?v=o39-y4zEgr8), EN, edukacyjna seria anatomii i fizjologii, metadane wskazują materiały OpenStax; autor i dokładna data niepotwierdzone w odczycie. Porównaj nazwy kategorii ze źródłem podstawowym; nie zakładaj licencji nagrania na podstawie licencji obrazów.
