# 8.3. ANA, ENA, anty-dsDNA – trzy pytania do wyniku

[Spis](../../course.md) · [Poprzednia pracownia](../08-02/media.md) · [Pytanie H5P](ana.h5p) · [Plansza SVG](badanie.svg) · [Edytowalna plansza XML](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

## Ćwiczenie w parach, 12 minut

Rozwiąż pytanie H5P przed przeczytaniem klucza. Jedna osoba odczytuje wyniki, druga przedstawia objawy. Po każdej karcie zamieńcie się rolami. Wszystkie dane są fikcyjne.

| Oznaczenie | Co ustalić w raporcie | Pułapka |
|---|---|---|
| ANA, przeciwciała przeciwjądrowe | W immunofluorescencji pośredniej (IIF) sprawdź substrat, miano i wzór świecenia | Miano 1:320 nie oznacza czterokrotnie cięższej choroby niż 1:80 |
| ENA, przeciwciała przeciw ekstrahowalnym antygenom jądrowym | Sprawdź listę antygenów, np. SSA/Ro, SSB/La, Sm i RNP | Ujemny panel dotyczy tylko zbadanych swoistości |
| Anty-dsDNA, przeciwciała przeciw dwuniciowemu DNA | Sprawdź metodę, jednostki i zakres danego laboratorium | Z samej nazwy panelu ENA nie wynika, że oznaczono anty-dsDNA |

### Karta A. Wynik znaleziony przypadkowo

Osoba dorosła bez dolegliwości ma dodatnie ANA 1:320 w IIF na komórkach HEp-2. Pyta, czy ma toczeń i czy musi regularnie powtarzać miano. Wyjaśnij różnicę między wynikiem, klasyfikacją i rozpoznaniem. Zapytaj o powód badania, dotychczasowe choroby, leki, obrzęki stawów, zmiany skórne i nieprawidłowości w moczu.

**Klucz.** Dodatnie ANA występuje także u osób zdrowych. W kryteriach EULAR/ACR 2019 dodatnie ANA przynajmniej raz w mianie co najmniej 1:80 na HEp-2 lub równoważny wynik stanowi warunek wejścia. Samo ANA nie daje punktów. Klasyfikacja wymaga co najmniej jednego kryterium klinicznego i co najmniej 10 punktów, przy uwzględnieniu bardziej prawdopodobnych wyjaśnień. Kryteria klasyfikacyjne nie zastępują diagnozy lekarza. Nie planuj seryjnych oznaczeń ANA wyłącznie w celu śledzenia aktywności choroby.

**Odpowiedź dla osoby badanej.** „Wykryto przeciwciała, które mogą występować również bez choroby. Sprawdzimy, dlaczego zlecono badanie i czy są inne nieprawidłowości. Sam ten wynik nie wystarcza do rozpoznania tocznia”.

### Karta B. Nowe objawy zmieniają pilność

U osoby z rozpoznanym toczniem od dwóch dni narastają obrzęki, ilość moczu wyraźnie się zmniejszyła. Kreatynina wzrosła z 72 do 124 µmol/l w 36 godzin. W moczu stwierdzono białko i krew. Panel ENA obejmujący SSA, SSB, Sm i RNP jest ujemny. Wynik anty-dsDNA ma być dostępny za trzy dni.

**Zadanie.** Wskaż, na co nie można czekać, i przekaż informację lekarzowi w dwóch zdaniach.

**Klucz.** Wzrost kreatyniny o 52 µmol/l w 36 godzin spełnia kryterium ostrego uszkodzenia nerek. Potrzebna jest natychmiastowa ocena lekarska. Oceń stan ogólny, ciśnienie, oddychanie i diurezę. Przy niestabilności wezwij pomoc ratunkową. Ujemny panel nie wyklucza zajęcia nerek. Wynik anty-dsDNA może uzupełnić ocenę wraz z C3, C4, osadem moczu i ilościową oceną białkomoczu. Nie przesądza o przyczynie uszkodzenia. Rozważ również działanie leków, zakażenie i inne przyczyny ostrego pogorszenia funkcji nerek. Zobacz [procedurę w rozdziale 7.5](../../7_5_nerki_i_przewod_pokarmowy.md).

**Ocena.** Po jednym punkcie za rozpoznanie ograniczeń ANA, sprawdzenie składu ENA, uwzględnienie metody anty-dsDNA, ocenę dynamiki kreatyniny i pilne przekazanie. Odroczenie pomocy do otrzymania serologii wymaga powtórzenia ćwiczenia.

```mermaid
flowchart TD
 A["Wywiad i badanie"] --> B{"Podejrzenie ostrego uszkodzenia narządu?"}
 B -->|Tak| C["Pilna ocena bez czekania na serologię"]
 B -->|Nie| D{"Objawy sugerują chorobę układową?"}
 D -->|Nie| E["Wyjaśnij ograniczenia izolowanego ANA"]
 D -->|Tak| F["Sprawdź metodę ANA i dobierz badania celowane"]
 F --> G{"Czy wynik odpowiada objawom?"}
 G -->|Tak| H["Oceń zajęcie narządów i zaplanuj konsultację"]
 G -->|Nie| I["Sprawdź skład panelu i inne przyczyny"]
 E -->|Nowe objawy| A
```

## Źródła i prawa do materiałów

Sprawdzono 31.12.2026. Poniższe odsyłacze prowadzą do materiałów wydawców. Nie potwierdzono wspólnej otwartej licencji na reprodukcję. Nie skopiowano ich tabel ani ilustracji.

- [Medycyna Praktyczna – ANA po polsku](https://www.mp.pl/pacjent/objawy/354380%2Cana-badanie-na-obecnosc-przeciwcial-przeciwjadrowych) oraz [Polskie Towarzystwo Reumatologiczne – raport o toczniu w Polsce](https://reumatologia.ptr.net.pl/files/raport-toczen-rumieniowaty-ukladowy-w-polsce-2023.pdf#page=32).
- [American College of Rheumatology – ANA](https://rheumatology.org/patients/antinuclear-antibodies-ana) oraz [EULAR/ACR 2019 – klasyfikacja tocznia](https://pubmed.ncbi.nlm.nih.gov/31383717/).
- [Johns Hopkins Lupus Center – badania krwi](https://www.hopkinslupus.org/lupus-tests/lupus-blood-tests/) i [Mayo Clinic Laboratories – przykład składu panelu ENA](https://www.mayocliniclabs.com/test-catalog/Overview/800224).
- [NICE NG148 – wykrywanie ostrego uszkodzenia nerek](https://www.nice.org.uk/guidance/ng148/resources/acute-kidney-injury-prevention-detection-and-management-pdf-66141786535621#page=14).

## Kontrola przed zajęciami

Pakiet zawiera jedno autorskie pytanie, bez kodu bibliotek. Wymaga [H5P.TrueFalse 1.8 i zależności](https://github.com/h5p/h5p-true-false/blob/master/library.json). Licencja MIT dotyczy kodu biblioteki. Licencja treści pozostała nieokreślona (U). [Definicja pól](https://github.com/h5p/h5p-true-false/blob/master/semantics.json). Po imporcie testowym sprawdź wynik 1/1 za „Fałsz”, 0/1 za „Prawdę”, informację zwrotną i ponowienie próby.
