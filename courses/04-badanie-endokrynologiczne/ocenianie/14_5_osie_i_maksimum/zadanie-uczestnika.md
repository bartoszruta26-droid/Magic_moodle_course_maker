# 14.5. Zadanie oceniane: wymiar maksymalny a porównanie oznaczonych osi 📐

**Kurs badania endokrynologicznego, moduł 14, lekcja [14.5. Symulacje diagnostyki obrazowej](../../14_5_symulacje_diagnostyki_obrazowej.md).** Czas orientacyjny 60 minut. Maksymalnie 12 punktów za pracę pisemną; bank 12 pytań do odrębnej samokontroli. Celem jest sprawdzenie, czy uczestnik potrafi odróżnić wymiar liczbowy od osi jego pomiaru, wykryć nieporównywalność metadanych i odczytywać zakres dokumentacji. Zadanie wykonujemy wyłącznie na papierowych prostokątach i tabelach, bez rzeczywistych obrazów, raportów, urządzeń, kontrastu, promieniowania, próbek, danych pacjentów i procedur diagnostycznych. Nie wolno na podstawie modeli określać wzrostu zmian patologicznych, wskazań do biopsji ani rozpoznania. Materiał do niezależnej recenzji radiologa i endokrynologa przed publikacją.

## 📚 Wiedza do zastosowania

Opis obrazowania może obejmować lokalizację, wymiary, orientację, cechy morfologiczne oraz informacje o porównywanych badaniach. W endokrynologii dane obrazowe uzupełniają ocenę czynności hormonalnej i kontekst kliniczny; jedna liczba geometryczna nie daje odpowiedzi na wszystkie pytania dotyczące funkcji narządu. American College of Radiology udostępnia materiały dotyczące ustrukturyzowanej dokumentacji USG tarczycy, a ISCD podkreśla potrzebę technicznej porównywalności seryjnych pomiarów densytometrycznych. Są to przykłady odrębnych metod i zasad, nie jednolita reguła diagnozowania na podstawie wymiaru. Nie przenosimy kryteriów jednego systemu na drugi.

W teczce dydaktycznej obiekty są prostokątnymi figurami. Każda figura ma własny identyfikator, opis widoku, dwie osie nazwane U oraz V i wskazanie jednostki długości u. Największy wymiar M to większa z obu liczb wyrażonych w tej samej jednostce. M pomija informację, którą z osi jest większa. Iloczyn P=U×V odpowiada polu prostokąta w jednostkach kwadratowych u². Nie jest to objętość, szacunek wielkości guza, powierzchnia narządu ani kliniczny parametr obrazowy. Wymiary modeli nie odpowiadają rzeczywistym danym medycznym. Dodatkowo w dwóch wersjach karty nazwy ekranu X i Y mogą być zamienione względem osi U i V. Uczestnik ma sprawdzić oznaczenie przed obliczeniem różnicy.

Przykład: prostokąt o bokach U=12, V=4 ma maksimum 12 i pole 48. Inny prostokąt o bokach U=12, V=6 ma maksimum nadal 12, lecz pole 72. Podanie wyłącznie maksimum ukrywa zmianę drugiej osi. Natomiast dwa prostokąty o identycznym polu mogą mieć odmienne długości boków. Wiedza o polu nie daje automatycznie pojedynczego wymiaru, a największy wymiar nie opisuje wszystkich cech kształtu. W rzeczywistej diagnostyce wiarygodność pomiaru zależy od metody, warunków i właściwej interpretacji specjalisty; nasze proste równania nie zostają tu przekształcone w kliniczne kryteria.

## 🔎 Przykład rozwiązany krok po kroku

Wyobraź sobie ocenę dwóch papierowych kart tego samego obiektu P-1. Pierwszą kartę opisano jako widok standardowy: X odpowiada U, Y odpowiada V. Liczby X=10, Y=4. Drugą kartę opisano jako widok obrócony: X odpowiada V, Y odpowiada U. Liczby X=5, Y=10. Najpierw przepisujemy odpowiednie osie. Dla pierwszej karty U=10, V=4; dla drugiej U=10, V=5. Następnie obliczamy różnicę w kolejności druga minus pierwsza: ΔU=0, ΔV=+1. Największy wymiar wynosi 10 w obu kartach. Pole wzrosło z 40 do 50 u², czyli o 10 u². W naszym geometrycznym modelu względna różnica pola to 10/40×100=25 procent.

Błędny rachunek polegałby na porównaniu X z X bez ustalenia ich odniesienia: 5−10=−5. Taki wynik dotyczy nazw pól na ekranie, a nie ustalonej osi U ani V. Samo odjęcie jest arytmetycznie poprawne, ale odpowiedź nie dotyczy pytania. Gdyby druga karta nie zawierała mapowania osi, można byłoby opisać maksimum i pole prostokąta jako wielkości niewrażliwe na zamianę nazw obu osi w tym modelu, ale nie obliczać zmian U i V oddzielnie. Warunkiem obliczenia nawet maksimum i pola jest zgodność jednostki, tożsamość obiektu i pewność, że w modelu są to rzeczywiście oba wymiary tej samej figury. W rzeczywistym raportowaniu inne widoki mogą pokazywać inne przekroje, dlatego nie stosujemy takiego uproszczenia do obrazów medycznych.

~~~mermaid
flowchart TD
 A["Karty papierowe z wymiarami"] --> B{"Identyfikator i widok zgodne?"}
 B -->|"Nie lub niepewne"| C["Zapisz ograniczenie porównania"]
 B -->|"Tak, w modelu"| D["Sprawdź jednostkę i mapowanie osi"]
 D --> E{"Oba pola dostępne?"}
 E -->|"Nie"| F["Oznacz brak, nie wpisuj zera"]
 E -->|"Tak"| G["Oblicz maksimum i pole"]
 G --> H["Porównaj wyłącznie zgodne osie"]
 F --> I["Opis zakresu i granic"]
 H --> I
 C --> I
