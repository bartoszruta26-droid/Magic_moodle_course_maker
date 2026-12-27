# 1.4. Patofizjologia zapalenia — gorący staw bez gorączki

[Spis kursu](../../course.md) · [Badanie stawu](../../1_2_anatomia_i_fizjologia_narzadu_ruchu.md) · [Immunologia kliniczna](../../1_3_immunologia_kliniczna_i_autoimmunizacja.md)

**Cel na 15 minut.** Uczestnik wyjaśnia trzy mechanizmy miejscowej reakcji zapalnej, odróżnia ocieplenie stawu od gorączki i wskazuje, dlaczego kryształy w płynie stawowym nie zamykają diagnostyki zakażenia.

## 1. Przeczytaj ilustrację od prawej do lewej

![Trzy drogi prowadzące do ocieplenia, obrzęku i bólu](zapalenie.svg)

Zasłoń dwie lewe kolumny. Do każdego objawu dopasuj zmianę w tkankach. Odsłoń schemat i porównaj odpowiedzi. [Schemat do edycji w draw.io](zapalenie.drawio.xml) pozwala usunąć podpisy przed zajęciami.

- **Ciepło i rumień.** Rozszerzenie tętniczek zwiększa miejscowy przepływ krwi. Skóra nad kolanem może być cieplejsza przy prawidłowej temperaturze ciała.
- **Obrzęk.** W ostrym zapaleniu zwiększona przepuszczalność drobnych naczyń ułatwia przechodzenie płynu i białek do tkanek. Rozróżnij obrzęk tkanek wokół stawu i wysięk w jego jamie. Sam pomiar obwodu kolana nie lokalizuje płynu.
- **Ból i ograniczenie ruchu.** Mediatory zapalenia mogą obniżać próg pobudzenia zakończeń bólowych. Do bólu może dokładać się rozciąganie torebki przez wysięk. Pacjent ogranicza ruch, choć sam ten fakt nie wskazuje na uszkodzenie ścięgna.

## 2. Symulacja w parach

**Karta A.** Pan Marek, 58 lat, od kilku godzin ma silny ból i obrzęk prawego kolana. Kolano jest gorące, pacjent ma 36,8°C. W przeszłości rozpoznano dnę. Nie ma endoprotezy. Dane fikcyjne. Jedna osoba przekazuje przypadek lekarzowi, druga zaznacza, czy usłyszała czas początku, lokalizację, stan ogólny i powód pilności. Nie wykonuj prób ruchowych ani punkcji podczas ćwiczenia.

**Karta B, dopiero po pierwszej decyzji.** W szpitalu zespół pobrał płyn stawowy. Wykryto kryształy moczanu sodu. Trwa badanie mikrobiologiczne. Czy zmienia to potrzebę dalszej oceny?

**Omówienie.** Kryształy przemawiają za dną. Równoczesne zakażenie jest możliwe. Wytyczne SANJO wskazują, że brak gorączki, prawidłowe CRP ani obecność kryształów nie pozwalają wykluczyć zakażenia stawu. Przy podejrzeniu potrzebna jest pilna ocena i możliwie szybkie pobranie płynu przez uprawniony zespół. W razie podejrzenia sepsy nie wolno opóźniać leczenia w oczekiwaniu na wyniki. Ocena zagrożenia życia obowiązuje od pierwszego kontaktu.

[Źródło Mermaid](zapalenie.mmd)

```mermaid
flowchart TD
 A["Nagły ból, obrzęk i ocieplenie stawu naturalnego"] --> B["Przerwij ćwiczenia i natychmiast oceń stan ogólny"]
 B --> C{"Czy występują objawy zagrożenia życia?"}
 C -->|Tak| D["Wezwij pomoc ratunkową 112 lub 999"]
 C -->|Nie| E["Natychmiastowa ocena lekarska w kierunku zakażenia stawu"]
 E --> F["Przy podejrzeniu zakażenia szybkie pobranie płynu przez uprawniony zespół"]
 F --> G["Ocena mikrobiologiczna i badanie kryształów"]
 G --> H["Kryształy nie wykluczają współistnienia zakażenia"]
```

**Przykład przekazania.** „Od kilku godzin pacjent ma silny ból, obrzęk i ocieplenie prawego kolana. Temperatura 36,8°C. W wywiadzie dna. Proszę o natychmiastową ocenę w kierunku zakażenia stawu”. Nie dopowiadaj brakujących parametrów. Wskaż, co trzeba jeszcze sprawdzić.

## 3. Samokontrola

[Ćwiczenie H5P](zapalenie.h5p) zawiera jedno pytanie z czterema wariantami i osobnymi komentarzami. Po odpowiedzi uczestnik wyjaśnia własnymi słowami różnicę między dowodem obecności kryształów a dowodem braku bakterii. Za zaliczenie ustne przyjmij wskazanie dwóch mechanizmów objawów i właściwej pilności bez wykluczenia zakażenia.

**Status techniczny.** Wymagana biblioteka H5P.MultiChoice 1.16 z zależnościami na serwerze. Sprawdzono ZIP, oba JSON-y, nazwę biblioteki, jeden klucz i cztery komentarze. Grafika jest odrębnym materiałem. Nie sprawdzono importu ani działania w odtwarzaczu. Przed ocenianiem zweryfikuj komentarz po błędzie, wynik 0/1, ponowienie i 1/1 po poprawnej odpowiedzi. Pole licencji H5P pozostaje nieokreślone (U).

## Źródła i prawa do materiałów

| Materiał | Pochodzenie, język i zadanie | Prawa |
|---|---|---|
| [Dna moczanowa — jak o siebie dbać](https://pacjent.gov.pl/dna-moczanowa-jak-o-siebie-dbac) | Pacjent.gov.pl, PL. Wskaż objawy wspólne dla dny i zakażenia. | Odnośnik do wydawcy. |
| [Gout](https://rheumatology.org/patients/gout) | American College of Rheumatology, USA, EN. Wyjaśnij rolę kryształów. | Odnośnik do towarzystwa. |
| [Inflammation and Fever](https://openstax.org/books/microbiology/pages/17-5-inflammation-and-fever) | OpenStax, Rice University, EN. Porównaj mechanizm obrzęku i gorączki. | Wydawca wskazuje CC BY-NC-SA dla tekstu. Przed użyciem ilustracji sprawdź jej osobną atrybucję. |
| [Inflammatory response.png](https://commons.wikimedia.org/wiki/File:Inflammatory_response.png) | Alan Sved, EN. Odszukaj przejście komórek przez ścianę naczynia. | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Podaj autora, źródło, licencję i zmiany. Adaptacje na zgodnych warunkach. |
| [SANJO, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9901514/) | Europejskie wytyczne dotyczące zakażenia stawu naturalnego, EN. Przeczytaj odpowiedzi na pytania 1–5. | Odnośnik do artykułu. |
| [Kiedy wezwać karetkę, PDF](https://pacjent.gov.pl/print/pdf/node/2575) | Pacjent.gov.pl, PL. Przećwicz zgłoszenie bez wykonywania połączenia. | Odnośnik do wydawcy. |

Materiały zewnętrzne pozostają u wydawców. Dla pozycji opisanych jako odnośniki nie przyjęto prawa do przedruku. Schematy i przypadek opracowano na potrzeby kursu.
