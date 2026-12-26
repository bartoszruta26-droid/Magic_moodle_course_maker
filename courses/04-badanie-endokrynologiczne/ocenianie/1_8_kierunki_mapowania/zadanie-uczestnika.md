# 1.8. Zadanie oceniane: współpraca interdyscyplinarna i wspólny słownik pojęć

**Kurs:** Badanie endokrynologiczne, rozdział 1.8 „Znaczenie interdyscyplinarności w endokrynologii”. Jest to odrębne zadanie sprawdzające praktyczną kompetencję rozpoznawania zakresu pojęć w dokumentacji przekazywanej między współpracującymi zespołami. Tabele dotyczą wyłącznie fikcyjnej redakcji materiałów dydaktycznych. Nie zawierają rzeczywistych dokumentów, kodów chorób, danych osobowych, decyzji medycznych lub instrukcji postępowania klinicznego. Uczymy się logiki języka i pochodzenia informacji; nie wykonujemy zmian systemów informatycznych ani prawdziwych mapowań klinicznych.

**Czas:** 75 minut. Materiały: ten arkusz, ołówek, kartki do rysowania zbiorów. Samodzielnie przygotuj dokument odpowiedzi, w którym każde mapowanie ma kierunek, określone wersje i uzasadnienie. W razie braku definicji nie zgaduj. Umiejętność jawnego zaznaczenia nierozstrzygniętego mapowania jest równie ważna jak oznaczenie równoważności. Klucz oraz szczegółowa rubryka są oddzielne.

## 📚 Wprowadzenie: wspólna etykieta nie gwarantuje wspólnego znaczenia

W interdyscyplinarnej współpracy różne zespoły mogą używać tego samego słowa w innym znaczeniu albo różnych słów w identycznym znaczeniu. Zależy to od tego, jaką czynność lub stan opisano, do jakiego obiektu odnosi się zapis oraz na jaką potrzebę organizacyjną odpowiada słownik. Pracownia tłumaczy to przez sztuczne słowniki opisujące redagowanie i archiwizację plansz edukacyjnych. Istotą nie jest techniczna wymiana danych, lecz semantyczna odpowiedzialność: osoba odbierająca kartę powinna wiedzieć, czy jej pojęcie obejmuje dokładnie to samo, coś węższego lub szerszego, czy relacja pozostaje niepewna. To kompetencja przydatna przy rozmowie o wspólnej dokumentacji, nie instrukcja jej wdrożenia.

W oficjalnym HL7 FHIR R5 ConceptMap relacja między źródłem i celem jest opisana kierunkowo [1,2]. W3C SKOS udostępnia pojęcia dokładnych, hierarchicznych i asocjacyjnych relacji między słownikami [3]. Są to formalne standardy o określonych zasadach, których nie utożsamiamy wprost. W naszej grze wykorzystujemy ich ogólną ideę: trzeba jawnie określić role i zachować wersje. Nie budujemy zasobu FHIR, nie używamy kodów klinicznych, nie przyjmujemy, że fikcyjne symbole są elementami jakiegokolwiek rzeczywistego standardu.

| Relacja w grze (źródło → cel) | Sens w prostym modelu zbiorów | Konsekwencja |
|---|---|---|
| Równoważne | Obie definicje obejmują identyczny zakres | W modelu można zachować informację o znaczeniu, ale identyfikatory źródłowe nadal różne |
| Źródło węższe | Źródło jest właściwą częścią celu | Przekazanie do kategorii ogólniejszej może stracić szczegół |
| Źródło szersze | Cel jest właściwą częścią źródła | Sam kod źródłowy nie uzasadnia wyboru szczegółowej kategorii celu |
| Powiązane, inny zakres | Istnieje relacja, ale nie stwierdzamy równoważności ani prostego zawierania | Nie wolno użyć jako zamiennika |
| Jawnie niepowiązane | Oceniono konkretną parę i ustalono brak powiązania w podanym kontekście | Nie tworzymy mapowania tej pary |
| Nieocenione | Brak wystarczających danych albo oceny | Nie oznacza braku relacji, lecz brak ustalenia |

Słowo „niepowiązane” nie jest automatycznie rozpoznawalne z pustej komórki. Podobnie słowo „powiązane” nie oznacza identycznych zakresów. W terminologii FHIR R5 istnieje m.in. kod relacji `not-related-to`, oznaczający jawne twierdzenie o niepowiązaniu konkretnej pary, natomiast brak mapowania wymaga odrębnego ujęcia. Nie przenosimy tej reguły wprost do realnych systemów; w arkuszu rozróżniamy ją jako dwie logiczne kategorie.

