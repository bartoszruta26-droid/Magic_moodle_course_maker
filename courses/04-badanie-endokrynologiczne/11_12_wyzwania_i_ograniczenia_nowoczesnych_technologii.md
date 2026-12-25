# 11.12. Wyzwania i ograniczenia nowoczesnych technologii

> Materiał praktyczny do recenzji klinicznej, technicznej i prawnej. Przykłady, koszty i wyniki są całkowicie syntetyczne. Nie stanowią walidacji wyrobu medycznego, oceny zgodności prawnej ani wskazań do leczenia. Ćwiczenia nie wykorzystują rzeczywistych danych pacjentów i nie wymagają kontaktu z produkcyjnymi systemami.

## 1. Cele

Uczestnik potrafi przeprowadzić wstępną ocenę użyteczności technologii w endokrynologii, rozróżnić wiarygodność analityczną od klinicznej, rozpoznać ryzyko związane z transferem modelu między populacjami i zmianą metody laboratoryjnej, ocenić koszty i bariery dostępu oraz zaplanować bezpieczne przekazanie problemu odpowiedzialnym specjalistom. Potrafi wskazać źródło i wersję danych, wyjaśnić ograniczenia użytkownikowi i odróżnić system wspomagający od osoby odpowiedzialnej za decyzję.

## 2. Mapa ryzyka nowej technologii

Przyjmijmy fikcyjny system, który pobiera wyniki laboratoryjne z różnych placówek i proponuje listę informacji do sprawdzenia podczas konsultacji endokrynologicznej. Nie analizuje rzeczywistych pacjentów i nie prowadzi automatycznej terapii. Przed rozważeniem użycia w praktyce należy określić przeznaczenie, użytkownika, zakres danych, wymagania kliniczne, odpowiedzialność, procedurę awaryjną oraz to, jak udokumentować i monitorować skutki.

WHO [1] wskazuje m.in. potrzebę ochrony autonomii, bezpieczeństwa, transparentności, odpowiedzialności i równości w stosowaniu AI w zdrowiu. FDA odsyła do zasad GMLP obejmujących cały cykl życia technologii [2]. Nie są one same w sobie potwierdzeniem dopuszczenia konkretnego urządzenia ani uniwersalnym zastępstwem właściwego prawa.

| Obszar | Pytanie kontrolne | Przykładowy dokument |
|---|---|---|
| Przeznaczenie | Do jakiego zadania system jest przeznaczony? | opis wskazań i ograniczeń |
| Jakość danych | Jak sprawdzono metodę, jednostkę i identyfikację próbki? | raport walidacji |
| Wydajność kliniczna | Czy wynik przekłada się na użyteczność dla odpowiedniej populacji? | protokół badania |
| Dostępność | Czy pacjent ma alternatywną drogę kontaktu? | analiza dostępności |
| Ryzyko | Co jest skutkiem pominięcia lub błędnego alarmu? | rejestr zagrożeń |
| Odpowiedzialność | Kto weryfikuje i może odrzucić wynik? | procedura i przypisanie ról |

## 3. Stacja A — standaryzacja i porównywalność pomiarów

Prowadzący rozdaje fikcyjne wyniki tego samego umownego analitu. Dla próbki X metoda A raportuje 40 jednostek U, a metoda B 44 U; nie podano porównania metody w tym zakresie. Różnica liczbowa wynosi 4 U, a w stosunku do metody A 4/40 × 100% = 10%. Nie jest to dowód błędu B o 10% względem prawdy, ponieważ A nie jest ustanowioną metodą referencyjną. Jeżeli różnią się jednostki, przed obliczeniem konieczne jest sprawdzenie ich przeliczalności oraz rodzaju wielkości mierzonej. Nie wolno zestawiać wartości tylko dlatego, że mają podobny zakres.

Materiały IFCC [3] przypominają, że harmonizacja oraz odniesienie do procedur referencyjnych mają służyć porównywalności, ale nie gwarantują poprawności każdej pojedynczej próbki. Przed analizą zmiany wyniku sprawdź: identyfikację analitu, jednostkę, metodę, wersję odczynnika, zakres właściwy dla metody, warunki pobrania, niepewność, kontrolę jakości i datę. W przypadku braków zapisz „nie można ocenić porównywalności”. Nie zgaduj wartości referencyjnej ani nie modyfikuj terapii na podstawie tego ćwiczenia.

## 4. Stacja B — testowanie algorytmu i równość dostępu

Fikcyjne narzędzie klasyfikuje syntetyczną cechę Y w dwóch grupach dydaktycznych. W każdej jest 40 obserwacji z Y i 160 bez Y. W grupie A wykrywa 36 z 40 przypadków i zgłasza 16 fałszywych alarmów; w grupie B wykrywa 24 z 40 i zgłasza również 16 fałszywych alarmów.

| Wskaźnik | Grupa A | Grupa B |
|---|---:|---:|
| TP / FN | 36 / 4 | 24 / 16 |
| FP / TN | 16 / 144 | 16 / 144 |
| Czułość | 36/40 = 90% | 24/40 = 60% |
| Swoistość | 144/160 = 90% | 144/160 = 90% |
| PPV | 36/52 = 69,23% | 24/40 = 60% |

Łączna czułość = (36+24)/80 = 75%. Różnica czułości grup wynosi 30 punktów procentowych, co może zostać ukryte przez samą miarę zbiorczą. Są to dane ćwiczeniowe o równej częstości Y, bez przedziałów ufności; nie wystarczają do oceny rzeczywistego algorytmu, dyskryminacji ani decyzji terapeutycznej.

