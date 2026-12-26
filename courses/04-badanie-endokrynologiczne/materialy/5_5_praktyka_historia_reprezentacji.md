# 🧩 5.5 — Praktyka formująca: odwracalność zapisu a historia obrazu

**Kurs badania endokrynologicznego, moduł 5.5 (MRI, ograniczenia reprezentacji obrazu).** Samodzielny materiał dodatkowy, nieoceniany, nie jest rozdziałem zastępczym ani bankiem egzaminacyjnym. Nie wymaga dostępu do aparatu, rzeczywistych dokumentów ani oprogramowania medycznego. Wszystkie karty są fikcyjnymi zapisami literowymi, a liczby oznaczają tylko liczbę znaków. Nie są parametrami obrazu, jednostkami medycznymi, wartościami pomiarowymi ani progami. Nie wykonujemy badań, nie otwieramy realnych plików obrazowych, nie zmieniamy sposobu przechowywania dokumentacji i nie próbujemy odtwarzać utraconych danych z rzeczywistego badania. Nie udzielamy zaleceń klinicznych ani decyzji o przydatności obrazu do diagnostyki.

Cel jest konkretny: nauczyć się odróżniać odwracalność zapisu względem jego bezpośredniego wejścia od zgodności z pierwotnym obrazem oraz od zachowania informacji o historii zmian. Kompetencja ma znaczenie przy czytaniu opisów obrazowania: plik pochodny, wyświetlenie i jego źródło nie muszą odpowiadać sobie w każdym zakresie. To nie jest lekcja o doborze metod obrazowania ani o ocenie zmian narządowych.

Po wykonaniu zadań potrafisz:
- wskazać zbiór znaków stanowiący bezpośrednie wejście i odróżnić go od wcześniejszego źródła;
- objaśnić różnicę między odwracalną reprezentacją a mapowaniem wielu informacji na jedną;
- policzyć, ile różnych papierowych wejść jest zgodnych z jednym uproszczonym zapisem;
- rozpoznawać, czy historia źródła pozostaje znana po kolejnej zmianie reprezentacji;
- rozróżnić zgodność znaków, tożsamość wersji dokumentu i kompletność pochodzenia;
- formułować ostrożny wniosek bez dopisywania brakujących danych i bez oceny klinicznej.

## 1. Teoria w granicach modelu

Zapis informacji może mieć inną postać niż dostępne człowiekowi przedstawienie tej informacji. Przykładowo ciąg A A A B B C można w modelu opisać jako „3A, 2B, 1C”. Po rozwinięciu tego zapisu zgodnie z umówionym słownikiem otrzymamy dokładnie sześć pierwotnych znaków. To abstrakcyjny przykład grupowania powtórzeń, nie algorytm rzeczywistego formatu obrazu. Jeżeli natomiast zarówno A, jak i B zastąpimy wspólnym symbolem X, informacja o tym, gdzie było A, a gdzie B, zostanie utracona w tej reprezentacji. Znajomość reguły zmiany nie wystarcza do ustalenia, który z dwóch symboli znajdował się na każdej pozycji. Różne wejścia mogą dać identyczny wynik.

Termin „bezstratny” odnosi się do możliwości uzyskania tego samego zestawu danych względem konkretnego wejścia. Nie oznacza automatycznie, że wejście to było pierwotnym, pełnym i niezmienionym źródłem. Bezstratne przechowanie karty zawierającej jedynie X X X C zachowuje tę kartę, ale nie odtwarza nieoznaczonych A i B z wcześniejszej wersji. Należy więc zawsze zaznaczyć punkt odniesienia i rodzaj porównywanej informacji. Utrata szczegółu i utrata dokumentacji pochodzenia to dwa odmienne problemy. Nawet przy identycznych literach można nie wiedzieć, z którego źródła pochodzi kopia.

