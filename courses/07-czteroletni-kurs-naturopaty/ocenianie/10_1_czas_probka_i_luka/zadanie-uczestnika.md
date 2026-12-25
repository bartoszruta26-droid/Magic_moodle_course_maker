# 10.1 — Warsztat oceniany: czas, próbka i luka w zapisie

📚 **Powiązanie:** semestr I, moduł 10, [lekcja 10.1](../../10_1_biofizyka_i_bioelektrycznosc_organizmu.md). Czas: 80 minut. Materiał do recenzji biofizyka. Oceniane są obliczenia, odczyt dokumentacji i odpowiedzialna komunikacja, nie umiejętność wykonania badania.

## Cele i warunki

Po wykonaniu zadania uczestnik rozróżnia czas obserwacji, odstęp próbkowania i liczbę zachowanych rekordów; identyfikuje lukę na osi czasu; odróżnia brak próbki od liczbowego zera; porównuje dwa kanały dopiero po uzgodnieniu ich podstawy czasowej. Umie też określić, czego nie wolno wnioskować z eksportu tabelarycznego.

Wszystkie znaki, wartości i identyfikatory wymyślono na potrzeby zadania. Nie reprezentują ani napięcia na elektrodach, ani sygnałów człowieka. Nie należy rejestrować danych uczestników, konstruować aparatury, podłączać przewodów, zmieniać ustawień urządzeń ani wykonywać stymulacji. W razie rzeczywistego zagrożenia życia należy uzyskać pilną pomoc, nie czekać na odtworzenie wykresu. Nie przedstawiamy modelu jako testu sprawności narządu.

Przygotuj kartkę w kratkę, ołówek, prosty kalkulator i kopię tablic poniżej. Najpierw pracuj samodzielnie, a następnie porównaj z kolegą nie tylko wynik, ale również przyjęte założenia. Oddaj kartę odpowiedzi z numeracją A–F. Nie trzeba korzystać z rzeczywistych plików sygnałowych ani pobierać materiałów zewnętrznych. Podane źródła służą do samokształcenia.

## 1. Powtórzenie teorii

W sygnale cyfrowym kolejne elementy reprezentują obserwacje pewnej wielkości. Zapis liczby bez jednostki, czasu i definicji nie jest jeszcze pełną informacją pomiarową. W prostym modelu równomiernego próbkowania odstęp między planowanymi chwilami wynosi jeden przez częstotliwość próbkowania. Jeżeli odstęp jest równy jednej czwartej sekundy, w każdej sekundzie planujemy cztery chwile. Ta częstość opisuje plan pobierania danych, a nie częstotliwość badanego zjawiska.

Na osi półotwartej od 0 do 2 sekund, z wyłączeniem prawego końca, przy czterech próbkach na sekundę przewidziano osiem pozycji. Pierwszą oznaczamy numerem 0, ostatnią numerem 7. Odległość czasowa między pierwszą i ostatnią pozycją to 1,75 sekundy. Różnica ta nie przeczy długości zaplanowanego okna. Ostatni krok kończy się na granicy przedziału, ale nie zawiera dodatkowej próbki. Gdy w innym modelu uwzględniono oba końce, liczba pozycji byłaby inna. Dlatego w raporcie należy podać przyjętą konwencję.

Dokumentacja PhysioNet WFDB rozróżnia m.in. numer próbki, który zaczyna się od zera, częstość próbkowania i adnotacje [1]. Rzeczywiste formaty mogą przechowywać znacznie bardziej skomplikowaną strukturę niż nasza tabelka. Nie przenosimy z niej reguł bez sprawdzenia dokumentacji konkretnego systemu. Wspólny numer porządkowy nie stanowi samodzielnego dowodu jednoczesności pomiarów. Nawet przy dwóch pozornie równoległych kanałach ważne mogą być przesunięcia czasu.

Pojęcie pokrycia jest tutaj dydaktyczne. Definiujemy je jako udział planowanych pozycji, dla których mamy zachowaną prawidłowo oznaczoną wartość. Nie utożsamiamy go z jakością kliniczną. Wartość może być zachowana, lecz jej pochodzenie pozostaje niepewne; może też być odrzucona przez ustalone kryterium weryfikacji. W drugim przypadku trzeba osobno opisać dostępność i przydatność danych. Brak pliku z powodu przerwanej transmisji nie świadczy automatycznie o zatrzymaniu rejestracji. Nie znamy przyczyny, dopóki nie otrzymamy odpowiedniej informacji o zdarzeniu.

## 2. Przykład rozwiązany 🧩

W abstrakcyjnym modelu K plan wynosi 5 pozycji na sekundę, a okno od 0 do 1 sekundy nie obejmuje prawego końca. Przewidziane indeksy to 0, 1, 2, 3, 4 odpowiadające czasom 0, 0,2, 0,4, 0,6 i 0,8 s. Eksport zawiera wartości 2, 0, brak, 3 i 1. Wśród pięciu pozycji cztery zawierają liczbę, czyli pokrycie wynosi 80%. Wartość 0 w drugim wierszu jest pełnoprawną obserwacją. Średnia zachowanych czterech wartości to 6/4, czyli 1,5 jednostki umownej.

