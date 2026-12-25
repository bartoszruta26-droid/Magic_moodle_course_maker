# 23.1. Zadanie oceniane: zakres informacji o alergenach i aktualność etykiety 🏷️

**Czteroletni kurs naturopaty — semestr II, moduł 23.** Powiązanie z lekcją [23.1. Dietetyka medyczna i żywienie człowieka](../../23_1_dietetyka_medyczna_i_zywienie_czlowieka.md), szczególnie celami czytania etykiet, neutralnej komunikacji oraz odróżniania braku danych od potwierdzenia bezpieczeństwa.

Czas orientacyjny 60 minut. Maksymalnie 12 punktów za pracę pisemną; osobno bank 12 pytań do samokontroli. Wszystkie opakowania, nazwy, identyfikatory oraz rozmowy są wymyślone. Zadanie wykonujemy na kartce, bez produktów spożywczych, degustacji, prób uczuleniowych, przygotowywania posiłków, ustalania diety ani ujawniania osobistych danych zdrowotnych. Nie wolno proponować sprawdzania tolerancji przez spożycie. Materiał wymaga recenzji kompetentnego specjalisty przed publikacją w kursie.

## 📚 Wiedza potrzebna do wykonania zadania

Informacja na etykiecie odnosi się do określonej żywności i konkretnej wersji informacji, a nie do wszystkich produktów podobnej marki. Odczytanie składu jest innym działaniem niż oszacowanie, czy każda rzeczywista sztuka żywności ma określoną cechę. Regulacje unijne dotyczące informacji o żywności, w szczególności art. 9, 18, 21 i załącznik II rozporządzenia 1169/2011, określają zasady deklarowania wskazanych substancji i produktów powodujących reakcje alergiczne lub nietolerancje. W wykazie składników stosuje się odróżniające wyróżnienie odpowiednich nazw. Przepisy przewidują również warianty i wyjątki, więc sama obecność pogrubienia nie stanowi pełnego testu zgodności z prawem.

W odczycie rozróżniamy trzy osobne pytania. Po pierwsze: czy konkretny składnik został wymieniony jako składnik produktu? Po drugie: czy przedstawiono informację ostrzegającą o niezamierzonym występowaniu? Po trzecie: czy posiadany dokument jest kompletny i odnosi się do właściwego produktu oraz wersji? Odpowiedź na jedno pytanie nie rozwiązuje automatycznie pozostałych. Na przykład ostrzeżenie o możliwej obecności orzechów nie jest tym samym co deklaracja, że orzechy są celowo użytym składnikiem, nie podaje też ilości. Brak takiego ostrzeżenia nie oznacza z definicji, że ryzyko niezamierzonego występowania zostało wykluczone. Brytyjska FSA opisuje znakowanie ostrożnościowe jako informację opartą na ocenie ryzyka. Jest to materiał porównawczy, nie zastępuje unijnego przepisu.

W praktyce komunikacyjnej należy odróżnić informację o mleku od twierdzenia dotyczącego laktozy, a informację o orzeszkach ziemnych od informacji o konkretnej grupie orzechów. Są to odrębne słowa i odrębne zagadnienia; nie przypisujemy człowiekowi alergii na podstawie samego słowa, nie zakładamy też automatycznie, że określony wyrób odpowiada jego indywidualnym potrzebom. W zadaniu nie oceniamy żadnej rzeczywistej alergii. Sprawdzamy umiejętność precyzyjnego przytoczenia danych i zachowania granic wnioskowania.

Używamy czterech kodów w odniesieniu do fikcyjnego słowa kluczowego X i konkretnego pola składu: D — jawnie wymienione; N — niewymienione w kompletnym, dostępnym fragmencie właściwej wersji; B — brak wiarygodnego, kompletnego fragmentu; O — informacja należy do innego produktu lub wersji. N to kod tekstowy, nie certyfikat nieobecności substancji w żywności. Dla pola ostrzeżeń używamy osobnej osi P — jest jawna wzmianka, N — brak wzmianki w dostępnym kompletnym polu, B — brak danych, O — inny zakres. Nie dodajemy pól w jeden wskaźnik bezpieczeństwa.

## 🔍 Przykład rozwiązany krok po kroku