~~~

**Alternatywa tekstowa:** zweryfikuj obiekt, widok, jednostkę, mapowanie osi i kompletność. Następnie oblicz odpowiednie wielkości geometryczne, a różnicę osi podaj tylko wtedy, gdy ustalono zgodność. Brak lub inny obiekt odnotuj osobno.

## 📝 Praca samodzielna na syntetycznych kartach

Wszystkie liczby w poniższej tabeli są jednostkami umownymi. Widok S to standardowy X=U, Y=V; widok O to obrócony X=V, Y=U. Jeżeli nie podano mapowania, X i Y pozostają wyłącznie nazwami pól. Karty opisują płaskie prostokąty. Znak zapytania oznacza brak danych, nie wartość zero.

| Karta | Identyfikator obiektu | Kolejność | Widok | X | Y |
|---|---|---|---|---:|---:|
| A1 | Q | pierwsza | S | 14 | 4 |
| A2 | Q | druga | O | 5 | 14 |
| B1 | R | pierwsza | S | 8 | 6 |
| B2 | R | druga | S | 12 | 4 |
| C1 | T | pierwsza | S | 10 | 3 |
| C2 | T | druga | nieustalony | 10 | 5 |
| D1 | W | pierwsza | S | 7 | 5 |
| D2 | W | druga | S | 7 | ? |
| D3 | Z | druga | S | 7 | 6 |

**A. Oś i pole (3 pkt).** Zapisz U, V, M i P dla A1 i A2. Oblicz zmiany U, V, M, P oraz względną różnicę pola w procentach. Wyjaśnij, dlaczego proste porównanie X z X prowadziłoby tu do niewłaściwego wniosku. Zapisz podsumowanie bez twierdzenia o klinicznym wzroście.

**B. Równe pola versus równe wymiary (3 pkt).** Podaj U, V, M i P dla B1 oraz B2. Oblicz zmiany i sprawdź, czy jednakowe pole oznacza niezmienny kształt. Jakie dodatkowe założenie o kształcie byłoby konieczne, aby móc interpretować samo pole prostokąta jako pełną charakterystykę jego wymiarów? Wskaż, czy można na podstawie pola wywnioskować objętość.

**C. Brak określonej osi i inny obiekt (3 pkt).** W C2 nie wiadomo, czy X odpowiada U lub V, jednak oba podane wymiary należą do prostokąta T, a jednostka jest ta sama. Oblicz maksimum i pole obu kart, następnie zapisz dwa możliwe mapowania C2 i wynikające z nich zmiany osi. W D2 brakuje jednego wymiaru: czy można obliczyć M i P tej karty? Czy D3 stanowi poprawny zamiennik? Wyjaśnij różnicę między brakiem pola i odmiennym obiektem.

**D. Komunikacja i bezpieczeństwo (3 pkt).** Fikcyjna notatka brzmi: „Q zwiększył się o 25 procent, zatem na podstawie tego raportu można rozpoznać chorobę i wybrać procedurę”. Napisz trzyzdaniową poprawę odnoszącą się do geometrycznej miary pola, zachowania osi i granic interpretacji. Wskaż właściwego odbiorcę realnego pytania o obrazowanie. W rzeczywistej sytuacji nowych ciężkich objawów należy korzystać z pilnej odpowiedniej pomocy; zadanie nie służy do ustalania zakresu dalszych badań.

## 🌍 Materiały źródłowe do rozważań

- [ACR TI-RADS](https://www.acr.org/clinical-resources/clinical-tools-and-reference/reporting-and-data-systems/ti-rads) — USA, angielski, zasady struktury opisu USG tarczycy; nie stosujemy ich do prostokątów.
- [ISCD, Official Adult Positions 2023](https://iscd.org/official-positions-2023/) — źródło międzynarodowe, angielski, porównywalność pomiarów.
- [NFZ: Tomografia komputerowa i rezonans magnetyczny](https://www.nfz.gov.pl/dla-pacjenta/informacje-o-swiadczeniach/tomografia-komputerowa-i-rezonans-magnetyczny/) — Polska, polski, informacja o metodach i roli radiologa.
- [RadiologyInfo.org: All About Your Radiology Report](https://www.radiologyinfo.org/en/info/all-about-your-radiology-report) — USA, angielski, edukacyjny opis sekcji raportu.
- 🎬 [Royal Osteoporosis Society: Understanding your osteoporosis diagnosis](https://www.youtube.com/watch?v=hprgJgkHDlU) — Wielka Brytania, angielski, około 2024; edukacja o odrębności informacji z badania i rozpoznania, nie instrukcja dla uczestnika.
- [RSNA: seria materiałów o raportach](https://www.rsna.org/news/2024/june/new-radiologyinfo-series-helps-patients) — USA, angielski, 2024; sposób komunikowania znaczenia dokumentacji.

Linki zweryfikowano w wynikach wyszukiwania 25.12.2026. Nagrania nie kopiowano ani transkrybowano; można wykorzystać opis filmu jako źródło edukacyjne. Pozostałe regiony pominięto z powodu braku zweryfikowanego materiału dla tej konkretnej pracy. Nie zastępujemy aktualnych wytycznych ani konsultacji specjalistycznej.

Oddaj tabelę obliczeń i krótkie odpowiedzi A–D bez danych rzeczywistych osób.
