# 29.1 🔁 Pracownia formująca: sprzężenie zwrotne, aktualność informacji i wynik w kolejnych turach

**Powiązanie:** semestr III, moduł 29.1, diagnostyka endokrynologiczna i granice interpretacji. Niezależne ćwiczenie formujące, nieoceniane, bez progu zaliczenia, służące zrozumieniu pojęcia sprzężenia zwrotnego na abstrakcyjnych regułach papierowej gry.

> Wszystkie liczby odnoszą się do wymyślonych punktów w układance, nie do organizmu, hormonów, dawek, wyników laboratoryjnych, zakresów odniesienia ani parametrów klinicznych. Nie badamy człowieka i nie wykorzystujemy rzeczywistych danych. Nie jest to model leczenia, diagnozowania, sterowania fizjologią lub urządzeniem. Nie budujemy, nie programujemy i nie testujemy systemu sterowania; czytamy wyłącznie gotowe reguły gry na papierze.

**Czas:** 155 minut, w tym 115 minut praktyki. Wystarczy kartka, ołówek lub dokument tekstowy. Można narysować liczbową oś, ale wszystkie zadania da się wykonać w tabeli. Żadna czynność nie wymaga aparatury, danych osobowych lub kontaktu z rzeczywistym uczestnikiem.

## 🎯 Efekty samodzielnej pracy

- Rozpoznanie różnicy między regułą zależną od wyniku poprzedniej tury a regułą ustaloną z góry.
- Odróżnienie znaczenia „dodatnie” i „ujemne” w opisie kierunku sprzężenia od oceny „dobre” i „złe”.
- Przedstawienie, jak opóźnienie papierowego komunikatu zmienia kolejne stany gry.
- Odróżnienie wartości stanu, znaku różnicy, podpisanej zmiany i jej bezwzględnej wielkości.
- Wyjaśnienie, dlaczego identyczny wynik końcowy nie oznacza identycznej historii, a identyczne polecenie nie przesądza o końcowym efekcie.
- Przygotowanie krótkiego opisu sekwencji z uwzględnieniem tego, czy odczytano stan bieżący, czy wcześniejszy.

## 📘 Idea ogólna: sprzężenie zwrotne

W nauczaniu biologii sprzężenie zwrotne jest pojęciem opisującym sytuację, w której skutek pewnego procesu wpływa na dalszy przebieg tego procesu. Ujemne sprzężenie zwrotne wiąże się z przeciwdziałaniem zmianie, natomiast dodatnie z jej wzmacnianiem. Są to określenia kierunku zależności, a nie oceny moralne czy etykiety zdrowia. Podręczniki OpenStax przedstawiają te pojęcia w kontekście homeostazy i komunikacji hormonalnej. Nie przenosimy z nich żadnych przykładów wartości liczbowych lub praktyki zdrowotnej. Wprowadzimy własny, czysto matematyczny model gry, gdzie jednostkami są kolorowe żetony z papierowego katalogu.

W grze S oznacza liczbę punktów umownego zestawu na początku rundy, T oznacza wybraną przez twórcę gry wartość docelową liczbę 12. To jedynie dowolna liczba potrzebna w zadaniu arytmetycznym. Nie ma odpowiednika w ludzkim organizmie. Różnicę zapisujemy jako e=S−T. Jeżeli S jest mniejsze od T, e jest ujemne, jeśli większe – dodatnie, jeżeli równe – zerowe. Nie należy utożsamiać znaku różnicy ze znakiem dalszego działania, ponieważ reguła gry może przeciwdziałać różnicy lub ją wzmacniać. Z kolei wartość bezwzględna różnicy nie rozróżnia, po której stronie T znajduje się stan. Dwie wartości 10 i 14 są jednakowo oddalone od 12, choć znaki ich różnic są przeciwne.

Przy każdej turze zapisujemy stan na jej początku, komunikat z dostępnego formularza oraz zmianę wynikającą z podanej reguły. Komunikat może wiernie opisywać stan bieżący albo pochodzić z jednej z wcześniejszych tur. Dopiero po zastosowaniu zmiany zapisujemy nowy stan. Warto rozróżnić czas wystąpienia stanu od czasu wykorzystania informacji. Jeżeli w nowej turze użyto starszej kartki, reguła reaguje na dawną wartość. Może wtedy zmienić bieżący stan w inną stronę, niż sugerowałaby aktualna informacja. Wniosek o opóźnieniu musi jednak wynikać z zasad konkretnego modelu lub dokumentacji – nie z samego widoku końcowych liczb.