W teczce dydaktycznej znajduje się karta A/2: „Ryż, woda, mleko”; pole dodatkowych ostrzeżeń jest czytelne i nie zawiera informacji o sezamie. Drugą kartą jest A/1, starsza, na której skład podano bez mleka. Trzecia karta, B/2, należy do wyrobu o podobnej nazwie, lecz innym identyfikatorze. Porównujemy A/2. Dla mleka stan składu D, dla sezamu stan ostrzeżenia N. Nie wpisujemy „brak sezamu w produkcie”, ponieważ odczyt dotyczy komunikatu. Karta A/1 ma status O w odniesieniu do aktualnego pytania o A/2, nawet jeśli była kiedyś poprawna. B/2 także ma status O. Zapis powinien zachować identyfikatory i wskazać, że nie zbadano zgodności składu rzeczywistych opakowań.

Gdyby na A/2 brakowało prawej części listy składników i nie byłoby widać mleka, zapis dla mleka zmieniłby się z N na B, a nie pozostawał N. Jeżeli mimo uszkodzenia widzimy jednoznaczną wzmiankę o mleku w składzie, możemy ją odnotować jako widoczną wzmiankę, ale nadal sygnalizujemy niekompletność całości. Taki dualny zapis nie pozwala zastąpić brakującego dokumentu wcześniejszą kartą. Nie wykorzystujemy oznaczenia do wyboru produktu dla człowieka.

~~~mermaid
flowchart TD
 A["Pytanie o konkretny produkt i wersję"] --> B{"Identyfikator zgodny?"}
 B -->|"Nie"| C["Inny zakres O"]
 B -->|"Tak"| D{"Kompletność właściwego pola"}
 D -->|"Nie lub niepewna"| E["Brak B; zachowaj widoczne wzmianki"]
 D -->|"Tak"| F["Odczytaj skład osobno"]
 D -->|"Tak"| G["Odczytaj ostrzeżenie osobno"]
 F --> H["Opis tekstu D lub N"]
 G --> I["Opis tekstu P lub N"]
 H --> J["Przekaż zakres; nie gwarantuj bezpieczeństwa"]
 I --> J
 E --> J
~~~

**Alternatywa tekstowa:** zweryfikuj zgodność identyfikatora, sprawdź kompletność każdego pola, oddziel skład od ostrzeżenia, podpisz zakres i przekaż ograniczenia. Nie zastępuj nieznanego pola domniemaniem.

## 📝 Praca samodzielna — fikcyjny punkt informacji

Pracujesz nad jakością katalogu produktów na wystawie kart. Nie ma tu sprzedaży, kontaktu z żywnością ani informacji o rzeczywistych osobach. Zgłoszenie dotyczy wyłącznie słów „mleko” i „sezam”. W rejestrze oznaczenie wersji oznacza wersję karty powiązaną z konkretnym identyfikatorem, nie datę ważności żywności. Tabela zawiera całe dostępne informacje; myślnik oznacza puste pole w kompletnym dokumencie tylko wtedy, gdy kompletność wyraźnie potwierdzono.

| Karta | Produkt | Wersja | Skład widoczny | Ostrzeżenie widoczne | Kompletność |
|---|---|---|---|---|---|
| K1 | Luma-A | 3 | Ryż, mleko, sól | Może zawierać sezam | Oba pola pełne |
| K2 | Luma-A | 2 | Ryż, sól | — | Oba pola pełne |
| K3 | Luma-B | 3 | Ryż, sól | — | Oba pola pełne |
| K4 | Vela-C | 1 | Ryż, ... | ... | Oba pola obcięte |
| K5 | Numa-D | 4 | Ryż, mleko | ... | Skład pełny, ostrzeżenie obcięte |
| K6 | Ruma-E | 1 | Ryż, sezam, sól | — | Oba pola pełne |
| K7 | Luma-A | 3 | Zdjęcie tego samego K1 | Zdjęcie tego samego K1 | Kopia K1 |
| K8 | Vela-C | 1 | Ryż, sól | Może zawierać mleko | Oba pola pełne; źródło twierdzi, że właściwa wersja |

**A. Identyfikacja i kompletność (3 pkt).** Zbuduj tabelę czterech pól dla K1, K5 i K6: mleko w składzie, sezam w składzie, mleko w ostrzeżeniu, sezam w ostrzeżeniu. Podaj po jednym zdaniu uzasadnienia przy każdej karcie. Następnie dla pytania o Luma-A wersja 3 opisz K2 i K3. Wyjaśnij dlaczego zgodna wersja z innym identyfikatorem nie jest wystarczająca. Nie dodawaj do tabeli wyniku „bezpieczne”.