Dla matematycznego przykładu zbiorów właściwe zawieranie ma czytelny kierunek. Jeśli S2 obejmuje wyłącznie b, a T2 obejmuje b i c, to S2 jest węższe niż T2. Jeśli odwrócimy role, T2 jest szersze od S2. Ale sama relacja odwrotna nie oznacza, że każdy dokument z kategorii T2 był pierwotnie S2. Mała strzałka powrotna na rysunku nie odtwarza automatycznie zagubionego szczegółu. Seria mapowań w rzeczywistych słownikach zależy od kontekstu, dlatego dokumentacja mapowania powinna ujawniać źródło, cel, wersje, zakres i podstawę oceny. Przekazanie syntetycznej informacji nie jest tym samym co zachowanie źródłowej treści.

## 🔎 Rozwiązany przykład

Redakcja Alfa i redakcja Beta mają osobne słowniki dla papierowych kart. Symbole a, b, c, d, e reprezentują pięć typów czynności edytorskich, a nie osoby czy kliniczne wyniki. Zbiór w definicji dokładnie wyznacza zakres pojęcia w fikcyjnej grze.

| Alfa v1 | Nazwa | Zakres | Beta v1 | Nazwa | Zakres |
|---|---|---|---|---|---|
| S1 | Przekazanie egzemplarza | {a} | T1 | Dostarczenie egzemplarza | {a} |
| S2 | Przeczytanie podpisu | {b} | T2 | Zapoznanie się z częścią | {b,c} |
| S3 | Edycja opisu | {d,e} | T3 | Korekta literówki | {d} |
| S4 | Praca redakcyjna | {b,d} | T4 | Praca językowa | {c,d} |
| S5 | Zamknięcie koperty | {e} | T5 | Dostarczenie egzemplarza | {a} |

S1 i T1 są równoważne w grze, choć etykiety są inne. S2 jest węższe niż T2; b należy do większego zbioru b,c. Jeżeli na etapie przekazania pozostanie tylko T2, odbiorca nie może stwierdzić, czy żądane było b, czy c. S3 jest szersze niż T3, ponieważ obejmuje również e; zapis S3 nie uzasadnia zastąpienia go jednoznacznie przez T3. S4 i T4 częściowo pokrywają się przez d, lecz żaden zbiór nie zawiera całego drugiego. W tej grze nazywamy je powiązanymi bez prostego zawierania i pozostawiamy oryginalną etykietę. S5 i T5 są jawnie niepowiązane w kontekście typów czynności, zgodnie z podanymi definicjami, mimo że obie dotyczą papierowych przedmiotów. Sama redakcja Beta ma dwie pozycje T1 i T5 o identycznych definicjach; to także pokazuje, że znaczenie i identyfikator nie są tożsame.

```mermaid
flowchart LR
 A["Źródło: S2 {b}"] -->|"źródło węższe"| B["Cel: T2 {b,c}"]
 C["Źródło: S3 {d,e}"] -->|"źródło szersze"| D["Cel: T3 {d}"]
 E["Źródło S1 {a}"] -->|"równoważne"| F["Cel T1 {a}"]
 B -. "powrót niejednoznaczny" .-> G["Zachowaj źródło + wersję"]
 F --> G
 D --> G
```

**Opis alternatywny:** S1 i T1 to ten sam jednoelementowy zbiór a. S2 to b i mieści się w T2, który zawiera b i c. S3 zawiera d oraz e, zatem jest szerszy niż T3, który zawiera tylko d. Po przejściu od S2 do T2 powrót nie jest jednoznaczny bez zachowania źródła i wersji. Rysunki są modelami zbiorów symbolicznych.

![Cztery rodzaje mapowania w papierowych słownikach oraz utrata szczegółu przy powrocie.](../../materialy/1_8_kierunki_mapowania.svg)

*Rycina autorska.* [H5P: cztery widoki mapowania pojęć](../../h5p/1_8_kierunki_mapowania.h5p) zawiera mapę czterech punktów odkrywania, cztery ręcznie przełączane plansze, autorską animację 4 × 1,8 sekundy bez pętli i trzy pytania ze sprzężeniem zwrotnym. Tekst i statyczna rycina są odpowiednikiem niezależnym od animacji; nie jest wymagane wdrożenie H5P ani żywy Moodle.

## 🧩 Stanowisko A. Dwa znaczenia, jeden napis (8 pkt)

