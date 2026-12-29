# 4.4. Biodro — kiedy zrezygnować z próby chodu?

[Spis](../../course.md) · [REMS](../../3_5_rems.md) · [Dokumentacja](../../3_6_dokumentacja.md) · [H5P](biodro.h5p) · [Plansza draw.io](badanie.drawio.xml) · [Źródło Mermaid](decyzja.mmd)

![Cztery kroki oceny bólu biodra u dorosłego](badanie.svg)

## Symulacja w parach • 10 minut

Jedna osoba czyta fikcyjną kartę, druga prowadzi rozmowę. Wyniki ruchu odczytajcie z karty. Nie odtwarzajcie upadku ani bolesnych manewrów. Po pięciu minutach zamieńcie role.

**Karta A.** Osoba w wieku 74 lat po upadku na bok zgłasza silny ból pachwiny. Na pytanie o możliwość obciążenia odpowiada „Próbowałem wstać, ale noga mnie nie utrzymała”. Nie widać deformacji.

1. Zapytaj o mechanizm, czas, uderzenie głową i objawy bezpośrednio po zdarzeniu. Oceń przytomność i oddech. Nie opóźniaj wezwania pomocy dla pełnego wywiadu.
2. Przerwij badanie ruchowe. Wezwij 112 lub 999, pozostań przy osobie, kontroluj stan i wykonuj polecenia dyspozytora. Nie prostuj kończyny i nie każ wstawać. Sam wygląd kończyny nie wyklucza złamania.
3. Przekaż mechanizm, stronę po jej ustaleniu, nasilenie bólu i zgłoszoną utratę funkcji. Odróżnij relację od własnej obserwacji. Rozwiąż pytanie H5P i wyjaśnij, dlaczego asekuracja nie usuwa ryzyka.

**Karta B.** Osoba w wieku 56 lat od trzech miesięcy odczuwa ból po bocznej stronie prawego biodra podczas leżenia na tym boku i wchodzenia po schodach. Bez urazu, gorączki ani nagłej utraty funkcji. Chodzi samodzielnie. Przy czynnym odwodzeniu pochyla tułów w lewo.

1. Poproś o wskazanie miejsca jednym palcem. Zapytaj o ból pachwiny, pleców, promieniowanie, zaburzenia czucia i zmianę sprawności. Ustal, czy stan pozwala na bezpieczne badanie. Uzyskaj zgodę.
2. W symulacji opisz obserwację chodu po płaskim podłożu i porównanie stron przy stabilnym podparciu. Przy odwodzeniu obserwuj tułów i miednicę. Zakończ próbę przy bólu lub utracie równowagi. Pochylenie tułowia zmienia ocenę zakresu, więc nie przypisuj całego przemieszczenia ruchowi w stawie.
3. Zapisz przykład „Ból boczny po prawej przy schodach. Odwodzenie czynne z pochyleniem tułowia. Zakresu izolowanego nie zmierzono. Do oceny okolica krętarza i możliwe źródło lędźwiowe”. Samo pochylenie nie potwierdza uszkodzenia ścięgna.

| Wskazówka | Hipoteza do sprawdzenia | Pytanie uzupełniające |
|---|---|---|
| Pachwina, trudność z zakładaniem skarpety | Źródło wewnątrzstawowe, w tym zmiany zwyrodnieniowe | Czy obrót uda nasila objaw? |
| Ból boczny przy ucisku | Zespół bólowy krętarza większego | Czy leżenie na tej stronie wybudza ze snu? |
| Pośladek i parestezje | Możliwy ból rzutowany lub korzeniowy | Czy objaw zależy od pozycji kręgosłupa? |

**Ocena koleżeńska.** Przyznaj po jednym punkcie za ustalenie początku, ocenę bezpieczeństwa, właściwą decyzję o obciążaniu, rozróżnienie obserwacji i hipotezy oraz jasny plan. Próba pionizacji w karcie A wymaga powtórzenia stacji niezależnie od sumy. W omówieniu zmień kartę B, dodając nagłą gorączkę i gwałtowne nasilenie bólu. Odrocz testy i zapewnij pilną ocenę z uwagi na możliwe zakażenie stawu.

```mermaid
flowchart TD
 A["Ból biodra u dorosłego"] --> B{"Ciężki stan lub silny ból po urazie lub niemożność obciążenia?"}
 B -->|Tak| C["Wezwij pomoc bez próby chodu"]
 B -->|Nie| D{"Nagły silny ból, gorączka lub gorący obrzęk?"}
 D -->|Tak| E["Pilna ocena lekarska"]
 D -->|Nie| F{"Inne obawy o bezpieczeństwo?"}
 F -->|Tak| G["Odrocz próby i skonsultuj"]
 F -->|Nie| H["Oceń funkcję i ruch w granicach komfortu"]
 H --> I["Udokumentuj objawy i plan"]
```

## Materiały do pracy i prawa do wykorzystania

- [Pacjent.gov.pl — endoprotezoplastyka biodra, PDF, PL](https://pacjent.gov.pl/print/pdf/node/5481). Wskaż, kto wspólnie decyduje o operacji i dlaczego sama lokalizacja bólu nie rozstrzyga o kwalifikacji.
- [Stanford Medicine 25 — biodro i odcinek lędźwiowy, EN](https://stanfordmedicine25.stanford.edu/blog/archive/2014/Dr-Singh-Teaches-the-Exam-of-Low-Back-Pain-and-Hip-Pain.html). Porównaj obie okolice w badaniu bólu pośladka.
- [American Academy of Family Physicians — różnicowanie, EN](https://www.aafp.org/afp/2021/0115/p81). Dopasuj po jednej alternatywnej przyczynie do każdego wiersza tabeli.
- [NHS — ból biodra dorosłych, EN](https://www.nhs.uk/symptoms/hip-pain/). Porównaj wskazania do pilnej konsultacji i natychmiastowej pomocy w obu kartach.

Materiały zewnętrzne udostępniono wyłącznie przez odsyłacze do wydawców. Nie potwierdzono otwartej licencji na reprodukcję tych stron lub ich ilustracji. Plansza, schemat i zadanie są autorskie. Pakiet zawiera treść bez bibliotek i wymaga zainstalowanego H5P.TrueFalse 1.8 z zależnościami. Po imporcie sprawdź obie odpowiedzi, komunikaty i ponowienie próby.
