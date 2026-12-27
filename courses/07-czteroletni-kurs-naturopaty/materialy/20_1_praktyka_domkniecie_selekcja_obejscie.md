# 20.1 – Linia domknięta, reguła przejścia i obejście: pracownia pojęć

🧩 **Pakiet nieoceniany, formujący, do samodzielnej nauki.** Powiązanie programowe: semestr II, 20.1, dermatologia pielęgnacyjna i podstawy leczenia ran. Ten dodatkowy materiał nie dotyczy rozpoznawania, oceny ani pielęgnacji ran, skóry, leczenia, środków, urządzeń czy rzeczywistych materiałów. Ćwiczymy wyłącznie precyzyjne rozróżnianie pojęć w fikcyjnym katalogu znaków wystawowych. Nie jest to model ciała, instrukcja medyczna ani zastępstwo recenzji specjalisty.

**Czas orientacyjny:** teoria 25 min, przykład 15 min, pięć stacji 115 min, samosprawdzenie według własnego tempa. Przygotuj jedynie kartkę do notatek lub pusty dokument tekstowy; wszystkie figury i zapisy podano poniżej. Nie potrzeba żadnych prób, kontaktu z substancjami ani wykonywania rzeczywistych doświadczeń.

## 🎯 Efekty uczenia się

Po zakończeniu potrafisz celowo oddzielić zapis geometrii od deklaracji reguły, odróżnić przejście oznaczone od obejścia, zbudować kontrprzykład dla twierdzenia, że linia domknięta musi uniemożliwiać każde przejście, a także rozpoznać sytuację, w której zapis nie pozwala odtworzyć rodzaju zdarzenia. Potrafisz podać stan dwóch właściwości zamiast zastępować je jedną ogólną oceną „działa”. Wyjaśniasz, dlaczego poprawna kopia katalogu nie oznacza poprawności interpretacji.

## 📚 Pojęcia: trzy różne pytania

W terminologii IUPAC słowo *membrane* opisuje między innymi ciągłą warstwę o kontrolowanej przepuszczalności, a *semipermeable membrane* odnosi się do wybiórczego przechodzenia jednych rodzajów cząstek przy zatrzymywaniu innych. To dwa aspekty opisu, nie synonimy. Definicje naukowe dotyczą określonych układów, nie dowolnych rysunków ani ogólnych deklaracji. Tutaj stosujemy świadomie uproszczoną analogię dydaktyczną z symbolami. W fikcyjnym katalogu nie ma cząstek, biologii, urządzeń, stężeń, lecz tylko nazwy i umowne zasady.

1. **D – domknięcie rysunku.** Na prostym planie cztery odcinki tworzą obwód prostokąta. Zapis C oznacza, że wszystkie cztery całe boki zostały narysowane. Zapis O oznacza, że jeden bok nie jest w całości narysowany. Znak U oznacza, że stan części rysunku pozostaje nieznany. Nie twierdzimy, że każda rzeczywista figura dzieli przestrzeń właśnie w taki sposób. Reguła dotyczy wyłącznie podanych plansz.
2. **S – selekcja.** Karta deklaruje, które spośród trzech umownych żetonów A, B i C mogą uczestniczyć w oznaczonym przejściu przez symboliczny bok P. Zestaw może zawierać wszystkie, niektóre lub żaden z nich. Nie zależy on od tego, czy obwód jest pełny. Nie jest to fizyczna przepuszczalność, lecz alfabetyczna reguła fikcyjnej gry.
3. **Z – zdarzenie.** Rejestr wskazuje, że konkretny żeton znalazł się po drugiej stronie. Nie jest to jeszcze dowód, że przeszedł przez P. Mogła istnieć inna, wprost zapisana droga G. Jeżeli rejestr obejmuje tylko początek i koniec, rodzaj drogi pozostaje nieustalony. Nie odgadujemy brakujących danych.
4. **G – obejście.** W planszy otwartej przy niepełnym boku zapis G oznacza przejście alternatywną, umowną drogą. W tej grze obejście jest zapisanym zdarzeniem niezależnym od selekcji przy P. W planszy domkniętej nie ma G. Gdy stan planu jest nieznany, również nie wiemy, czy G było dostępne.

| Pytanie | Potrzebny zapis | Przykład odpowiedzi |
|---|---|---|
| Czy wszystkie boki są kompletne w tej wersji? | D wraz z planem | C |
| Które znaki obejmuje deklaracja P? | S i legenda alfabetu | A oraz C |
| Którędy zaszło zapisane zdarzenie? | Początek, koniec i identyfikator trasy Z | B przez G |
| Czy przypisanie trasy jest potwierdzone? | Zapis jawnej drogi, nie sama obecność | brak informacji |