Gdyby ktoś zastąpił lukę zerem, uzyskałby 6/5, czyli 1,2. Ten wynik odpowiada dodatkowej nieuzasadnionej hipotezie, nie oryginalnym danym. Gdyby usunął pusty wiersz i ponownie ponumerował pozostałe, przesunąłby dwa dalsze zdarzenia na osi. Ich wartości liczbowe nie zmieniłyby się, ale przesunięcie zniszczyłoby informację czasową. W raporcie zachowujemy więc identyfikator oryginalnej pozycji, oznaczenie braku i podaną regułę obliczeń.

## 3. Materiały do pracy własnej

Fikcyjny zapis L, wersja v1, zaplanowany w przedziale od 0 do 2 s, z wyłączeniem prawego końca, przy 4 pozycjach/s. Jednostka umowna U. W tabeli symbol B oznacza brak zachowanej wartości, nie zero.

| Indeks | Czas [s] | Kanał X [U] |
|---:|---:|---:|
| 0 | 0,00 | 2 |
| 1 | 0,25 | 4 |
| 2 | 0,50 | B |
| 3 | 0,75 | 0 |
| 4 | 1,00 | 6 |
| 5 | 1,25 | B |
| 6 | 1,50 | 8 |
| 7 | 1,75 | 4 |

Drugi kanał Y dotyczy tej samej fikcyjnej tablicy, ale jego plan to 2 pozycje/s w tym samym oknie i na wspólnej osi czasu. Jego indeksy numeruje się niezależnie.

| Indeks Y | Czas [s] | Y [U] |
|---:|---:|---:|
| 0 | 0,00 | 1 |
| 1 | 0,50 | 2 |
| 2 | 1,00 | 4 |
| 3 | 1,50 | 5 |

W scenariuszu wersja v2 X zawiera poprawiony opis jednostki, lecz te same czasy, indeksy i wartości. Nie jest nowym pomiarem. Wersja v3 została opatrzona informacją, że pozycję 5 odnaleziono w źródłowym archiwum jako wartość 2. Inne pozycje pozostają identyczne; wciąż nie ma wartości dla indeksu 2. Nie ma informacji, dlaczego początkowo brakowało tych pozycji.

## 4. Zadania oceniane — oddaj odpowiedzi A–F

**A. Oś czasu (2 pkt).** Zapisz oczekiwany odstęp próbkowania X oraz liczbę pozycji w planowanym oknie. Oblicz odległość od pierwszej do ostatniej planowanej chwili. Wyjaśnij różnicę między tą odległością a długością okna. Na kartce narysuj wszystkie pozycje i zaznacz obie luki. Pokaż, dlaczego odległość między indeksami 1 i 3 to pół sekundy, mimo że w skompresowanym eksporcie mogłyby występować obok siebie.

**B. Prawdziwy mianownik (2 pkt).** Dla X v1 podaj pokrycie i średnią zachowanych wartości. Oblicz średnią, którą błędnie uzyskano by po podstawieniu zer za oba B. Uwzględnij rzeczywistą obserwację 0 i porównaj wyniki. Napisz, czy którekolwiek z tych obliczeń pozwala rozpoznać stan organizmu. W jednym zdaniu wyjaśnij, dlaczego wartość 0 nie może zostać usunięta tylko dlatego, że jest niska.

**C. Uzgadnianie kanałów (2 pkt).** Wypisz wszystkie wspólne planowane chwile X i Y. Wskaż, dla których z nich istnieją obie zachowane wartości. Oblicz różnice X minus Y jedynie dla tych par oraz średnią różnic. Nie dopasowuj wierszy tym samym indeksem, ponieważ indeksy mają różne znaczenie czasowe. Nie interpoluj luk. Opisz, ile par z planu udało się wykorzystać.

**D. Wersje (2 pkt).** Zbuduj metrykę wersji v1, v2 i v3 z informacją, ile wartości X zachowano, jaka jest średnia i pokrycie. Rozróżnij zmianę opisu od odzyskania wartości. Wyjaśnij, dlaczego nie wolno sumować liczby pozycji ze wszystkich wersji, jak gdyby każda była odrębnym pomiarem. Opisz, jaką informację o przyczynie luk masz, a jakiej nie.

**E. Krytyczna ocena twierdzenia (2 pkt).** Autor fikcyjnego wpisu promocyjnego pisze, że po usunięciu pustych wierszy zapis stał się gęstszy, zatem rytm biologiczny się poprawił. Napisz trzyzdaniową odpowiedź: wskaż, co się rzeczywiście zmieniło w tabeli, jakie dane byłyby potrzebne do oceny twierdzenia i czego nie można obiecać. Nie używaj określenia diagnoza w odniesieniu do modelu.

