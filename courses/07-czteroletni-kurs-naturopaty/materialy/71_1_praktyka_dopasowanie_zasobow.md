# 🧩 71.1. Praktyka formująca: dopasowanie miejsc, terminów i dostępnych kanałów udziału

**Kurs czteroletni, semestr VI, temat 71.1: terapia zajęciowa – MED.13.** Odrębny materiał do dobrowolnej samodzielnej nauki, nieoceniany. Nie jest procedurą terapii zajęciowej, instrukcją postępowania z osobą po urazie ani kwalifikacją do zawodu. Wszystkie karty opisują wymyślone zasady udziału w papierowym warsztacie bibliotecznym; żadna nie zawiera danych, rozpoznań, sprawności ani stanu zdrowia rzeczywistej osoby. Nie testuj na osobach. Czas na papierze: około 75 minut; nie jest limitem ani kryterium zdolności.

## 🎯 Co będziesz umieć?

Zbudujesz tablicę dopasowań, w której zasób jest przydzielany do zgłoszonej, zaakceptowanej opcji uczestnictwa, a nie do domniemanej kategorii osoby. Wskażesz różnicę między możliwością w pojedynczej parze a wykonalnością wszystkich przydziałów jednocześnie. Przygotujesz propozycję zmiany organizacyjnej, uwzględniając jawnie potwierdzoną zgodę na alternatywę i niepewność informacyjną. Na końcu zredagujesz jasny komunikat o faktycznie dostępnych opcjach, bez stygmatyzacji i bez obietnic, których organizator nie zweryfikował. Nie będziemy mierzyć frekwencji, oceniać sprawności, klasyfikować uczestników ani wyciągać wniosków o skuteczności klinicznej.

## 📚 Teoria w czterech krokach

Dostępność organizacyjna jest własnością relacji między zadaniem, otoczeniem i możliwością uczestnictwa, a nie etykietą osoby. W3C WAI opisuje dostępność spotkań w odniesieniu do wielu elementów organizacyjnych, między innymi miejsc, materiałów, komunikacji i przebiegu zajęć. Międzynarodowa Organizacja Pracy rozróżnia ogólne usuwanie barier i indywidualnie dostosowane rozwiązania w kontekście pracy. W tej lekcji nie przenosimy przepisów pracy na bibliotekę ani nie ustalamy wymogów prawnych. Korzystamy z tych idei, żeby ćwiczyć rozdzielanie warunków od preferencji i projektować jasne możliwości wyboru.

Model logiczny: wiersze A, B, C to anonimowe żetony z zadeklarowanymi opcjami, kolumny X, Y, Z to pojedyncze miejsca. Zapis 1 oznacza potwierdzoną zgodność konkretnej opcji w danej wersji planu. 0 oznacza potwierdzoną niezgodność, natomiast znak ? to brak informacji. Takie oznaczenia dotyczą tylko uzgodnionych własności modelu, np. istnienia wersji tekstowej albo dogodnego terminu. Nie opisują sprawności ani zachowania człowieka. Obliczenie liczby jedynek nie mówi, ile żetonów da się jednocześnie umieścić, bo jedno miejsce ma w danym modelu pojemność jednego żetonu. Niezależność dwóch opcji oznacza, że nie wykorzystują tej samej jedynej rezerwacji.

Istotne jest też oddzielenie warunku od preferencji. Warunek to zadeklarowana konieczność w modelu. Preferencja porządkuje rzeczywiście dostępne warianty, może być zmieniona tylko przez właściciela decyzji. Alternatywa zaproponowana przez organizatora nie staje się zgodą automatycznie. Jeśli żeton A ma X lub Y, to obydwie opcje są wcześniej potwierdzonymi wariantami, nie domysłami. Nie wolno zamieniać ? na 1, nawet gdy z taką zamianą plan się domyka. Dobre planowanie potrafi jawnie pozostawić nieuzgodnioną rezerwację, zamiast wpisywać osobę na miejsce, którego nie wybrała.

Ostatnia zasada dotyczy wersji planu. Zmiana własności miejsca X wymaga aktualizacji całej kolumny, nie tylko jednej wygodnej komórki. Przypisanie jest propozycją organizacyjną w obrębie odnotowanych możliwości; jego publikacja i akceptacja są osobnymi zdarzeniami. Zmiana terminu, kanału lub wspólnego zasobu nie powinna zostać ukryta pod tym samym oznaczeniem wersji. Na papierze oznaczamy każdą kartę datą umowną V1, V2, V3 i zakresem sprawdzenia.

![Cztery kroki: opcje, konflikt zasobu, zamiana i niepewność](71_1_praktyka_dopasowanie_zasobow.svg)