Dostajesz słowniki dwóch fikcyjnych redakcji. Rozumienie pojęć zostało w zadaniu określone jako zbiory symboli p,q,r,s,t. Nie ma pojęć medycznych. Porównaj każdą wskazaną parę, stosując kierunek od słownika G v2 do słownika H v1. W każdej odpowiedzi zapisz źródło, cel, typ relacji i jedną przyczynę.

| G v2 | Etykieta G | Definicja | H v1 | Etykieta H | Definicja |
|---|---|---|---|---|---|
| G1 | Odebrano | {p} | H1 | Odebrano | {p,q} |
| G2 | Zweryfikowano | {r,s} | H2 | Odczytano i sprawdzono | {r,s} |
| G3 | Udostępniono | {q,r} | H3 | Udostępniono | {r} |
| G4 | Zredagowano | {s,t} | H4 | Uzupełniono | {q,s} |
| G5 | Oznaczono | {p} | H5 | Oznaczono | {t} |
| G6 | Zarchiwizowano | {t} | H6 | Brak definicji | nieznana |

A1. Określ relacje dla par G1–H1 i G2–H2. Wyjaśnij, dlaczego identyczna etykieta w pierwszej parze nie wystarcza do równoważności, a inna etykieta w drugiej nie wyklucza równoważności. A2. Porównaj G3 z H3 i G4 z H4; narysuj zawieranie lub częściowe pokrywanie. Nie pisz „węższe” bez podania którego słownika. A3. Odnieś G5 do H5 i G6 do H6. Czy brak ustalonej definicji można utożsamić z rozłącznością? A4. Dla par G1–H1 i G3–H3 napisz odwrotne relacje zakresu oraz ostrzeżenie, czy w zadaniu wolno przełożyć pojedynczą kartę automatycznie z szerszego znaczenia na węższe. Odwrócenie porównania zakresów i odtworzenie rekordu to odrębne działania.

## 🗂️ Stanowisko B. Kompresja informacji i niejednoznaczny powrót (6 pkt)

W katalogu P istnieją trzy typy papierowych kart: P1={a}, P2={b}, P3={c}. W katalogu Q typ Q1={a,b} i Q2={c}. Zgromadzono osiem kart P1, pięć P2 i trzy P3. Zgodnie z fikcyjną decyzją redakcyjną wszystkie karty P1 i P2 otrzymały wspólną etykietę Q1, a karty P3 etykietę Q2. Nie usunięto kart, lecz podczas publikacji pominięto ich pierwotne etykiety. Przy tej grze definicje kategorii są rozłączne wewnątrz słownika P.

B1. Zapisz mapowanie od P do Q wraz z kierunkiem zakresu; oblicz liczebność Q1 i Q2. Czy jest to mapowanie jeden do jednego? B2. Odbiorca otrzymuje 13 kart Q1. Czy z samej etykiety Q1 może ustalić, ile konkretnych kart należy do P1, a ile do P2? Wykaż co najmniej dwa możliwe podziały 13, zgodne z nową etykietą, lecz inne niż oryginalne osiem i pięć. Nie zmieniaj liczby kart Q2. B3. Zaproponuj kartę metadanych umożliwiającą zachowanie informacyjnego śladu: identyfikator źródłowy, oryginalna etykieta, wersja źródła, identyfikator docelowy, wersja celu, typ relacji, kontekst mapowania. Wyjaśnij, co można odtworzyć z zachowanego źródła, a czego nie można odtworzyć z samej liczby zbiorczej.

## 🕒 Stanowisko C. Wersja zmienia zakres, ale napis zostaje (6 pkt)

W redakcji U używano słownika v1 do końca T1. Od T2 obowiązywał U v2. Wcześniejszy plik P zachował oryginalne wersje, ale skrót publikacyjny zawiera tylko kod i etykietę. Niezależny słownik V v1 nie zmienił się.

| Pojęcie | Etykieta | Definicja |
|---|---|---|
| U7 v1 | Gotowe | {x} |
| U7 v2 | Gotowe | {x,y} |
| V3 v1 | Gotowe | {x} |
| V4 v1 | Gotowe rozszerzone | {x,y} |

W archiwum są cztery karty:

| Karta | Moment utworzenia | Kod i wersja źródła | Skrót |
|---|---|---|---|
| N1 | T1 | U7 v1 | Gotowe |
| N2 | T3 | U7 v2 | Gotowe |
| N3 | brak czasu | U7 v1 | Gotowe |
| N4 | T2 | U7, wersja nieznana | Gotowe |