**F. Przekazanie informacji (2 pkt).** Sporządź krótką notatkę dla fikcyjnego opiekuna ćwiczenia: identyfikator, wersja, zakres czasu, jednostka, plan, dostępność, sposób łączenia kanałów, ograniczenia i następny krok. Oddziel ustalenie od przypuszczenia. Dołącz protokół dwóch kontroli, które przeprowadzisz przed porównaniem innej tablicy. Jeśli opis okaże się niezupełny, zatrzymaj wnioskowanie, a nie wypełniaj braków domysłem.

## 5. Diagram decyzji

```mermaid
flowchart TD
 A["Odczytaj plan i oś czasu"] --> B{"Znana chwila i jednostka?"}
 B -->|Nie| C["Zaznacz brak metadanych"]
 B -->|Tak| D{"Liczba zachowana?"}
 D -->|Nie| E["Zapisz B, nie zero"]
 D -->|Tak| F["Zachowaj indeks i wartość"]
 E --> G["Raportuj pokrycie"]
 F --> G
 G --> H["Porównuj tylko uzgodnione pary"]
 C --> I["Nie formułuj nieuzasadnionych wniosków"]
 H --> I
```

**Alternatywa tekstowa:** najpierw ustal czas i jednostkę. Jeżeli metadane są nieznane, zgłoś ograniczenie. Jeżeli liczba jest niedostępna, zachowaj oznaczenie B; jeżeli jest dostępna, zachowaj indeks i wartość. Podaj pokrycie i porównaj wyłącznie uzgodnione pary. Nigdy nie zastępuj nieznanego wyjaśnienia wnioskiem o zdrowiu.

## 6. Źródła i materiały międzynarodowe 🌍

Stan sprawdzenia odsyłaczy i publicznych opisów: 25.12.2026. To odsyłacze do źródeł, nie załączniki ani kopie nagrań. Standard jednostek pomaga zrozumieć oznaczenia; nie ustanawia klinicznych progów.

1. USA, PhysioNet, [WFDB 10.7.0](https://www.physionet.org/content/wfdb/10.7.0/) (EN): numery próbek, znaczniki, wspólne i różne częstości oraz ograniczenia jednoczesności.
2. BIPM, [sekunda](https://www.bipm.org/en/si-base-units/second) (EN), oraz [rezolucja CGPM 1 z 2018 r.](https://www.bipm.org/en/committees/cg/cgpm/26-2018/resolution-1): definicje sekundy i herca.
3. Polska, GUM, [sekunda](https://www.gum.gov.pl/pl/wiedza/redefinicja-si/redefinicja-si/sekunda/2612%2Csekunda.html) (PL): krajowy opis jednostki.
4. Słowacja, ÚNMS, [sprawozdanie 2018](https://www.unms.sk/source/2019/vyrocna_sprava/VS%202018_.pdf#page=57) (SK): historyczny kontekst zmian SI.
5. Rosja, VNIIFTRI, [wzorzec czasu i częstotliwości GET 1-2022](https://vniiftri.ru/standards/izmereniya-vremeni-i-chastoty/get-1-2022-gosudarstvennyy-pervichnyy-etalon-edinits-vremeni-chastoty-i-natsionalnoy-shkaly-vremeni/) (RU): przykład realizacji wzorca, nie walidacja urządzenia.
6. Chiny, NIM, [秒（s）- 时间单位](https://www.nim.ac.cn/520/node/4.html) (ZH): historia i definicja jednostki czasu.
7. USA, AHA, [Electrocardiogram](https://www.heart.org/en/health-topics/heart-attack/diagnosing-a-heart-attack/electrocardiogram) (EN): rejestracja aktywności elektrycznej, nie dowolne wnioskowanie o stanie osoby.
8. Międzynarodowe media, BIPM, [Why Measurement Still Matters](https://www.youtube.com/watch?v=S8ThWwTKYD8) (YouTube, EN, materiał związany z 150-leciem Konwencji Metrycznej): na podstawie publicznego opisu wskaż rolę wspólnego standardu. Nie oceniaj uczestnika na podstawie dostępu do filmu; alternatywą jest pozycja 2.

9. Czechy, ČMI, [Koncepce rozvoje národního metrologického systému 2022–2026](https://www.cmi.cz/sites/all/files/public/download/Koncepce%20rozvoje%20NMS%202022-2026_0.pdf#page=14) (CZ): kontekst synchronizacji różnych osi czasu, bez instrukcji wykonawczych.

Materiały metrologiczne nie dowodzą skuteczności tradycyjnych koncepcji bioenergii. W kursie oceniajmy je historycznie i metodologicznie, odrębnie od potwierdzonych pomiarów fizycznych i opieki medycznej.
