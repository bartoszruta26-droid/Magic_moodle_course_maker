# 1.6 — Praktyka formująca: początek skali, odstęp i zniekształcenie papierowego wydruku

**Materiał dodatkowy do tematu 1.6: sprzęt i pomoce diagnostyczne.** Cel: przed interpretacją jakiegokolwiek zapisu liczbowego rozróżnić rodzaj wielkości, oznaczenie początku, odstęp między znakami i zakres ważności modelu. Jest to warsztat matematyczny z całkowicie fikcyjnych papierowych znaczników katalogowych. Nie zawiera danych, urządzeń medycznych, testów osób, pomiarów ciała, instrukcji wykonywania badań, regulacji aparatury, diagnoz, wartości klinicznych ani zaleceń. Liczby są arbitralnymi punktami na rysunku edukacyjnym. Nie przenosimy ich na sprzęt rzeczywisty.

## 🎯 Jak pracować

Wydrukuj wyłącznie tekst ćwiczenia lub przepisz tabele na kartkę. Nie potrzeba żadnego przyrządu pomiarowego; wszystkie współrzędne są podane. Przeznacz 60–80 minut. Rozwiąż przykład, następnie sześć stacji i porównaj z [osobnym kluczem](1_6_praktyka_poczatek_i_odstep_klucz.md). [Samosprawdzenie](1_6_praktyka_poczatek_i_odstep_samosprawdzenie.md) jest dobrowolne i nie stanowi oceny kwalifikacji. Jeśli tabela pozostawia niewiadomą, zapisz ją zamiast dopowiadać brakujące cyfry.

## 🧠 Wprowadzenie