Diagram przedstawia rozdzielne pytania. Nie jest algorytmem oceny obiektu rzeczywistego.

![Autorska infografika: kompletność linii, deklarowana selekcja, droga G i rejestr zdarzeń to oddzielne warstwy](../assets/20_1_praktyka_domkniecie_selekcja_obejscie.svg)

```mermaid
flowchart TD
  A[Plan fikcyjny] --> D[Stan D]
  A --> S[Reguła S]
  B[Zapis żetonu] --> Z[Potwierdzona droga Z]
  D --> K[Porównaj z katalogiem]
  S --> K
  Z --> K
  K --> R[Wniosek z granicami]
```

**Alternatywa:** odczytaj osobno stan linii, deklarację przejścia oraz potwierdzoną drogę konkretnego żetonu. Dopiero potem porównaj te informacje. Brak zapisu pozostaje brakiem, nie zaprzeczeniem.

Warto zauważyć istotną pułapkę języka. Jeśli w jednej rubryce napiszemy „zamknięte”, czytelnik może zrozumieć zarazem pełną linię, brak jakiejkolwiek drogi albo odrzucenie wszystkich znaków. Każda z tych interpretacji prowadzi do innego wniosku. Zamiast próbować doskonalić to jedno słowo, używamy osobnych kolumn. Taki sposób opisu ma znaczenie dydaktyczne, ponieważ uczy przenosić rozumowanie pomiędzy reprezentacją struktury, deklaracją funkcji i konkretną obserwacją. Żaden wynik gry nie wskazuje zastosowania klinicznego.

## 📝 Przykład rozwiązany krok po kroku

W katalogu ekspozycji Zeta plan K7 ma pełne cztery boki. Reguła P brzmi „tylko znaki B i C”. Rejestr zdarzeń obejmuje B przez P, A pozostał na początku, C bez zdarzenia. Plan K8 różni się tym, że bok dolny nie jest pełny i oznaczono alternatywną drogę G. Reguła P jest identyczna. W rejestrze K8 B przeszedł przez P, A przez G, dla C nie sporządzono wpisu.

- Stan D dla K7 to C, dla K8 to O. Zmiana dotyczy rysunku.
- S pozostaje zbiorem B,C. Nie została zmieniona przez dodanie G.
- Z dla B przy obu wersjach wskazuje P. Z dla A przy K8 wskazuje G, mimo że A nie należy do S. Nie jest to sprzeczność: zdarzenie dotyczy innej umownej trasy.
- O C w obu przypadkach możemy jedynie powiedzieć, że S je obejmuje, a rejestr nie potwierdza zdarzenia. Deklarowana możliwość nie dowodzi wykonania.

Redaktor katalogu chciał połączyć K7 i K8, ponieważ oba mają tę samą S. Trzeba zachować dwie wersje i podać różnicę w D oraz Z. To zapobiega zatarciu informacji o rodzaju przejścia. Równie błędne byłoby stwierdzenie, że zmiana obwodu zmieniła deklarację P.

## ✍️ Stacja 1. Cztery kombinacje, nie jedna skala (20 min)

Otrzymujesz cztery karty. P oznacza zawsze ten sam oznaczony bok, a G występuje tylko w otwartej planszy. Nie ma żadnych rejestrów zdarzeń; podane są tylko deklaracje.

| Karta | Boki | S |
|---|---|---|
| R1 | wszystkie pełne | A |
| R2 | wszystkie pełne | A, B, C |
| R3 | dolny bok niepełny | A |
| R4 | dolny bok niepełny | brak znaków |

Przepisz każdą kartę w postaci D, S, stan dostępności G, zapis Z. Słowo „brak znaków” oznacza pusty zbiór, podczas gdy brak Z oznacza nieznany rejestr. Podaj dwie pary kart, które mają ten sam stan D, ale różną S; oraz parę, w której S pozostaje taka sama, choć zmieniła się D. Dołącz cztery zdania rozstrzygające, czy można na podstawie tych kart potwierdzić jakiekolwiek zdarzenie. W każdym zdaniu odwołaj się do konkretnej brakującej informacji.

Następnie dopisz hipotetyczną kartę R5, mającą domknięty plan i pustą S, oraz kartę R6 otwartą z pełną S. Porównaj R5 z R2 i R6 z R4. Celem nie jest wybór najlepszej planszy: wszystkie należą do fikcyjnego katalogu różnych przedstawień. Uzasadnij, dlaczego porządek od „otwartego” do „zamkniętego” nie odtwarza automatycznie różnic w S. Spróbuj stworzyć własne jednozdaniowe objaśnienie dla czytelnika, który widzi jedynie druk czarno-biały.