Reguła ustalona z góry jest odmienna od reguły zależnej od informacji zwrotnej. Jeżeli do przygotowanej kartki co turę dorysowujemy dwa punkty, to działanie nie zależy od stanu zestawu, nawet gdy w pewnej turze przypadkowo osiągnęliśmy wartość docelową. Jeżeli reguła modyfikuje swoją zmianę po odczytaniu poprzedniej liczby, jest zależna od informacji. Aby porównać obie reguły, trzeba obserwować kilka wariantów stanów początkowych albo sprawdzić treść reguły. Jeden przykład zgodności wyniku z celem nie wystarcza do ustalenia mechanizmu.

W naszym ćwiczeniu nie poszukujemy skutecznej metody sterowania ani optymalizacji rzeczywistego procesu. Czytamy gotowe karty, rozróżniamy pojęcia i ustalamy zakres wniosku. Zależności przyjęte w grze nie określają parametrów fizjologicznych, celów klinicznych lub działań na osobie.

## 🖼️ Cztery warstwy gry

![Oryginalny schemat: stan 8, umowny cel 12, różnica minus cztery, przykładowa zmiana plus dwa oraz wynik następnej tury 10.](../assets/29_1_praktyka_sprzezenie_tura_opoznienie.svg)

Alternatywa: model papierowy ma stan 8 i wartość docelową 12, więc różnica S−T wynosi −4. W regule G podano dodanie dwóch punktów, kolejny stan to 10. W opóźnionej wersji należy wskazać, z której tury pochodzi kartka użyta do określenia znaku zmiany.

```mermaid
flowchart TD
 A["📦 Stan gry w danej turze"] --> B["🧾 Komunikat z wybranej tury"]
 B --> C["➖ Porównanie z umowną liczbą 12"]
 C --> D["🔁 Zmiana według gotowej reguły"]
 D --> E["📝 Stan następnej tury"]
 E --> A
```

Alternatywa: stan, kartka z informacją, różnica, odczyt zmiany z gotowej karty, nowy stan. Powtarzanie cyklu jest wyłącznie wykonywaniem rachunku na papierze. Nie jest realistyczną symulacją układu biologicznego ani urządzenia.

[H5P cztery warstwy informacji zwrotnej](../h5p/29_1_praktyka_cztery_warstwy_sprzezenia.h5p) – mapa z czterema punktami, cztery fazy/slajdy, opcjonalna krótka jednokrotna animacja i trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy pozwala rozwiązać zadania bez animacji i bez myszy. Pakiet sprawdzony statycznie, bez importu do Moodle.

## 🔎 Rozwiązany przykład

Papierowa karta G mówi: jeśli stan bieżący poniżej 12, dopisujemy dwa punkty; jeśli stan powyżej 12, odejmujemy dwa; jeśli dokładnie 12, nic nie zmieniamy. Stan początkowy 8. W turze 0 odczyt 8 daje różnicę −4 i zmianę +2, więc stan 1 wynosi 10. W turze 1 odczyt 10 daje e=−2 i zmianę +2, więc stan 2 wynosi 12. W turze 2 różnica wynosi 0 i nie ma zmiany, więc stan 3 wynosi 12.

| tura | stan S | różnica S−12 | zmiana z karty G | stan następny |
|---|---:|---:|---:|---:|
| 0 | 8 | −4 | +2 | 10 |
| 1 | 10 | −2 | +2 | 12 |
| 2 | 12 | 0 | 0 | 12 |

Druga karta P mówi: dopisujemy dwa punkty w każdej turze bez względu na stan. Dla tej samej wartości startowej historia jest identyczna do stanu 2 włącznie (8,10,12), ale stan 3 wynosi 14. Tylko porównanie dłuższej sekwencji albo treści reguł pozwala dostrzec różnicę. G jest regułą reagującą na odczyt, P nie wykorzystuje informacji o stanie. Nie oceniamy, która jest „lepsza” dla realnej sytuacji. W kontekście konkretnej gry możemy powiedzieć jedynie, że podane karty mają odmienne zależności.

## 🧩 Stacja 1 — znak różnicy i kierunek (20 min)