C1. Dla obu jawnie zdefiniowanych wersji U7 określ relacje do V3 oraz do V4. C2. Które karty da się mapować na równoważną kategorię na podstawie zachowanej wersji, a której w aktualnym zapisie nie można ocenić bez dodatkowej informacji? Czy brak czasu N3 automatycznie oznacza brak wersji? Czy data N4 bez wersji i bez potwierdzenia reguły migracji wystarcza do bezpiecznego uznania v2, jeśli istnieją stare kopie? Rozróżnij rok/moment utworzenia, moment obowiązywania słownika i faktycznie przypisany identyfikator. C3. Opracuj jednolinijkową notę korekty do skrótu publikacyjnego. Zachowaj źródło i obie definicje; nie zmieniaj starą kopię po cichu.

## ✉️ Stanowisko D. Mini-protokół wspólnego słownika (4 pkt)

Fikcyjna redakcja K otrzymuje trzy notatki od zespołu L: „Sprawdzone”, „Sprawdzone i odebrane” oraz pustą komórkę. Redaktor K proponuje kod „Sprawdzone” dla wszystkich trzech. Nie otrzymano definicji słowników ani wersji. Przygotuj wiadomość do zespołu L bez faktycznego kontaktowania kogokolwiek: określ cel wspólnego słownika, poproś o definicje obu zakresów, wersję, kierunek mapowania i status pustej komórki. Następnie zaproponuj dwie odrębne rubryki raportu: wynik oceny relacji i stan jej potwierdzenia (projekt/zweryfikowane/nieocenione). Nie twierdź, że pusta komórka oznacza „nie”, „tak”, „powiązane” albo „niepowiązane”. Nie trzeba wypełniać wszystkich mapowań na siłę.

## ✅ Oddanie i ocena

Łącznie 24 pkt według osobnego klucza. Odpowiedź powinna podawać definicje, kierunek i utratę szczegółu; sama tabela bez uzasadnienia nie wystarczy do pełnego wyniku. Nie wolno przypisywać tych kodów prawdziwym osobom ani wdrażać fikcyjnego słownika do dokumentacji. Współpraca oznacza uzgadnianie znaczenia, a nie administracyjne wymuszanie jednej etykiety.

## 🌍 Źródła i publiczne multimedia

1. HL7, [FHIR R5 ConceptMap](https://hl7.org/fhir/R5/conceptmap.html), wersja 5.0.0. Opis mapowania powiązanego z kontekstem i kierunkiem.
2. HL7, [ConceptMap relationship code system](https://www.hl7.org/fhir/R5/codesystem-concept-map-relationship.html), wersja 5.0.0. Oficjalne relacje; przytoczone nazwy nie stanowią instrukcji mapowania kodów klinicznych.
3. W3C Recommendation, [SKOS Simple Knowledge Organization System Reference](https://www.w3.org/TR/skos-reference/#mapping), 18.08.2009. Hierarchiczne, asocjacyjne i dokładne mapowania słowników.

| Publiczny materiał | Autor, data, język/region | Cel i zastrzeżenia |
|---|---|---|
| [FHIR Terminology Services: a common approach for implementing SNOMED in FHIR and openEHR](https://www.youtube.com/watch?v=FcAOk2kZclU) | SNOMED International, Kate Ebrill (CSIRO) i Peter G. Williams (prowadzący), 03.11.2025, EN/międzynarodowy i Australia | Kontekst interoperacyjności; tylko link, licencja niepotwierdzona. Bez samodzielnych wdrożeń. |
| [SKOS (Simple Knowledge Organization System)](https://www.youtube.com/watch?v=8B4PlPp5UXI) | 디지털인문학 in Korea, wykład 전가람, 한국학중앙연구원, 07.04.2024, KO/Korea Południowa | Materiał o pojęciach w modelach archiwów; tylko link, licencja niepotwierdzona. |
| [Publishing SKOS Concept Schemes with SKOSMOS](https://www.youtube.com/watch?v=m8BCN7GnPm0) | AIMS CIARD, 07.04.2016, EN/międzynarodowy, przykład National Library of Finland | Kontekst precyzyjnego publikowania wielojęzycznych słowników; tylko link, nie uruchamiamy aplikacji ani API. Licencja nagrania niepotwierdzona. |

Zweryfikowano metadane 26.12.2026, nagrań nie odtwarzano. Publiczny link nie jest otwartą licencją na nagranie. Grafy, karty i pytania są autorskie, nie kopiują istniejących materiałów. Materiał do niezależnej recenzji dydaktycznej; brak importu Moodle.