## 🔎 Stacja 2. Przejście P i obejście G (25 min)

Archiwum kart Lumen ma dokładnie trzy wpisy w legendzie, A, B i C. Plan L1 jest otwarty. S obejmuje wyłącznie A i B. Prawidłowo oznaczone wpisy w rejestrze mają pola żeton, początek, koniec, droga. Poniżej cały dostępny rejestr.

| Żeton | Początek | Koniec | Droga |
|---|---|---|---|
| B | I | II | P |
| C | I | II | G |
| A | I | II | nie wpisano |
| C | I | II | P |

Wiersze są odrębnymi fikcyjnymi zapisami, nie kolejnymi stanami jednego żetonu. Oceń każdy osobno. Które są zgodne z deklaracją, który zapis jest z nią sprzeczny, a którego rodzaju drogi nie da się ustalić? Wiersz bez drogi nie powinien otrzymać automatycznie identyfikatora P tylko dlatego, że A należy do S. Wyjaśnij różnicę pomiędzy zgodnością jednego wpisu a zgodnością całego rejestru.

Następnie porównaj cztery wpisy z planem L2, którego jedyna zmiana polega na domknięciu obwodu. Zestaw S pozostaje ten sam. W nowej tabeli wskaż, co się stało z możliwością G, i odpowiedz, czy wiersz bez drogi stał się pełnym wpisem. Rozdziel wniosek warunkowy „jeśli zapis rzeczywiście dotyczy L2” od ustalenia, że wersja L2 rzeczywiście została użyta. Rejestr nie ma pola wersji. Potrzebujemy takiego rozdzielenia, ponieważ nie możemy zmieniać etykiety archiwalnej na podstawie samej oczekiwanej zgodności.

## 🧭 Stacja 3. Złożenie dwóch reguł i boczny wyjątek (25 min)

Na papierowym planie trzech pól X, Y, Z znajdują się dwie odrębne granice. Z X do Y oznaczoną drogą P1 wolno przejść znakami A lub C. Z Y do Z drogą P2 deklaracja obejmuje B lub C. Oba obwody w planszy K są pełne. W planszy M pierwszy obwód jest otwarty, a zapis dodatkowy wprost udostępnia G1 dla każdego z trzech znaków. Drugi obwód pozostaje pełny. Nie ma żadnej bezpośredniej drogi X–Z. Nie ma także możliwości zmiany litery podczas drogi.

Dla K zbuduj tabelę, w której oddzielisz zgodność z P1, zgodność z P2 oraz możliwość wykorzystania obu deklaracji w tej samej sekwencji od X do Z. Zrób analogiczną tabelę dla M, ale odnotuj rodzaj pierwszej drogi. Objaśnij, dlaczego do wyniku M nie wystarczy zastąpić S1 pełnym alfabetem bez dopisku o G1. Taki skrót gubi informację o tym, która droga uczestniczy w sekwencji.

Wyobraź sobie, że fikcyjna dokumentacja potwierdza B w Z, ale nie zawiera żadnych wpisów odcinkowych, a nie wiadomo, którego planu użyto. Wypisz co najmniej dwa możliwe opisy historii, w tym możliwość niespójności zapisu z deklaracją. Nie twórz dodatkowej trasy. Wniosek ma pozostać przypisany do udostępnionych planów, a nie do dowolnej przestrzeni.

## 🗂️ Stacja 4. Niepełna karta a nadmiar interpretacji (25 min)

Cztery karty opisują odrębne egzemplarze fikcyjnego atlasu. Zapis U nie mówi, że bok na pewno nie istnieje. Pozycja n/d oznacza brak deklaracji, a nie zbiór pusty. W całej pracowni niezmiennie obowiązuje alfabet A,B,C.

| Karta | Stan planu | Deklaracja S | Rejestr Z |
|---|---|---|---|
| H1 | C | n/d | A przez P |
| H2 | O | wyłącznie B | A w II, bez trasy |
| H3 | U | wyłącznie A | B przez G |
| H4 | C | pusty zbiór | brak zapisów |

Opracuj notatkę dla każdego egzemplarza: co wiemy z planu, co wiemy z deklaracji, co stwierdza zapis, czego nie można utożsamić. Oddziel „zapis niezgodny” od „zgodność nieustalona”. Podaj jedno konkretne pytanie do fikcyjnego archiwum, którego odpowiedź zmniejszyłaby niepewność. Nie proponuj oglądania materiału ani wykrywania czegokolwiek fizycznego; jedyne możliwe działanie to uzyskanie brakującej karty dokumentacyjnej.