```mermaid
flowchart TD
 A["📝 Opcje zadeklarowane"] --> B["Macierz 1 / 0 / ?"]
 B --> C["Przydział bez konfliktu zasobu"]
 C --> D{"Czy wszystkie pary potwierdzone?"}
 D -->|Tak| E["Propozycja do akceptacji"]
 D -->|Nie| F["Wyjaśnij brak / zaproponuj alternatywę"]
 F --> B
```

Alternatywa tekstowa: od deklarowanych opcji przechodzimy do macierzy, przydzielamy każde miejsce najwyżej raz, sprawdzamy potwierdzenie. Przy braku informacji wracamy do uzgodnienia, przy potwierdzonych parach przedstawiamy wariant do akceptacji. Liczba dopasowań nie jest oceną człowieka.

## 🧪 Rozwiązany przykład: trzy karty, trzy miejsca

Na papierowym spotkaniu literackim organizator umownie rozróżnia trzy miejsca: X to termin poranny z materiałem tekstowym; Y to termin poranny z identycznym materiałem i możliwością odpowiedzi pisemnej; Z to termin popołudniowy z odpowiedzią pisemną. Karty opisują tylko wcześniej zadeklarowane dopuszczalne kombinacje, bez wyjaśniania powodów.

| Karta | X | Y | Z |
|---|---:|---:|---:|
| A | 1 | 1 | 0 |
| B | 1 | 0 | 0 |
| C | 0 | 1 | 1 |

Najpierw zakreśl B–X, ponieważ B nie ma innej potwierdzonej opcji. To nie jest uprzywilejowanie B jako osoby; po prostu jego karta ma tu najmniej krawędzi. A nie może teraz korzystać z X, więc A–Y. C może nadal skorzystać z Z. Ostateczny przydział B–X, A–Y, C–Z wykorzystuje każde miejsce raz. Alternatywny zapis A–X, B–X, C–Z zawiera trzy zgodne lokalnie pary, lecz nie jest wykonalny: X został wykorzystany podwójnie, a Y stoi puste.

Zwróć uwagę, że preferowanie X przez A nie oznacza, że wolno narzucić Y bez potwierdzenia. W naszej macierzy 1 oznacza uzgodnioną dopuszczalność, nie ostateczny wybór. W rzeczywistej komunikacji pytamy, czy wariant jest nadal aktualny. W fikcyjnym modelu jeśli A zaznaczy „tylko X”, zmieniamy macierz, zamiast twierdzić, że problem pozostaje rozwiązany. Możemy zachować uczciwą informację, że potrzeba dodatkowego miejsca lub nowego terminu, nawet jeśli tablica nie pokazuje pełnego dopasowania.

## ✍️ Instrukcja praktyki

Przepisz każdą tabelę albo odczytaj ją wierszami. Użyj różnych znaków, nie tylko kolorów: kółko wokół rezerwacji, krzyż przy konflikcie, pytajnik przy braku potwierdzenia. Dla każdej stacji przygotuj cztery krótkie odpowiedzi w kolejności a–d. Przed przejściem do klucza zachowaj własną tabelę i jedno zdanie uzasadnienia każdej decyzji. Wypisz także, czego dowiedzieć się nie można. Nie próbujemy symulować ani odgrywać czyjejś niepełnosprawności. Działamy na abstrakcyjnych kartach, nie odtwarzamy rozmowy terapeutycznej.

### Stacja 1. Dwie zgodne pary, jedno miejsce

Tablica V1 zakłada, że wszystkie zasoby są rezerwowane na ten sam umowny moment. Karty D, E, F przedstawiają możliwe kanały odbioru materiału i oddania pracy. Każde miejsce mieści jeden żeton; krawędzie 1 są potwierdzone i nie ma jeszcze ostatecznego przydziału.

| Karta | P | Q | R |
|---|---:|---:|---:|
| D | 1 | 1 | 0 |
| E | 1 | 0 | 0 |
| F | 0 | 1 | 1 |

a. Wypisz zbiór opcji każdego żetonu w notacji D={...}. Podkreśl, który wiersz jest najbardziej ograniczony, i wyjaśnij, dlaczego nie oznacza to żadnej właściwości osoby.

b. Oceń szkic D–P, E–P, F–Q. Każdą niedozwoloną parę lub kolizję nazwij oddzielnie. Policz zajęte różne miejsca, a nie wpisy umieszczone na kartce.

c. Znajdź pełne przypisanie, pokaż mechanizm zamiany. Zapisz argument, dlaczego nie należy wpisać dwóch kart do P, nawet jeśli obydwie wybrały taką możliwość.