Standard DICOM PS3.3, sekcja C.7.6.1.1.5, opisuje informację o zastosowaniu kompresji stratnej w historii obrazu. W szczególności gdy właściwy atrybut wskazuje wystąpienie takiej kompresji, późniejsza dekompresja nie unieważnia tej informacji. PS3.5 omawia kodowanie danych oraz rodzaje reprezentacji. To oficjalne źródło techniczne, nie zalecenie do samodzielnej edycji dokumentów, wyboru parametrów ani klinicznej interpretacji obrazu. W ćwiczeniu posługujemy się wyłącznie autorskimi znakami H i B, które nie są polami DICOM ani ich wartościami. Wymogi rzeczywistej dokumentacji zależą od konkretnego kontekstu i odpowiedzialnej organizacji.

| Pole | Pytanie | Nieuprawniony skrót |
|---|---|---|
| I — wejście | co dokładnie podano jako dane wejściowe? | „każde wejście to oryginał” |
| R — reprezentacja | czy zmiana zachowuje wszystkie znaki w tym modelu? | „mniejszy zapis musi być stratny” |
| O — odczyt | czy po ponownym odczycie uzyskano tę samą sekwencję? | „podobny wygląd to identyczne dane” |
| H — historia | czy znamy wcześniejsze etapy i odniesienia? | „odwracalna ostatnia zmiana zeruje historię” |

```mermaid
flowchart TD
 A["Źródło: sekwencja S"] --> B["Pochodna: uproszczenie U"]
 B --> C["Odwracalny zapis pochodnej R"]
 C --> D["Odczyt: U"]
 D --> E["Zgodność z U"]
 A --> F["Osobne pytanie o zgodność z S"]
 D --> F
```

Alternatywa: najpierw powstaje pochodna U, następnie otrzymuje odwracalny zapis R. Ponowny odczyt daje U, niekoniecznie S. Dlatego zgodność z bezpośrednim wejściem oraz zgodność ze źródłem muszą być sprawdzone osobno.

## 2. Rozwiązany przykład

W archiwum papierowym znajdują się dwie sekwencje:
- S1: A A B C C B
- S2: B A A C C B

W obu po sześć znaków. W modelu U przyjmujemy zastąpienie A i B przez X, a znak C pozostaje C. U1 i U2 mają identyczne brzmienie: X X X C C X. Na czterech pozycjach występowały A lub B, lecz informacja o tym, który znak znajdował się na danej pozycji, została utracona. Jeżeli dopuszczamy na każdej z czterech pozycji niezależnie A albo B, istnieje 2×2×2×2 = 16 możliwych wejść. S1 i S2 są tylko dwiema możliwościami. Nie przypisujemy im prawdopodobieństw: nie zdefiniowano rozkładu ani dodatkowych informacji.

Teraz zapisujemy U jako „3X, 2C, 1X”. Jest to nowa reprezentacja R tego samego uproszczenia. Po rozwinięciu R otrzymujemy U dokładnie. Uzyskaliśmy zgodność z bezpośrednim wejściem U, ale nie odtworzyliśmy S1 ani S2. W karcie pochodzenia zapisujemy oba etapy z osobna: S→U jest nieodwracalnym uproszczeniem względem liter A/B; U→R jest odwracalnym zapisem wobec U. Taki opis pozostaje prawdziwy nawet wtedy, gdy później karta R zostanie wydrukowana dużą czcionką albo zajmie więcej miejsca niż U. Rozmiar przedstawienia nie mówi, czy utracone rozróżnienie wróciło.

Wniosek modelowy brzmi: „Odczyt R potwierdza zgodność z U, lecz pierwotnego rozmieszczenia A/B nie można wyznaczyć jednoznacznie na podstawie zachowanej pochodnej”. Nie pisz „źródło zostało bezstratnie odtworzone”, ponieważ porównano tylko ostatnie wejście. Nie pisz też, że U nie ma żadnej wartości: nadal zachowuje położenie znaków C oraz klasy X, tylko zakres dostępnej informacji jest ograniczony. W prawdziwym obrazowaniu ocena znaczenia zmiany wymaga odpowiednich kompetencji i źródeł; ten model nie mówi, czy dany obraz można wykorzystać klinicznie.

## 3. Ćwiczenia samodzielne

### Zadanie A — odczyt ciągu