Redaktor opisał H1 jako „A na pewno dozwolone”, H2 jako „A na pewno przez obejście”, H3 jako „brak domknięcia potwierdzony” i H4 jako „wszystkie przejścia odrzucono w praktyce”. Przepisz te opisy w precyzyjniejszej formie i oznacz, czy stary tekst mieszał stan planu z deklaracją, deklarację ze zdarzeniem, czy sam wpis z potwierdzeniem reguły. Na końcu napisz jedno zdanie, które będzie równie prawdziwe po ewentualnym odnalezieniu nieznanej karty. Zwróć uwagę, że powinno dotyczyć obecnego stanu dokumentacji, nie przewidywań.

## 🧠 Stacja 5. Kontrprzykład i mikrowystawa (20 min)

Przygotuj trzy kartoniki opisowe na fikcyjną wystawę pojęć. Każdy ma zawierać plan według konwencji czterech boków, S, jedno zdarzenie i komentarz. Pierwszy kartonik powinien zaprzeczać twierdzeniu „obwód pełny oznacza brak dopuszczonych znaków”. Drugi niech pokazuje, że otwarcie obwodu nie zmienia automatycznie S. Trzeci ma pokazać różnicę między zaobserwowaną obecnością po drugiej stronie i zarejestrowaną drogą. Porównaj kartoniki parami i wskaż, którą zmienną rzeczywiście zmieniono.

Zaprojektuj następnie krótką etykietę podsumowującą do 80 słów, posiadającą trzy osobne nagłówki zamiast jednego słowa „ochrona”. Odbiorca ma móc odtworzyć logikę także bez oglądania grafiki. W etykiecie wprost przyznaj, że nic w planszach nie mierzy właściwości realnego obiektu, nie jest modelem skóry i nie nadaje się do decyzji medycznych. Jeśli trudno zmieścić wszystkie informacje, nie usuwaj informacji o granicach analogii. Skróć raczej dygresje i trzymaj klucz identyfikacyjny.

## 🎮 Interaktywna pracownia i samosprawdzenie

[Pakiet H5P](../h5p/20_1_praktyka_domkniecie_selekcja_obejscie.h5p) przewiduje cztery punkty infografiki, cztery zatrzymywane karty ze zmianami i trzy pytania zwrotne. Oryginalny niemy GIF pokazuje jednokrotnie kolejność czterech faz od planu po zapis; nie trzeba go obejrzeć, aby wykonać zadanie. Pełny odpowiednik tekstowy to D, S, G i Z opisane w tym materiale. Nie wymaga się użycia myszy ani animacji. Sprawdzono strukturę pliku statycznie, nie wykonano importu lub testu renderowania Moodle.

[Klucz i samoocena](20_1_praktyka_domkniecie_selekcja_obejscie_klucz.md) | [12 pytań samosprawdzenia z informacją zwrotną w formacie GIFT](20_1_praktyka_domkniecie_selekcja_obejscie.gift), oddzielny zestaw, bez zaliczenia.

## 🌐 Źródła i materiały uzupełniające

- IUPAC Gold Book, [Membrane](https://goldbook.iupac.org/terms/view/M03823) i [Semipermeable membrane](https://goldbook.iupac.org/terms/view/16083), słownictwo EN, terminologia wydania piątego, sprawdzono 27.12.2026. Kategorie dotyczą nauki; model żetonów jest całkowicie autorski.
- OpenStax, [Anatomy and Physiology, 3.1 The Cell Membrane](https://openstax.org/books/anatomy-and-physiology/pages/3-1-the-cell-membrane), EN, edukacja akademicka USA. Lektura pojęć struktury i selektywności, bez naśladowania ilustracji, opisów mechanizmów czy prób.
- 📺 [Generalities of the cell and the plasma membrane](https://www.youtube.com/watch?v=NboxsL2n0Kg), Rafael Sirera Pérez, Universitat Politècnica de València, 07.12.2023, metadane EN, Hiszpania.
- 📺 [Teórica 8 – Membranas y permeabilidad selectiva](https://www.youtube.com/watch?v=DjD3-mP8GZo), Universidad Nacional del Comahue, zajęcia 03.04.2023, ES, Argentyna; data zajęć z opisu, nie data publikacji.
- 📺 [Cell Membranes](https://www.youtube.com/watch?v=y31DlJ6uGgE), Paul Andersen / Bozeman Science, 08.07.2011, EN, przekaz edukacyjny, USA.

Dla linków wideo zweryfikowano publiczne metadane wyszukiwania 27.12.2026, nie odtwarzano materiałów. Licencje całych nagrań nie zostały potwierdzone; zamieszczono jedynie odnośniki, bez kopiowania grafiki, audio i filmu. Nie są instrukcjami do wykonania ćwiczeń. Prezentacja i diagramy są autorskie; nie wykorzystują chronionych nagrań. 
