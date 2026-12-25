# Zadanie oceniane 6.6 — D-dimery: jednostki, rodzaj skali i pochodzenie wyniku

## 🎯 Cel i organizacja

Czas: 45 minut. Materiały: karta uczestnika, kalkulator lub arkusz tekstowy. Zadanie uzupełnia rozdział [6.6. Zatorowość płucna](../../6_6_zatorowosc_plucna.md). Po zaliczeniu uczestnik potrafi zachować nazwę rodzaju jednostki FEU lub DDU podczas konwersji przedrostków, odróżnić zmianę zapisu od nowego oznaczenia, rozpoznać brak rodzaju jednostki i metody oraz sporządzić notatkę z ograniczeniem. Oceniana jest analiza danych, a nie kwalifikowanie pacjenta do dalszych badań.

**Bezpieczeństwo:** wszystkie raporty, identyfikatory, liczby i metody są wymyślone. Nie odpowiadają ludziom, rzeczywistym normom ani zakresom decyzji. Nie wykorzystujemy własnych wyników, nie pobieramy materiału, nie wykonujemy oceny prawdopodobieństwa klinicznego u osób, nie stosujemy progów D-dimerów ani nie wykluczamy zatorowości płucnej. Nie dobieramy badań, nie podejmujemy decyzji o leczeniu i nie określamy pilności na podstawie liczby. Polecenia dotyczą wyłącznie porównania arytmetycznego i jakości papierowych fikcji.

## 🧠 Wprowadzenie

D-dimery są związanymi z degradacją usieciowanej fibryny produktami procesu fibrynolizy. Oznaczenia D-dimerów mogą dostarczyć ważnej informacji w kontekście podejrzenia żylnej choroby zakrzepowo-zatorowej, ale ich wynik nie określa bezpośrednio miejsca, wielkości ani przyczyny zakrzepu. Zwiększenie wartości może mieć różne przyczyny. Znaczenie wyniku w ocenie podejrzenia PE zależy od oceny klinicznej, rodzaju testu oraz zwalidowanej ścieżki diagnostycznej. Wytyczne AHA/ACC z 2026 r. i NICE NG158 przedstawiają różne elementy tej oceny [1, 2]. W kursie nie stosujemy ich algorytmów do rzeczywistych osób.

FEU (fibrinogen equivalent units) i DDU (D-dimer units) to odmienne konwencje odniesienia masowego w oznaczeniach. Nie są jedynie dwoma zapisami prefiksu jednostki. W materiałach laboratorium może widnieć np. mg/L FEU, µg/L FEU lub ng/mL FEU. Zmiana przedrostka jest zwykłą konwersją wymiarową: 1 mg = 1000 µg, a 1 µg = 1000 ng. Jeden litr jest równy tysiącu mililitrów. Dlatego liczba wyrażona w µg/L jest liczbowo równa wartości w ng/mL, przy zachowaniu tego samego rodzaju odniesienia. Typ FEU lub DDU musi pozostać przy wartości.

Przybliżona relacja między FEU i DDU opisana w literaturze nie jest dokładnym, uniwersalnym przelicznikiem wszystkich metod. Zestawy oznaczeń mogą różnić się kalibracją, swoistością i charakterystyką walidacji. Rekomendacje chorwackiego towarzystwa diagnostyki laboratoryjnej opublikowane w zasobach EFLM oraz materiał RCPA podkreślają znaczenie podawania rodzaju jednostki i metody [3, 4]. W innej pracowni równa liczba może pochodzić z odmiennie zdefiniowanego oznaczenia. Podczas naszego warsztatu nie przeliczamy FEU na DDU ani odwrotnie. Zmieniamy wyłącznie przedrostki w ramach tego samego odniesienia i rozpoznajemy brak danych. Jeżeli nie podano rodzaju jednostki, konwersja samej masy nadal nie odtwarza brakującej informacji.

**Pochodzenie wyniku** jest równie ważne jak zapis jednostki. Wydruk papierowy, ponowne pobranie kopii, wpis w wypisie i raport źródłowy mogą odnosić się do jednego oznaczenia. Zmiana zapisu jednostki nie jest nowym pobraniem ani nową obserwacją biologiczną. Jeżeli wydruk skorygowano, należy zachować jego historię i status. W przypadku dwóch różnych metod nie wolno uznać równych liczb za dowód braku zmiany biologicznej, ponieważ brakuje udokumentowanej porównywalności. Jeśli wynik zawiera znak nierówności, odtworzenie dokładnej liczby przez usunięcie znaku tworzy nieuprawnioną precyzję.

```mermaid
flowchart TD
A["Papierowy raport D-dimerów"] --> B["Sprawdź identyfikator, metodę i jednostkę"]
B --> C{"Czy rodzaj FEU lub DDU jest znany?"}
C -->|Nie| D["Oznacz brak rodzaju oznaczenia"]
C -->|Tak| E["Zachowaj FEU lub DDU podczas konwersji przedrostków"]
E --> F{"Czy dane mają zgodny typ i metodę?"}
F -->|Nie| G["Nie porównuj wyniku z obcym kryterium"]
F -->|Tak| H["Porównaj wyłącznie liczby ćwiczeniowe"]
D --> I["Udokumentuj ograniczenie, bez rozpoznania"]
G --> I
H --> I
```

Alternatywa tekstowa: sprawdź tożsamość, metodę i jednostkę. Jeśli brak FEU lub DDU, odnotuj brak. Jeśli rodzaj jest znany, zachowaj go podczas konwersji jednostek masy i objętości. Porównuj modelowe liczby wyłącznie w zgodnym rodzaju i metodzie. Każde ograniczenie zachowaj w raporcie. Nie przypisuj rozpoznania.