W słownictwie metrologicznym warto rozdzielać wskazanie i wynik. [VIM 4.1](https://jcgm.bipm.org/vim/en/4.1.html) odnosi wskazanie do wartości podawanej przez system pomiarowy, a [VIM 2.9](https://jcgm.bipm.org/vim/en/2.9.html) omawia wynik wraz z istotną informacją. W naszym modelu analogią jest liczba nadrukowana na kartce, która może nie oznaczać bezpośrednio wartości przypisanej do rysunku. Papierowy katalog ma własną, z góry zdefiniowaną zależność między znakiem i jego opisem. Rozdzielamy początek osi od odstępu znaczników. Nie chodzi o ustalenie fizycznego błędu konkretnego sprzętu.

Wyobraź sobie dwa arkusze z jednakową kolejnością punktów A, B, C. Na pierwszym liczby przy punktach wynoszą 0, 3, 6, na drugim 5, 8, 11. Odstępy pozostają po trzy kroki, chociaż oznaczenie każdego położenia jest inne. Zmiana początku skali sama nie zmienia odległości między parą punktów na tej samej osi. Jeżeli jednak na trzecim arkuszu wartości wynoszą 0, 6, 12, zmienił się również odstęp liczbowy. Nie wolno przyjąć, że różnica będzie zawsze odporna na postać przekształcenia. Wystarczy odróżnić dwa rodzaje zmian w liczbach: stały dodatek i mnożnik.

W modelu liniowym przyjmujemy jawnie, że y = a razy x + b. Symbol x oznacza wartość katalogową, y liczbę wydruku, a oznacza stały mnożnik, b stały dodatek. Zastosujemy wzór wyłącznie do podanych fikcyjnych zależności. Nie jest to ogólne równanie dla realnej aparatury. W szczególności nie wiemy, czy nieopisany arkusz podlega zależności liniowej poza zaznaczonymi punktami. Wymaga to jawnego założenia.

![Mapa czterech kroków: punkt odniesienia, odstęp, zakres zależności, opis wyniku](1_6_praktyka_poczatek_i_odstep.svg)

[Animacja czterech faz, GIF bez dźwięku](1_6_praktyka_poczatek_i_odstep.gif). Alternatywą jest tabela oraz opis poniżej; kolor nie jest konieczny do wykonania zadania.

~~~mermaid
flowchart LR
 A["1. Znany punkt"] --> B["2. Różnica par"]
 B --> C["3. Założenie modelu i zakres"]
 C --> D["4. Liczba z opisem i ograniczeniem"]
~~~

Opis tekstowy: ustal przypisanie znanego punktu, porównaj różnice dwóch punktów, sprawdź jawne założenie o zakresie modelu, zapisz informację razem z jej ograniczeniem.

## 📐 Rozwiązany przykład

Katalog F podaje dwa punkty, którym przypisano wartości 0 i 4. Wydruk papierowy ma przy nich liczby 3 i 11. Twórca fikcyjnego arkusza jawnie zadeklarował zależność prostoliniową w przekazanym polu od 0 do 4. Obliczamy różnicę wydrukowaną 11 − 3 = 8. Różnica katalogowa wynosi 4 − 0 = 4. Zatem mnożnik wynosi 8/4 = 2, a dodatek to 3, ponieważ przy katalogowym zerze pojawiła się trójka. W połowie jawnie zdefiniowanego pola, przy x równym 2, model daje wydruk 7. Odwrotnie: y równemu 7 przyporządkowujemy katalogowe x równe (7 − 3)/2 = 2.

Czy wydruk 3 oznacza obiekt o rozmiarze trzy? Nie możemy tego powiedzieć: współrzędna na arkuszu nie jest rozmiarem obiektu. Czy wydruk 15 odpowiada x równemu 6? Równanie można algebraicznie przedłużyć, ale zadeklarowane pole kończy się na 4. Wolno podać wynik ekstrapolacji jako obliczenie hipotetyczne, nie jako potwierdzony odczyt poza polem. Tę granicę stosuj konsekwentnie w każdej stacji.

## 📝 Stacje praktyczne

### A. Stały dodatek czy zmiana odstępu?

| Punkt | Katalog x | Wydruk P | Wydruk Q |
|---|---:|---:|---:|
| A | 0 | 4 | 4 |
| B | 2 | 6 | 10 |
| C | 5 | 9 | 19 |

Oba arkusze rozpoczynają się od liczby 4. Oblicz w każdym różnicę A–B i B–C, następnie ilorazy tych różnic przez odpowiednie różnice katalogowe. Wskaż, na którym wydruku same różnice odpowiadają wartościom katalogu. Zapisz dwa wzory przy założeniu prostoliniowości; nie porównuj tylko punktu A.

Dodatkowe pytanie: koordynator wystawy mówi, że z każdego wydruku można po prostu odjąć cztery, a wszystkie wartości będą zgodne z katalogiem. Podaj kontrprzykład liczbowy. Uzupełnij dwa odrębne pola protokołu, „początek” oraz „odstęp”. Wyjaśnij, dlaczego zgodność jednego punktu po odjęciu czterech nie jest dowodem zgodności pozostałych.

### B. Dwa arkusze, myląca kolejność

| Karta | Katalog x | Rodzaj arkusza | Liczba wydruku |
|---|---:|---|---:|
| U | 4 | M: y = x + 7 | 11 |
| V | 6 | N: y = 2x − 3 | 9 |
| W | ? | N | 11 |

Porównaj kolejność U i V według liczby wydruku oraz według katalogu. Dla W oblicz wartość x, korzystając z jawnego wzoru N. Czy jednakowy wydruk kart U i W oznacza ich jednakową wartość katalogową? Sporządź małą tabelę końcową z trzema niezależnymi kolumnami: identyfikator, wartość wydruku z nazwą arkusza, wartość katalogowa.

Wskaż, jaki błąd pojawiłby się po połączeniu wydruków i posortowaniu wszystkich kart według samej kolumny liczby y. Nie myl wspólnego sposobu zapisu liczb z wspólną skalą. Na końcu podaj zdanie, które będzie czytelne dla osoby widzącej tylko końcową tabelę.

### C. Jedno czy dwa przypisania?

Twórca arkusza S zachował wyłącznie informację: przy x = 2 nadrukowano y = 10. Utracono podpis drugiego punktu. W katalogu rozważono dwa szkice zależności: model A, y = x + 8, oraz model B, y = 3x + 4. Oblicz dla każdego wartość y przy x = 2 i x = 4. Ustal, czy pojedynczy zachowany punkt rozróżnia szkice. Następnie zapisz, jaka **dodatkowa informacja papierowa** byłaby potrzebna, by rozstrzygnąć między tymi dwiema konkretnymi możliwościami.

Nie zakładaj, że obydwa szkice są wszystkimi możliwymi zależnościami. Wymyśl jeszcze trzeci prostoliniowy wzór zgodny z pierwszym punktem i pokaż, że nie musi dawać tego samego wyniku przy drugim. Wartość dodana i mnożnik nie są niezależnie rozpoznawalne z pojedynczego przypisania, jeżeli oba pozostają nieznane.

### D. Zgodność końców, odmienny środek

| Punkt x | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Wydruk L | 0 | 2 | 4 | 6 | 8 |
| Wydruk K | 0 | 1 | 3 | 6 | 8 |

Na obu wydrukach wartości skrajne są takie same. Oblicz wszystkie kolejne różnice. Czy można jednym prostoliniowym zależnym wzorem opisać wszystkie zachowane pary wydruku K? Porównaj liczbę odpowiadającą katalogowemu x równemu 2. Zapisz odpowiedź bez ogólnych stwierdzeń o wadliwości rzeczywistego sprzętu; rozważamy tylko dwie sztuczne tabele.

Wypisz dokładnie dwa wnioski, które zachowują ważność nawet wtedy, gdy nic nie wiadomo o dalszych punktach po prawej stronie rysunku. Następnie oceń zdanie: „Ponieważ skrajne znaczniki są zgodne, obie osie są w pełni zamienne”. Czy istnieje już pojedynczy kontrprzykład w podanej tabeli?

### E. Zaokrąglenie po przekształceniu

Fikcyjny wydruk pokazuje tylko liczby całkowite. Przyjęto regułę: y = 2x + 1, po czym zapisuje się najbliższą liczbę całkowitą; dokładne pół kroku zaokrągla się w górę. Rozważ x = 2,1; x = 2,2; x = 2,3; x = 2,4. Oblicz y przed zaokrągleniem i zapis na wydruku. Wskaż, które pary różnych x mają wspólną końcową reprezentację. Zastanów się, jaką informację tracimy wskutek zaokrąglenia.

Dla papierowej liczby 5 podaj przedział możliwych wartości x w tym konkretnie zdefiniowanym modelu. Zaznacz, gdzie granica jest otwarta, gdzie domknięta. To wyłącznie zadanie matematyczne, nie próg czy tolerancja realnego przyrządu. Wyjaśnij, dlaczego zapisanie dodatkowych miejsc po przecinku w tabeli końcowej nie odzyska informacji utraconej w pierwszym zaokrągleniu.

### F. Raport z granicą porównania

Otrzymujesz trzy rekordy:

| Karta | Liczba wydruku | Model | Zakres katalogowy modelu |
|---|---:|---|---|
| J | 9 | A: y = 2x + 1 | od 0 do 5 |
| K | 13 | A | od 0 do 5 |
| L | 9 | brak podpisu | nieznany |

Dla każdej karty zapisz osobno: znaną liczbę, wynik algebraiczny o ile możliwy, status zakresu oraz wniosek. Dlaczego identyczna liczba J i L nie pozwala uznać ich katalogów za zgodne? Dlaczego liczba dla K może dawać formalne rozwiązanie równania, lecz nie należy jej przedstawiać jako wartość potwierdzoną modelem? Opracuj zwięzły raport dla fikcyjnego archiwum, który zachowuje wszystkie trzy rekordy zamiast usuwać niepewne elementy.

## 🌍 Źródła i materiały

- JCGM/BIPM, [VIM 4.1](https://jcgm.bipm.org/vim/en/4.1.html), [VIM 4.14](https://jcgm.bipm.org/vim/en/4.14.html) oraz [VIM 2.9](https://jcgm.bipm.org/vim/en/2.9.html) — terminologia wskazania, rozdzielczości i wyniku; EN, międzynarodowe źródło pojęciowe, bez kopiowania definicji.
- NIST, [Resolution](https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc451.htm) — EN, USA, pojęcie zdolności rozróżniania zmian. Nie stosujemy opisywanych tam procedur.
- [Zero errors and systematic errors – A Level Physics](https://www.youtube.com/watch?v=qRcC3sz-_6E), Underdog Physics, EN, 9.10.2022; szkolna ilustracja znaczenia punktu zerowego, nie materiał kliniczny.
- [Screw Gauge Explained](https://www.youtube.com/watch?v=gYd2PtmZ0mw), Eduniti, Indie, EN według tytułu, około połowy 2021 według metadanych (dokładna data i język ścieżki niepotwierdzone); wykorzystaj tylko rozróżnienie omawianych pojęć, żadnych instrukcji obsługi urządzeń.
- [Conceptos, instrumentos y errores de medición](https://www.youtube.com/watch?v=4kDq_tkEyLs), Didáctica Especializada, ES, 24.08.2021, region niepotwierdzony; ćwiczenie terminologii w języku hiszpańskim.

Sprawdzono publiczne metadane 27.12.2026; nie potwierdzono odtworzenia ani otwartych licencji. Linki nie są zgodą na kopiowanie. Własne obrazy przedstawiają wyłącznie fikcyjne osie. [Storyboard bogatej prezentacji](1_6_praktyka_poczatek_i_odstep_storyboard.md) jest NIEOPERACYJNY, nie pakiet H5P.
