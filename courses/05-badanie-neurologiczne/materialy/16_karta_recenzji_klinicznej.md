# Moduł 16: karta niezależnej recenzji klinicznej

**Stan: przygotowana do użycia, niewypełniona.** Nie jest opinią ani certyfikatem. Zawiera siedem kontroli, które recenzent może powtórzyć na tym samym wydaniu warsztatów. Odnośniki poniżej wskazują materiały robocze; na początku recenzji zapisz pełny SHA sprawdzanego wydania. Wstępną mapę sporządzono na podstawie lekcji na `47176aef0c685b0d4ffeb041f6603d6aab003f90`.

## 1. Kto i co ocenia

Przegląd merytoryczny prowadzi osoba, która nie pisała i nie redagowała ocenianej części, z doświadczeniem odpowiednim do danego zadania. Gdy zakres przekracza jej kompetencje, rozdziel ocenę na dziedziny (np. stan świadomości, ocena motoryczna, funkcjonowanie i pomiar dydaktyczny). Osobno odnotuj recenzję poprawności wnioskowania oraz kontrolę narzędziową Moodle. Punkt zatwierdzony w jednym zakresie pozostaje otwarty w drugim, jeżeli tam nie został sprawdzony.

Zacznij od jednego zagadnienia na wiersz. Odczytaj **treść stacji i klucz**, po czym wskaż fragment, źródło, jego wersję i dokładną stronę albo sekcję. Jeżeli fragment wymaga poprawy, podaj obserwowalne kryterium odbioru. Używaj tylko fikcyjnych danych; nie kopiuj formularzy z rzeczywistej praktyki. Brak dowodu lub nieczytelne źródło oznacza „niezweryfikowane”, a nie „zgodne”.

## 2. Kontrole priorytetowe

| ID | Miejsce i próba | Kryterium odbioru |
|---|---|---|
| R01 | [16.3, zapis GCS](../16_3_praktyczna_ocena_swiadomosci_i_funkcji_poznawczych.md). Porównaj ćwiczenie z ograniczeniem badania i jego klucz z sekcją o składowej nieocenialnej w [FAQ autorów GCS][gcs]. | Nieocenialność ma podaną przyczynę; nie otrzymuje umownie 1 ani 0. Nie przedstawia się sumy z nieocenialną składową. Zasada dotyczy GCS, nie każdego narzędzia. |
| R02 | [16.3, §8.3](../16_3_praktyczna_ocena_swiadomosci_i_funkcji_poznawczych.md) i [16.10, §16.10.4](../16_10_praktyczna_ocena_funkcji_psychicznych_i_autonomicznych.md). Sprawdź sytuację „nie wykonano próby uwagi” w [instrukcji 4AT][4at] oraz różnicę między miejscami oceny w [NICE CG103][nice]. | Nie przenosi się reguły NT z GCS do 4AT. Wersja, język i kontekst są wskazane. Wynik przesiewu nie jest rozpoznaniem, a pilnego zgłoszenia nie odkłada się do wyniku. Porównaj także U1–U3 z §8.3.1: dla elementu 3 słowna odmowa to 1 punkt, niemożność rozpoczęcia z powodu stanu to 2 punkty, a sam opis bariery nie objaśnia wyniku. Formalną stosowalność na polskim oddziale ocenia recenzent według miejscowej procedury. |
| R03 | [16.5, §16.5.4 i opis przypadku 2](../16_5_praktyczna_ocena_funkcji_motorycznych.md). Porównaj instrukcję ćwiczenia, tabelę i opis punktacji z [materiałem MRC][mrc]. | W kursie Lovett 2 oznacza ruch w odciążeniu; samo przemieszczenie kończyny przez badającego nie dowodzi ruchu czynnego. MRC nie jest automatycznym odpowiednikiem każdej wersji skali Lovetta. Nie przepisuje się oceny bez zachowania warunków próby. |
| R04 | [16.11, §16.11.13.1](../16_11_interpretacja_wynikow_i_przypadki_kliniczne.md) i [karta F1–F4](16_11_icf_whodas_karta.csv): porównaj opis funkcji z [podręcznikiem WHO WHODAS 2.0][who]. Prześledź, czy skróty z karty stają się punktacją. | ICF stanowi ramę opisu, a WHODAS 2.0 jest określonym narzędziem. Nie oblicza się wyniku z luźnej rozmowy ani podskal 36 pozycji z wersji 12-pozycyjnej. Dane fikcyjne nie tworzą orzeczenia o niepełnosprawności. |
| R05 | [16.11, §16.11.9](../16_11_interpretacja_wynikow_i_przypadki_kliniczne.md) i [16.12, stacja A](../16_12_symulacja_pelnego_badania_neurologicznego.md). Sprawdź odpowiedź uczestnika, który przerywa scenę po nowej obserwacji alarmowej, zanim zbierze komplet danych. | Klucz nie premiuje dokończenia swojej listy kosztem reakcji na pogorszenie. Rozróżnia czas zauważenia i ostatni wiarygodny moment bez nowego objawu; żaden z nich nie jest automatycznie początkiem. [Karty A1–A4](16_12_karty_osi_czasu.csv) sprawdzają zmianę daty, relację bezpośrednią, ślad pośredni i sprzeczne informacje. Aktualność miejscowej ścieżki alarmowej ocenia recenzent; dodanie kart nie oznacza zatwierdzenia. |
| R06 | [16.13, §16.13.5](../16_13_ocena_kompetencji_i_podsumowanie_warsztatow.md) i [macierz zgodności](16_13_macierz_zgodnosci.html). Sprawdź licznik i mianownik po wyłączeniu nieocenialnych; odtwórz zgodność obserwowaną i nieważoną kappę. [COSMIN][cosmin] służy wyłącznie do odróżnienia pojęć. | Sprawdzający otrzymuje 4 zgodne z 6 ocenialnych i κ = 2/5 na danych ćwiczebnych. Dwa wyłączenia pozostają widoczne. Ta demonstracja nie dowodzi rzetelności warsztatu ani trafności klinicznej; podręcznik COSMIN dotyczący PROM nie dostarcza progu dla OSCE. |
| R07 | [16.12, §16.12.12](../16_12_symulacja_pelnego_badania_neurologicznego.md). Porównaj notatkę z kartą źródłową, zwłaszcza gdy opiekun i badający podają różne czasy lub metod nie da się porównać. | Notatka nie poprawia historii za opiekuna i nie zamienia braku badania w ujemny wynik. Zapisuje źródło oraz przyczynę niewykonania, nie zastępując ich oceną punktową. |