d. Nowa wersja V2 usuwa opcję F–R. Oblicz największą możliwą liczbę przypisań. Wyjaśnij, co można zaproponować, nie wprowadzając automatycznej zmiany warunków ani domniemanej zgody.

### Stacja 2. Brak wiadomości i wersja materiału

Spotkanie ma trzy miejsca L, M i N. L jest dostępne w wersji tekstowej, M ma jeszcze niepotwierdzoną zgodność formatu dla części kart, N jest potwierdzone dla G i J. Karta H zadeklarowała możliwość tylko M. Tablica to stan zapisów planistycznych, nie dokumentacja zdrowotna.

| Karta | L | M | N |
|---|---:|---:|---:|
| G | 1 | 1 | 1 |
| H | 0 | ? | 0 |
| J | 0 | 1 | 1 |

a. Wskaż wszystkie potwierdzone opcje. Rozróżnij liczbę kart mających jakąkolwiek 1 od liczby wyraźnie potwierdzonych rezerwacji.

b. Organizator chce ogłosić trzy miejsca: G–L, H–M, J–N. Wskaż, co w tej propozycji jest możliwe tylko warunkowo. Zbuduj zdanie do koordynatora materiału, w którym pytasz wyłącznie o własność M, nie o powód wyboru H.

c. Przeanalizuj dwa warianty: w V2a H–M przyjmuje wartość 1; w V2b wartość 0. Zapisz dwa niedające się zsumować wyniki, uzasadniając maksymalną liczbę potwierdzonych przypisań.

d. Zaproponuj komunikat wysyłany w V1 i osobny komunikat po potwierdzeniu V2a. Nie wolno w pierwszym zagwarantować M, ani w drugim utożsamić propozycji z ostateczną akceptacją.

### Stacja 3. Pojemność kanału współdzielonego

Wymyślony warsztat ma cztery miejsca T1, T2, U1, U2, ale T1 i U1 odwołują się do tego samego zasobu S. Zasób S może obsłużyć tylko jedno z nich w tym samym oknie. Pozostałe są niezależne. Poniższe jedynki opisują zgodność, a nie przydzielone rezerwacje.

| Karta | T1 | T2 | U1 | U2 |
|---|---:|---:|---:|---:|
| K | 1 | 1 | 0 | 0 |
| L | 0 | 0 | 1 | 0 |
| M | 0 | 1 | 0 | 1 |
| N | 0 | 0 | 0 | 1 |

a. Narysuj tabelę pomocniczą miejsce → zasób i wskaż, dlaczego cztery kolumny nie gwarantują czterech niezależnych rezerwacji.

b. Sprawdź propozycję K–T1, L–U1, M–T2, N–U2. Najpierw zbadaj unikalność miejsc, następnie zasobów. Wyjaśnij, dlaczego pierwszy test jest niewystarczający.

c. Podaj dwa rozłączne warianty trzech przypisań, każdy z inną kartą nieprzydzieloną. Nie wykorzystuj ? ani nowej opcji. Pokaż, który zasób S jest użyty, a który pozostaje wyłączony przez kolizję.

d. W V2 organizator potwierdza drugi niezależny zasób dla U1. Oblicz liczbę zgodnych wspólnych rezerwacji i napisz, jak zapisać tę zmianę w metadanych. Nie zmieniaj pozostałych własności miejsc.

### Stacja 4. Preferencje, rezerwacja i zgoda na alternatywę

Zakładamy dwa terminy A i B, każde z jedną rezerwacją. Karta P potwierdziła dopuszczalność A i B, preferuje A. Karta Q potwierdziła wyłącznie A. Karta R zgłasza zainteresowanie B, lecz format miejsca B nie został zweryfikowany dla jej deklaracji. Organizator nie opublikował jeszcze żadnego przydziału.

a. Zapisz macierz z trzema wierszami i dwiema kolumnami. Obok wypisz preferencję P oddzielnie od twardych zgodności; nie wprowadzaj preferencji za Q ani R.

b. Zaproponuj dwa potwierdzone przydziały, pozostawiając znacznik „nieuzgodnione” przy R. Podaj zdanie do P proszące o potwierdzenie proponowanego wariantu, które nie wymusza zgody.

c. P odpowiada, że obecnie A jest jedynym dopuszczalnym terminem. Przygotuj V2, nie wymazując starego zapisu. Wyjaśnij, dlaczego pierwotny przydział jest niewykonalny pomimo wcześniejszego potwierdzenia B.

d. Zbuduj dwa scenariusze organizacyjne: dodatkowe miejsce A; albo potwierdzenie B dla R. W każdym przedstaw największy możliwy zakres przydziału i rozróżnij organizacyjną możliwość od ostatecznej decyzji. Nie proponuj przesunięcia osoby bez jej potwierdzenia.