## 🔎 Przykład rozwiązany (nieoceniany)

Raport E, oznaczenie E-01: 0,87 mg/L FEU, metoda M1. W wypisie ta sama wartość widnieje jako 870 µg/L FEU, identyfikator E-01, kopia. Konwersja: 0,87 × 1000 = 870 µg/L FEU. Tę samą liczbę można wyrazić jako 870 ng/mL FEU. Są to trzy zapisy jednej wartości, nie trzy wykonane testy. Jeżeli inny raport podaje 870 ng/mL DDU, nie można uznać go za równoważny na podstawie równej liczby. Brak danych o metodzie porównawczej pozostawia rozbieżność nieustaloną. Wniosek: „E-01: zgodność zapisu jednostek wewnątrz FEU, kopia tego samego oznaczenia. Wyniku DDU nie utożsamiono z FEU; brak danych o porównywalności”. Nie podajemy klasyfikacji klinicznej.

## 📝 Część oceniana (20 punktów)

Wszystkie rekordy odnoszą się do fikcyjnych materiałów. M1 i M2 są umownymi, niezidentyfikowanymi metodami. Klasyfikacja kliniczna nie jest dostępna i nie stanowi zadania.

| Karta | Identyfikator oznaczenia | Wartość i jednostka | Metoda | Źródło |
|---|---|---|---|---|
| A | P-01 | 0,76 mg/L FEU | M1 | raport źródłowy |
| B | P-01 | 760 µg/L FEU | M1 | kopia raportu A |
| C | P-02 | 760 ng/mL DDU | M2 | inny raport |
| D | P-03 | 0,76 mg/L | nie podano | brak typu odniesienia |
| E | P-04 | <0,13 mg/L FEU | M1 | wynik z nierównością |
| F | P-05 | 0,91 mg/L FEU | M2 | bez danych o zgodności M1 i M2 |

**Zadanie 1 (4 punkty).** Przelicz A na µg/L FEU i ng/mL FEU. Wskaż, czy B jest nowym oznaczeniem. Wyjaśnij, dlaczego konwersja nie zmienia rodzaju FEU.

**Zadanie 2 (4 punkty).** Porównaj B i C: podaj ich liczby w µg/L z zachowaniem rodzaju. Czy równe liczby potwierdzają równą wartość oznaczenia? Jaką dodatkową różnicę rejestruje kolumna „metoda”? Nie przeliczaj DDU na FEU.

**Zadanie 3 (4 punkty).** Przepisz D jako µg/L z zachowaniem tego, czego nie podano. Wymień dwa brakujące pola. Czy możesz na tej podstawie przypisać rodzaj FEU lub DDU?

**Zadanie 4 (4 punkty).** Zapisz E po konwersji do µg/L FEU, zachowując właściwy znak. Wyjaśnij, dlaczego nie wolno przedstawić go jako dokładnej liczby ani jako wartości zero.

**Zadanie 5 (4 punkty).** Porównaj A i F w zakresie typu jednostki, liczby i metody. Sporządź krótką notatkę dotyczącą granic porównania. Wypisz co najmniej dwie informacje, które powinny być dostępne przed dalszą profesjonalną oceną. Nie proponuj procedury, progu, rozpoznania ani leczenia.

Oddaj kartę z obliczeniami, opisem i ograniczeniem. Własne wyniki zdrowotne nie są potrzebne ani dopuszczalne w zadaniu.

## 📚 Materiały

1. [AHA/ACC 2026, wytyczne dotyczące ostrej zatorowości płucnej](https://www.jacc.org/doi/10.1016/j.jacc.2025.11.005) — kontekst profesjonalnej interpretacji, nie algorytm kursanta.
2. [NICE NG158, venous thromboembolic diseases](https://www.nice.org.uk/guidance/ng158/chapter/Recommendations) — odrębność wyniku laboratoryjnego od szerszego procesu.
3. 🇭🇷 [Rekomendacje laboratoryjne dotyczące D-dimerów, EFLM, Chorwacja 2019](https://eflm.eu/upload/docs/Croatia-2019-Coagulation_ENG.pdf) — raportowanie metody i rodzaju jednostki.
4. 🇦🇺 [Royal College of Pathologists of Australasia, D-Dimer](https://www.rcpa.edu.au/pathology-resources/rcpa-manual/pathology-tests/d/d-dimer/d-dimer) — terminologia i różnice metod.
5. 🇵🇱 [Polskie Towarzystwo Kardiologiczne, informacja o zatorowości płucnej](https://dlapacjenta.ptk.waw.pl/choroba/zatorowosc-plucna), [materiał wideo Polskiego Towarzystwa Chorób Płuc o współpracy w diagnostyce](https://www.youtube.com/watch?v=245EfykOLCo). 🌍 [ADLM, rozmowa fachowa o ograniczeniach D-dimerów](https://myadlm.org/science-and-research/journal-of-applied-laboratory-medicine/jalm-talk/2019/d-dimer-common-assay) — komunikowanie nazwy jednostki. Sprawdzono dostępne opisy 25.12.2026; pełnego nagrania nie oglądano. Nie kopiujemy slajdów, dźwięku ani nagrań. Materiały nie zastępują profesjonalnej oceny.

**Zapamiętaj:** prefiks jednostki, rodzaj odniesienia, metoda i tożsamość oznaczenia to cztery osobne informacje.