Na kartce P znajduje się zapis „2A, 1B, 3C”. Rozwiń go zgodnie z umówioną regułą. Porównaj z Q: A B A C C C i R: A A B C C C. Wskaż sekwencję identyczną znak po znaku z P. Sprawdź również, czy wszystkie trzy sekwencje mają jednakową liczbę A, B i C. Dlaczego zgodne liczności nie dowodzą identyczności położenia znaków? Napisz dwa zdania: jedno o całkowitych licznościach, drugie o kolejności. Nie używaj terminu „identyczny obraz” bez zdefiniowania zakresu zgodności.

### Zadanie B — wiele wejść, jedno wyjście

W karcie T zapisano X C X C X. Każde X powstało z A albo B, C zachowuje się bez zmian. Wypisz wszystkie możliwe trzyznakowe kombinacje A/B, a następnie oblicz liczbę pasujących źródeł. Czy z faktu, że T jest krótsze od opisu zawierającego dodatkową informację o źródle, wynika, która kombinacja była pierwotna? W dodatkowej karcie E potwierdzono, że pierwsze X powstało z A. Ile możliwości pozostaje po uwzględnieniu E? Co nadal trzeba ustalić? Podaj wynik warunkowy, nie zgaduj prawdopodobieństwa.

### Zadanie C — łańcuch historii

W trzech fikcyjnych ścieżkach ostatnia karta wygląda tak samo: X X C.

| Ścieżka | Zapis pierwszego etapu | Zapis drugiego etapu |
|---|---|---|
| H1 | A B C → X X C, utracono rozróżnienie A/B | zachowano X X C dokładnie |
| H2 | X X C → X X C, zgodność ze wskazanym wejściem | zachowano X X C dokładnie |
| H3 | brak danych o pierwszym etapie | zachowano X X C dokładnie |

Opracuj trzy notatki dla archiwum szkoleniowego. Dla każdej wskaż, co wiadomo o ostatnim etapie i co o źródle. Dlaczego w H3 „brak danych” nie oznacza „nie wystąpiła wcześniejsza strata”? W H2 nie mamy pewności, czy wejście było pierwszym istniejącym źródłem w dłuższej historii. Jak należy sformułować wniosek, by nie przypisać mu pełniejszej historii? Nie projektuj rzeczywistych metadanych i nie modyfikuj realnych obrazów.

### Zadanie D — wielkość zapisu a zawartość

Dwie papierowe reprezentacje mają umowne koszty zapisu: Z1 sześć pojedynczych liter A A A B B C, koszt sześć symboli; Z2 zawiera trzy pary liczba–litera, każda kosztuje dwie umowne jednostki. Porównaj koszty. Czy grupowanie zawsze skraca zapis w tym modelu? Teraz weź O: A A A A A A A A, koszt osiem symboli; opis „8A” kosztuje dwie jednostki. Oblicz względny stosunek kosztów O przed/po i zaznacz, że dotyczy konwencji dotyczącej liter, nie rzeczywistego współczynnika kompresji obrazu. Czy krótsza reprezentacja jest dowodem utraty treści? Odpowiedz na podstawie możliwości dokładnego odczytu. Zastanów się też, dlaczego na podstawie długości zapisu nie można przewidzieć jego wartości dla określonego celu klinicznego.

### Zadanie E — źródło, kopia i cel pytania

Trzy karty różnią się identyfikatorem i zakresem. D1 zawiera sekwencję S i wskazanie pochodzenia P; D2 ma sekwencję S i brak informacji o pochodzeniu; D3 ma sekwencję U oraz wskazanie, że jest pochodną P. Zestaw, które karty umożliwiają porównanie znaków do S, które mają informację o pochodzeniu, a które wykazują zarówno jedno, jak i drugie. Nie klasyfikuj ich jako dokumentów klinicznie odpowiednich albo nieodpowiednich. Zaproponuj osobne pytania o zgodność liter i historię. Napisz notatkę z trzema niezależnymi polami: porównane dane, wynik porównania, brakująca informacja.

### Zadanie F — korekta komunikatu

Ktoś w fikcyjnym archiwum napisał: „Przywrócono pełne źródło, ponieważ po odczycie reprezentacji R powstał identyczny ciąg X X C”. Jest to wynik ścieżki H1. Sformułuj krótką korektę: do czego jest identyczny, czego nie odzyskano i co pozostaje nieznane? W drugiej części rozważ H3. Czy można użyć dokładnie tego samego zdania, jeśli nie wiadomo, co stało się przed U? Przygotuj dwie oddzielne wersje notatki. Oceniaj status informacji, nie osoby, które opisały kartę.