Pytania: jakie grupy były reprezentowane w zbiorze uczącym? Czy test był niezależny? Czy dane są kompletne i porównywalne? Czy wynik jest kalibrowany? Jak monitorować zmianę jakości po aktualizacji? Jakie znaczenie mają fałszywie ujemne i dodatnie wyniki dla pacjenta? Właściwą reakcją na niewyjaśnioną rozbieżność jest skierowanie do zespołu walidacyjnego i ograniczenie użycia zgodnie z zatwierdzonymi procedurami, nie samowolna zmiana progu.

## 5. Stacja C — koszty, dostępność i decyzja o pilotażu

Fikcyjne miesięczne koszty narzędzia: licencja 600 zł, szkolenie rozliczone miesięcznie 300 zł, utrzymanie 200 zł. Koszt stały = 1100 zł. Przy 100 obsłużonych zadaniach koszt stały na zadanie wynosi 11 zł, a przy 50 — 22 zł. Zestawienie nie obejmuje robocizny, infrastruktury, kosztu niepotrzebnej diagnostyki, serwisu, przestojów, migracji i wycofania rozwiązania. Nie dowodzi efektywności kosztowej. Grupa dopisuje brakujące koszty oraz korzyści wymagające niezależnego pomiaru.

Sprawdź, czy urządzenie może być obsługiwane przez osobę ze słabszym wzrokiem, czy komunikat zawiera jasną informację o ograniczeniach, czy dostęp do opieki nie jest uzależniony wyłącznie od smartfona i Internetu. W przypadku potrzebujących wsparcia przygotuj równoważną ścieżkę niecyfrową.

## 6. Stacja D — prywatność, cyberbezpieczeństwo i zgoda

RODO [4], w szczególności art. 5, 9 i 32, określa zasady przetwarzania, ochronę szczególnych kategorii danych oraz środki bezpieczeństwa stosownie do ryzyka. Dane zdrowotne i genetyczne są szczególnie chronione. Zgoda na badanie nie jest automatyczną zgodą na każde inne użycie danych, a zgoda nie jest jedyną możliwą podstawą prawną. Weryfikacja podstawy, celu i obowiązków wymaga udziału właściwych osób w organizacji.

W przygotowanym fikcyjnym schemacie podróży danych zaznacz miejsce pobrania, przekazanie, przechowywanie, dostęp użytkownika, kopie i usunięcie. Ustal, które pola są niezbędne, kto ma dostęp i jak rejestruje się zmianę. Pseudonimizacja nie jest automatycznie anonimizacją. W zajęciach stosuj tylko sztuczne pola, bez nazwisk, numerów PESEL, prawdziwych plików i metadanych. Nie wysyłaj dokumentacji do publicznego czatu lub zewnętrznej aplikacji. W przypadku podejrzenia incydentu postępuj według zatwierdzonego planu organizacji, zabezpiecz przekazanie informacji właściwemu administratorowi; nie eksperymentuj na systemach produkcyjnych.

## 7. Sześć przypadków kontrolnych

| Scenariusz | Rozwiązanie |
|---|---|
| Algorytm nie obsługuje nowej jednostki wyniku | zablokować niezweryfikowaną interpretację i skierować do właściwego zespołu |
| Łączne wyniki ukrywają gorszą czułość podgrupy | zanalizować podgrupy i ograniczenia walidacji |
| Aktualizacja zmienia format danych | wymaga kontrolowanego testu i readbacku |
| Pacjent nie ma smartfona | zapewnić alternatywną ścieżkę dostępu |
| Osoba chce wrzucić prawdziwe wyniki do testowego narzędzia | nie używać, zastąpić syntetycznymi danymi |
| System daje uspokajający wynik mimo poważnych objawów | pierwszeństwo pilnej oceny profesjonalnej, nie decyzja algorytmu |

## 8. Karta decyzji i ocena

Karta: cel, populacja, wersja metody/modelu, jakość dowodów, ograniczenia, koszt i dostępność, odpowiedzialny, sposób eskalacji, plan awaryjny i termin ponownej kontroli. Po 0–4 punkty za pięć obszarów: metody i obliczenia, ocena walidacji, dostępność i koszty, ochrona danych, bezpieczne decyzje. Maksimum 20. Użycie realnych danych bez właściwej podstawy lub automatyczna zmiana terapii poza kompetencjami oznaczają konieczność poprawienia ćwiczenia bez względu na punktację.

## Bibliografia

1. WHO. [Ethics and governance of artificial intelligence for health](https://www.who.int/publications/i/item/9789240029200). 2021.
2. FDA. [Good Machine Learning Practice for Medical Device Development: Guiding Principles](https://www.fda.gov/medical-devices/super-intelligence-enabled-medical-devices/good-machine-learning-practice-medical-device-development-guiding-principles).
3. IFCC. [eJIFCC, Vol. 27 No. 1, harmonization and standardization of laboratory medicine](https://cms.ifcc.org/media/406607/eJIFCC2016Vol27No1pp015_022.pdf). 2016.
4. UE. [Rozporządzenie 2016/679, art. 5, 9, 32](https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX%3A32016R0679).

Dostęp 25.12.2026. Przed użyciem klinicznym konieczne byłyby niezależne badania i właściwe procedury dopuszczenia; tutaj nie przeprowadzono żadnego rzeczywistego wdrożenia. Recenzja i import Moodle pozostają otwarte.