**B. Zakres i rozbieżności (3 pkt).** K4 oraz K8 opisują ten sam deklarowany identyfikator Vela-C/1. Ustal, co można odczytać z każdego z nich osobno, i zaznacz, że K4 nie pozwala zweryfikować pełnego pola. Czy dwa dokumenty rozstrzygają rzeczywisty skład? Jakie potwierdzenie zakresu i pochodzenia byłoby potrzebne do uzgodnienia wersji? Zapisz krótki wniosek w trzech zdaniach, nie domyślając się brakującego tekstu. Wyjaśnij też, czy K7 jest niezależnym źródłem.

**C. Licznik jakości informacji (3 pkt).** W ćwiczeniu obejmij jedynie pięć kart pierwotnych K1, K3, K5, K6 i K8 dotyczących różnych identyfikatorów. Oblicz odsetek kart z w pełni dostępnym polem ostrzeżenia. Podaj mianownik, licznik oraz jednostkę analizy. Spośród kart z dostępnym ostrzeżeniem oblicz odsetek z widoczną wzmianką o mleku albo sezamie. Nie interpretuj wyniku jako częstości alergii, rzeczywistej obecności substancji lub ryzyka. Pokaż, jak zmieni się mianownik przy błędnym dołączeniu K7. Wyjaśnij, dlaczego samo przeliczenie nie stanowi poprawy jakości.

**D. Komunikacja i bezpieczeństwo (3 pkt).** Wymyślona osoba odwiedzająca wystawę pyta „Czy Luma-A jest na pewno wolna od mleka i sezamu?”. Zapisz odpowiedź opartą wyłącznie na K1. Następnie zapisz neutralną odpowiedź dotyczącą K5, bez zapewniania o braku ostrzeżenia. Napisz, dlaczego nie wolno w ramach tego ćwiczenia proponować prób spożycia ani diagnozować alergii. Podaj właściwy typ dalszego źródła informacji, np. aktualna informacja właściwego podmiotu dla danego produktu i konsultacja kompetentnego personelu przy indywidualnych pytaniach zdrowotnych.

## 🌍 Materiały i pytanie o źródła

- [Rozporządzenie UE 1169/2011](https://eur-lex.europa.eu/eli/reg/2011/1169/oj?locale=pl) — UE, polski, 2011; art. 9, 18, 21 i załącznik II, aktualny tekst skonsolidowany należy sprawdzić przed stosowaniem.
- [GIS: podstawowe wymagania dotyczące znakowania żywności](https://www.gov.pl/web/gis/podstawowe-wymagania-dotyczace-znakowania-zywnosci2) — Polska, polski; informacja instytucjonalna.
- [SZPI: oznaczanie składników alergennych](https://www.szpi.gov.cz/clanek/ochrana-spotrebitelu-pred-alergennimi-potravinami-oznacovani-alergennich-slozek.aspx) — Czechy, czeski, 2016; porównanie terminologii.
- [FSA: wytyczne znakowania ostrożnościowego](https://www.food.gov.uk/print/pdf/node/7076) — Wielka Brytania, angielski, porównawczy materiał instytucjonalny; nie jest źródłem prawa polskiego.
- [EUFIC: Life with a Food Allergy](https://www.youtube.com/watch?v=fWMTqrvGY2U) — europejski materiał animowany, angielski, około 2015; na podstawie opisu filmu rozpoznaj cel edukacyjny.
- [FSA: Speak Up for Allergies](https://youtu.be/9TTHzreGA-4) — Wielka Brytania, angielski, kampania 2021–2022, potwierdzona w [raporcie FSA](https://www.food.gov.uk/sites/default/files/media/document/11155-FSA-ARA2022_Westminster_accessible_NEW.pdf); przykład komunikacji wspierającej pytania.

Linki zweryfikowano w wynikach wyszukiwania 25.12.2026; nagrań nie kopiowano ani nie transkrybowano. Opisz różnicę między przepisem, informacją edukacyjną i filmem kampanii. Materiały filmowe można zastąpić lekturą opisów. Pozostałe regiony pominięto, gdy nie ustalono odpowiedniego zweryfikowanego materiału dla tego zadania.

Prześlij dokument z tabelą, rachunkami i odpowiedziami A–D. Nie podawaj historii osobistej ani fotografii rzeczywistych etykiet.