Sprawdź osobno [klucz i rubrykę](5_5_praktyka_historia_reprezentacji_klucz.md) oraz [12 pytań samosprawdzenia](5_5_praktyka_historia_reprezentacji_samosprawdzenie.md). Przed lekturą klucza zachowaj własną kartę, aby można było porównać, które rozróżnienia wymagały poprawy.

## 4. 🎬 Interaktywna mapa i alternatywa

[Mapa H5P](../h5p/5_5_praktyka_historia_reprezentacji.h5p) · [Autorska infografika statyczna SVG](5_5_praktyka_historia_reprezentacji.svg).

Mapa przedstawia cztery etapy: wejście, uproszczenie, odwracalny zapis pochodnej, odczyt i granicę wniosku. Są cztery punkty do odkrywania, cztery nieruchome etapy, jednorazowa czterosekundowa animacja GIF oraz dwa pytania z informacją zwrotną. Jeśli nie możesz lub nie chcesz korzystać z animacji, odczytaj tabelę I–R–O–H i rozwiąż B oraz C. Grafiki zawierają wyłącznie autorskie abstrakcyjne litery i nie są obrazami medycznymi. Pakiet sprawdzono statycznie; nie zaimportowano do Moodle i nie potwierdzono renderu, obsługi klawiaturą ani lokalnego wdrożenia.

## 5. Źródła i materiały pomocnicze

DICOM [PS3.3 C.7.6 — Common Image IE Modules](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.7.6.html), w szczególności C.7.6.1.1.5; DICOM [PS3.5 — Data Structures and Encoding](https://dicom.nema.org/medical/dicom/current/output/pdf/part05.pdf), edycja 2026d; [Library of Congress, Aspects of Collection Analysis for Preservation Digitization](https://wwws.loc.gov/preservation/resources/rt/guide/guid_asp.html). Są to źródła o strukturze informacji i zachowaniu danych, nie wytyczne interpretacji klinicznej. Przymiotnik „stratny” w standardzie odnosi się do określonego aspektu historii obrazu; nasze litery nie zastępują rzeczywistych atrybutów.

Materiały multimedialne (opisy publiczne i adresy sprawdzone 26.12.2026):
1. Polska, ZPE/Contentplus.pl, [Kompresja danych — animacja](https://zpe.gov.pl/a/animacja/D13QdQTHH), PL, data nieustalona, strona wskazuje CC BY-SA 3.0; tutaj tylko odnośnik, nie kopiujemy grafiki ani nagrania.
2. USA, Rich Radke, Rensselaer Polytechnic Institute, [DIP Lecture 15: Lossless image coding](https://www.youtube.com/watch?v=EiD0PuL2yhk), EN, 02.04.2015. Pytanie o różnicę między formą zapisu i odczytaną treścią.
3. USA, Rich Radke, Rensselaer Polytechnic Institute, [DIP Lecture 16: Lossy image compression](https://www.youtube.com/watch?v=wyb5S8QsCSA), EN, 06.04.2015. Korzystaj z pojęciowego opisu utraty informacji, nie z ustawień rzeczywistych systemów.
4. USA, Harvard CS50, [Multimedia — Understanding Technology 2017](https://www.youtube.com/watch?v=kccUxGDsMAQ), EN, 2017; rozdział o kompresji i formatach obrazu w opisie filmu. Nie pobieramy ani nie odtwarzamy nagrania w materiale.

PL i EN to regiony tego opracowania; nie znaleziono w tym przebiegu zweryfikowanego odpowiedniego CZ/SK/RU/ZH/JA materiału wideo. Publiczny dostęp nie jest licencją na powielanie. Nie pobierano dźwięku ani obrazów i nie potwierdzano odtworzenia. Autorskie grafiki oraz tekst są pełną alternatywą. Materiał wymaga recenzji dydaktycznej i specjalistycznej przed ewentualną publikacją.