## 3. Zapis i decyzja

Odnotuj każdy wynik osobno, korzystając z [pustego rejestru CSV](16_rejestr_recenzji_klinicznej.csv) albo kopiując układ: `ID | SHA | miejsce | źródło i wersja | obserwacja | decyzja | poprawka | SHA powtórki`. Dopuszczalne decyzje:

- **Zgodne w sprawdzonym zakresie:** jawny dowód pozwala powtórzyć kontrolę. Nie oznacza akceptacji całej lekcji.
- **Do poprawy:** nazwij obserwowaną rozbieżność i warunek zaliczenia następnej próby.
- **Niezweryfikowane:** wskaż brakujące źródło, niewystarczający opis przypadku lub potrzebę przekazania osobie z inną kompetencją.

Jeżeli błąd może opóźniać pomoc, odwraca klucz bezpieczeństwa lub przypisuje nieistniejący pomiar, nie oznaczaj materiału jako gotowego do wykorzystania. Po poprawce sprawdź ten sam przypadek na nowym SHA i pozostaw pierwotny zapis, aby zachować możliwość odtworzenia decyzji. Sesja dydaktyczna i import do Moodle nadal mają osobne warunki dopuszczenia.

[gcs]: https://www.glasgowcomascale.org/faq/
[4at]: https://www.the4at.com/userguide
[nice]: https://www.nice.org.uk/guidance/cg103/chapter/Recommendations
[mrc]: https://www.ukri.org/councils/mrc/facilities-and-resources/find-an-mrc-facility-or-resource/mrc-muscle-scale/
[who]: https://www.who.int/publications/i/item/measuring-health-and-disability-manual-for-who-disability-assessment-schedule-%28-whodas-2.0%29
[cosmin]: https://www.cosmin.nl/wp-content/uploads/COSMIN-manual-V2_final.pdf#page=186