### Stacja 5. Kompletna karta komunikatu i kontrola wersji

W papierowej bibliotece są trzy kanały: X, Y, Z. Każdy ma jedną rezerwację. X i Y początkowo korzystają ze wspólnego zasobu W, Z jest od niego niezależne. W V3 organizator potwierdza, że Y ma własny zasób. Format Z dla karty V pozostaje nieznany. Macierz potencjalnych uzgodnień jest następująca:

| Karta | X | Y | Z |
|---|---:|---:|---:|
| S | 1 | 1 | 0 |
| T | 1 | 0 | 0 |
| V | 0 | 1 | ? |

a. Oceń w V2, czy S–Y, T–X, V–Z można przedstawić jako gotowy plan. Zapisz każdy niezależny powód odmowy obietnicy, a następnie odróżnij go od niezgodności 0.

b. W V3 pokaż dwie pewne rezerwacje, wyjaśniając pozostały brak. Wymień, kto miałby potwierdzić cechę miejsca Z (właściciel kanału), bez zbierania informacji o karcie V.

c. Zaprojektuj trzyelementową notatkę z planu: co sprawdzone, co warunkowe, jaki następny krok. Oddziel fragment wewnętrzny od publicznej informacji o dostępności; w publicznym tekście nie umieszczaj kart S/T/V, identyfikatorów ani powodów wyboru.

d. W V4 otrzymujemy niezależne potwierdzenie V–Z=1. Podaj pełne poprawne przypisanie, nadal jako propozycję do potwierdzenia. Napisz jedno zdanie, które zapobiega traktowaniu potwierdzonej możliwości jako wyniku terapeutycznego.

## 🌍 Materiały źródłowe i uzupełniające

- W3C WAI, [Making Events Accessible](https://www.w3.org/WAI/teach-advocate/accessible-presentations/), EN, lista kontrolna dostępności spotkań, dostęp publiczny; podstawowe źródło organizacyjne.
- W3C WAI, [Planning and Managing Web Accessibility](https://www.w3.org/WAI/planning-and-managing/), EN, wskazówki planowania zasobów i odpowiedzialności; publiczny tekst, nie kopiujemy grafiki.
- ILO, [Promoting diversity and inclusion through workplace adjustments](https://www.ilo.org/global/topics/equality-and-discrimination/WCMS_536630/lang--en/index.htm), 2016, EN, kontekst organizacji pracy; używamy rozróżnienia pojęciowego, a nie wniosków prawnych.
- [UVM Center on Disability & Community Inclusion, Hosting Accessible Events](https://www.youtube.com/watch?v=j5hLEikicnY), 04.10.2022, EN/ASL, USA; według metadanych o opisie słownym i negocjacji rozwiązań.
- [OZeWAI, Learn more about making your events more inclusive and accessible](https://www.youtube.com/watch?v=vCFNIu9Y_Vk), 13.05.2026, EN/Australia; według opisu panel o komunikacji i kosztach dostępności.
- [Dostępność wydarzeń: Szkolenie](https://www.youtube.com/watch?v=f3mFIt0sX8w), 16.09.2022, PL, wystąpienia Angeliki Szkołudy i Marty Piwowarskiej (Fundacja Kultury bez Barier); według opisu o warunkach organizacji szkolenia.
- [Masz Głos, Dostępność wydarzeń. Porady dla organizatorów](https://www.maszglos.pl/webinarium/dostepnosc-wydarzen-porady-dla-organizatorow/), 22.06.2022, PL, webinar z dodatkowymi materiałami. 

Wszystkie odsyłacze sprawdzone na poziomie dostępnych publicznych stron/opisów; filmy nie były odtwarzane, licencji do powielania i praw dostępności napisów nie potwierdzono. Odsyłamy, nie kopiujemy, nie pobieramy nagrań. Brak zweryfikowanych innych języków w tym przebiegu. Schemat SVG i zasoby H5P są oryginalne. To nie dowody skuteczności klinicznej. Przed użyciem dydaktycznym potrzebna recenzja treści i zgodności z lokalnym programem. Pakiet H5P jest szkicem repozytoryjnym, nie zaimportowano do Moodle.

## 🔄 Dalej

Otwórz odrębny [klucz](71_1_praktyka_dopasowanie_zasobow_klucz.md), porównaj swój tok rozumowania, a następnie [samosprawdzenie](71_1_praktyka_dopasowanie_zasobow_samosprawdzenie.md). Opcjonalnie użyj [H5P](../h5p/71_1_praktyka_dopasowanie_zasobow.h5p); jeśli odtwarzanie jest niedostępne, wykonaj odpowiednie zadania tekstowo. Nie zapisuj wyniku w banku ocen.