Otrzymujesz cztery niezależne stany początkowe: 6, 10, 14 i 18. Dla każdego wyznacz e=S−12 i jego wartość bezwzględną. W osobnej kolumnie wpisz zmianę z karty G oraz stan następnej tury. Oblicz nową różnicę. Wskaż pary stanów mające taką samą bezwzględną różnicę przed zmianą, ale przeciwne znaki. Wyjaśnij, dlaczego nie wolno wypełniać kolumny zmiany samą wartością bezwzględną.

Następnie porównaj z kartą H, odmienną od G: jeśli S<12, odejmuje 2; jeśli S>12, dodaje 2; jeśli S=12, nie zmienia stanu. Wykonaj po jednej turze dla tych samych czterech wartości. Zapisz, czy bezwzględna odległość od T zmalała, czy wzrosła. Karta G odpowiada modelowej zmianie przeciwdziałającej różnicy, H wzmacnia ją w tej jednej turze. Nie wyprowadzaj z tego oceny kierunku sprzężenia w realnej biologii czy medycynie.

Na zakończenie podaj własny przykład dwóch innych całkowitych stanów po przeciwnych stronach 12 i w równej odległości od tej liczby. Oblicz jedną turę G i H, porównaj wnioski. Jeśli wybierzesz odległość mniejszą niż 2, zwróć uwagę, czy zmiana może przejść na drugą stronę. Nie nazywaj tego nieprawidłowością organizmu.

## 🧩 Stacja 2 — identyczny wynik, inna reguła (25 min)

Porównaj karty G i P ze skróconego przykładu. Dwie osobne gry zaczynają się od S=10, a kolejne dwie od S=14. Zapisz stany od tury 0 do 4 w każdym z czterech przypadków. Podaj, w którym momencie końcowe wyniki G i P są jeszcze zgodne, a kiedy się rozchodzą. Przy starcie 14 różnica pojawia się wcześniej niż przy 10 – wyjaśnij, jak zależność zmiany od stanu wpływa na tę obserwację.

Osoba redagująca protokół widzi trzy stany 8,10,12 i twierdzi, że gra na pewno używa G. Wskaż drugi zgodny wariant, czyli P. Następnie zaproponuj informację pozwalającą rozróżnić te dwie konkretne karty: dalszy zapis z tej samej rundy albo treść reguły. Nie trzeba prowadzić kolejnej realnej czynności. To jedynie wskazanie zakresu danych brakujących w fikcyjnej karcie. Wyjaśnij, dlaczego nie można twierdzić, że dowolny pojedynczy dodatkowy stan wystarczy do rozróżnienia wszystkich możliwych reguł, jakie można wymyślić.

## 🧩 Stacja 3 — starsza kartka (25 min)

Karta GD stosuje tę samą tabelę zmiany co G, lecz w każdej turze korzysta z kartki opisującej stan sprzed jednej tury. W turze 0 historia wstępna to S(−1)=8 i S(0)=8. Zapisz kolejno tury 0–5, w każdej podając bieżący stan, odczyt z kartki poprzedzającej, różnicę z odczytu, zmianę oraz stan następny. Przykład tury 0: bieżący 8, kartka 8, różnica −4, zmiana +2, następny 10. W turze 1 kartka nadal pokazuje stan 0. Uzupełnij pozostałe tury bez pomijania odczytu.

Porównaj z kartą G przy S(0)=8. Wskaż pierwszą turę, w której warianty różnią się zmianą. Zapisz przykładowe zdanie opisujące, że w GD pewne działanie obliczono na podstawie wcześniejszej kartki mimo innego bieżącego stanu. Nie oceniaj reguły jako rzeczywistego zaburzenia. Oblicz ponadto bezwzględną różnicę od 12 dla stanów 0–6, by pokazać, że znak zmiany w danej turze nie zawsze mówi o jej skutku względem stanu bieżącego, gdy użyto odczytu wcześniejszego.

## 🧩 Stacja 4 — zmiana stanu a zmiana wyniku (20 min)

Odrębne reguły gry przewidują, że po odczycie stanu najpierw wykonywana jest zmiana z karty, następnie dopisywany jest umowny zdarzeniowy składnik W. W każdej turze wynik końcowy to S+zmiana+W. Karta G jest znana i zawsze korzysta z bieżącego S. Uzupełnij tabelę dla niezależnych tur:

| Tura | S | W |
|---|---:|---:|
| A | 8 | −2 |
| B | 8 | +1 |
| C | 14 | +2 |
| D | 14 | −1 |

Oblicz zmianę z G, a następnie całkowitą zmianę oraz stan końcowy. Które przypadki kończą się wartościami równymi początkowym pomimo wykonanej zmiany? Wyjaśnij, dlaczego brak zmiany końcowego stanu nie jest dowodem braku działania karty. Nie przypisuj wpływu W do żadnego rzeczywistego zdarzenia. To dodatkowa zmienna w papierowym zadaniu.

Następnie napisz, czy z samego S i wyniku końcowego bez znajomości W można ustalić zmianę z nieznanej karty. Podaj dwa rozkłady tej samej całkowitej zmiany +1 na składnik karty i W. Zaznacz, że są to możliwości arytmetyczne, nie hipotetyczne przyczyny zdarzenia w rzeczywistym organizmie.

## 🧩 Stacja 5 — protokół z wersjami (25 min)

Fikcyjna kartoteka przechowuje tylko cztery stany: S0=10, S1=12, S2=12, S3=14. W wersji V1 nie zapisano reguły zmiany ani W. Wykonaj różnice kolejnych stanów. Czy można zidentyfikować G lub P na podstawie samych różnic, jeżeli dopuszczamy również nieznany składnik W w każdej turze? Sporządź dla obu reguł osobną tabelę proponowanych składników W, które dałyby zapis końcowy. Sprawdź każdy wiersz równaniem. Nie twierdź, że którakolwiek rekonstrukcja została potwierdzona.

Wersja V2 dopisuje informację „używano G, odczyt bieżący, W nie rejestrowano bezpośrednio”. Oblicz składniki W, jakie wynikałyby z bilansu przy założeniu poprawności karty. Wyjaśnij różnicę między wielkością odczytaną, wielkością obliczoną pod założeniem i nieznaną przyczyną. Nie traktuj jej jako dowodu obserwacji W. Napisz końcowe zdanie, które zachowuje zakres V1 i V2. Własny mini-projekt: zaproponuj inną sekwencję trzech stanów, dla której dwie odmienne reguły z odpowiednimi W dają taki sam wynik; opisz, jakie dodatkowe karty trzeba znać, żeby rozróżnić rachunki.

## 📚 Źródła i materiały

Podstawy terminologii: [OpenStax Anatomy and Physiology 2e, Homeostasis](https://openstax.org/books/anatomy-and-physiology-2e/pages/1-5-homeostasis), [OpenStax Anatomy and Physiology 2e, Hormones](https://openstax.org/books/anatomy-and-physiology-2e/pages/17-2-hormones), [ZPE, Równowaga ekosystemu – homeostaza](https://zpe.gov.pl/a/przeczytaj/DqrqfJmC6). Nie odtwarzamy przykładów biologicznych, wartości, progów ani ilustracji z tych źródeł.

Multimedia, publiczne metadane sprawdzone 27.12.2026; bez odtwarzania i bez kopiowania nagrań:
- [Podwójne i pojedyncze pętle sprzężenia zwrotnego ujemnego](https://zpe.gov.pl/a/film-samouczek/DG5HR08vv), Englishsquare.pl/ZPE, PL, data nieustalona, strona wskazuje CC BY-SA 3.0; wyłącznie link.
- [Feedback in living systems](https://www.khanacademy.org/v/feedback-in-living-systems), Khan Academy, EN, data nieustalona, licencja niepotwierdzona.
- [Homeostasis](https://www.youtube.com/watch?v=A4IuV2otuPM), Amoeba Sisters, USA/EN, około 2022 r. według metadanych, licencja niepotwierdzona.
- [Zpětnovazebné smyčky: Jak příroda dostala svůj rytmus](https://eng.lish.video/watch/TED-Ed/cs/inVZoI1AkC8), TED-Ed/Anje-Margriet Neutel, EN z napisami CZ według opisu, około 2014 r., autorstwo i licencja napisów niepotwierdzone. Link do źródła edukacyjnego, nie kopiujemy żadnego fragmentu.

## 🔁 Samosprawdzenie

[Klucz i rubryka samooceny](29_1_praktyka_sprzezenie_tura_opoznienie_klucz.md), [12 pytań GIFT z informacją zwrotną](29_1_praktyka_sprzezenie_tura_opoznienie.gift). Nieoceniane, bez progu i importu.
