# 3.6. Dokumentacja – co naprawdę zbadano?

[Spis kursu](../../course.md) · [GALS](../../3_4_gals.md) · [REMS](../../3_5_rems.md) · [Pytanie H5P](dokumentacja.h5p) · [Plansza draw.io](soap.drawio.xml) · [Schemat Mermaid](wpis.mmd)

![SOAP – relacja, obserwacja, ocena i plan na przykładzie badania dłoni](soap.svg)

## Warsztat w parach • 15 minut

Po ćwiczeniu druga osoba powinna móc odtworzyć z wpisu, co zauważył badany, co sprawdzono podczas wizyty i co wymaga dalszego działania. SOAP służy tu jako układ dydaktyczny. W praktyce uwzględnij wymagania właściwe dla swojej roli i dokumentacji placówki. Pracuj wyłącznie na poniższych fikcyjnych danych.

**Karta źródłowa.** 8 maja, godz. 10.00. Osoba dorosła od trzech tygodni rano z trudem zapina guziki. Zgłasza ból obu dłoni. W notatce z 2 maja opisano brak obrzęku obu stawów śródręczno-paliczkowych wskazicieli (MCP II). Dziś po prawej wyczuwalne miękkie wypełnienie MCP II, bolesne przy palpacji. Badany poprosił o zakończenie badania przed oceną lewej ręki. Nie podano przyczyny. W scenariuszu nie ma danych o badaniu innych stawów ani o pomiarze temperatury.

1. **3 minuty.** Zaznacz różnymi kolorami relację, poprzedni wynik i dzisiejszą obserwację. Podkreśl fragmenty, w których nie wolno dopowiedzieć wyniku ujemnego.
2. **4 minuty.** Sporządź wpis SOAP. Wyjaśnij skrót anatomiczny. Zapisz osobno tkliwość i obrzęk. Zaproponuj dalszy krok w granicach roli studenta pod nadzorem.
3. **4 minuty.** Zamieńcie się wpisami bez pokazywania kart. Odbiorca wskazuje, po której stronie potwierdzono obrzęk, kiedy zbadano drugą stronę i czy zaplanowana konsultacja już się odbyła.
4. **4 minuty.** Porównajcie odpowiedzi z kluczem. Wykonajcie [zadanie H5P](dokumentacja.h5p) i poprawcie jedno niejednoznaczne zdanie.

## Klucz dla prowadzącego

| Część | Przykład wpisu z 8 maja, godz. 10.00 | Dlaczego tak |
|---|---|---|
| S – relacja | Ból obu dłoni według badanego. Od trzech tygodni poranna trudność przy zapinaniu guzików. | Obustronny ból nie określa rozkładu obrzęku. |
| O – obserwacja | Prawy staw śródręczno-paliczkowy II z miękkim obrzękiem i tkliwością palpacyjną. Lewa ręka dziś nieoceniona, przerwano na prośbę badanego. Według wpisu z 2 maja oba MCP II bez obrzęku. | Zachowano stronę, datę, źródło i powód niepełnego badania. |
| A – interpretacja | Podejrzenie zapalenia prawego MCP II. Etiologia i symetria zmian nieustalone. Brak danych do pełnej oceny pilności. | Zapis nie przesądza o RZS. Nie znamy daty pojawienia się obrzęku. |
| P – plan | Teraz zgłosić wynik lekarzowi nadzorującemu. Uzupełnić ocenę zagrożeń i ustalić tryb konsultacji. Pozostałe stawy ocenić po uzyskaniu zgody. | Nazwano czynność i odbiorcę. Po wykonaniu trzeba dopisać czas, decyzję i dalsze ustalenia. |

**Wariant alarmowy.** Po zakończeniu badania osoba zgłasza dreszcze i szybko narastający silny ból gorącego stawu. Przerwij ćwiczenie. Zapewnij pilną ocenę szpitalną z powodu możliwego zakażenia. Nie czekaj na uzupełnienie formularza. Zapisz nowe dane, czas zgłoszenia i faktyczne przekazanie sprawy. Brak pomiaru temperatury nie oznacza braku gorączki, a brak gorączki nie wyklucza zakażenia.

**Korekta błędnego wpisu.** „Obustronne zapalenie od trzech tygodni, bez gorączki, skierowano” łączy cztery niepotwierdzone wnioski. Wskaż je partnerowi. Rozkład obrzęku pozostaje nieznany, trzy tygodnie dotyczą funkcji, temperatury nie podano, a skierowanie nie zostało potwierdzone. Nie wpisuj nieznanego wyniku jako zera do sumy stawów obrzękniętych.

**Ocena.** Przyznaj po jednym punkcie za rozdzielenie źródeł, datę, stronę i staw, rozróżnienie bólu i obrzęku, jawny brak oceny, ostrożną interpretację, wykonalny plan i prawidłową reakcję alarmową. Cel to 7/8. Zmyślony wynik lub zignorowanie podejrzenia zakażenia wymaga poprawy niezależnie od sumy.

```mermaid
flowchart TD
 A["Informacja do wpisu"] --> B{"Źródło?"}
 B -->|Wywiad| C["S – kto zgłasza i od kiedy"]
 B -->|Badanie| D{"Czy wykonano próbę?"}
 D -->|Tak| E["O – strona, metoda i wynik"]
 D -->|Nie| F["O – brak oceny i powód"]
 C --> G["A – zestaw dane i wskaż niepewność"]
 E --> G
 F --> G
 G --> H{"Podejrzenie stanu nagłego?"}
 H -->|Tak| I["Pilna pomoc i zapis przekazania"]
 H -->|Nie| J["P – zadanie, osoba i termin"]
```

## Źródła i zadania do lektury

| Wydawca | Zastosowanie |
|---|---|
| [Rzecznik Praw Pacjenta, PL – prawo do dokumentacji](https://www.gov.pl/web/rpp/prawo-do-dokumentacji-medycznej) | Przeczytaj wpis z perspektywy osoby uzyskującej dostęp do swojej dokumentacji. Rozwiń niezrozumiałe skróty. |
| [Austin Peay State University, EN – SOAP Note-Taking Method](https://www.apsu.edu/writingcenter/writing-resources/SOAP-Note-Taking-Method-2024.pdf#page=1) | Sprawdź, do której części należy interpretacja wyniku. |
| [Arthritis UK, EN – badanie narządu ruchu](https://www.arthritis-uk.org/media/155hxrff/guide-to-clinical-assessment-of-patients-with-musculoskeletal-conditions.pdf#page=33) | Porównaj zakres badania regionalnego z zakresem udokumentowanym w karcie. |
| [EULAR, EN – wczesne zapalenie stawów](https://ard.bmj.com/content/early/2016/12/15/annrheumdis-2016-210602.full.pdf#page=3) | Uzasadnij wczesną ocenę reumatologiczną przy podejrzeniu zapalenia. |
| [American College of Rheumatology, EN – RZS](https://rheumatology.org/patients/rheumatoid-arthritis) | Wyjaśnij prostym językiem różnicę między zgłaszanym objawem a rozpoznaniem. |
| [EBJIS, EN – SANJO](https://jbji.copernicus.org/articles/8/29/2023/index.html) | Sprawdź znaczenie gorączki w podejrzeniu zakażenia stawu naturalnego. |

Odsyłacze do wydawców, bez kopiowania ich ilustracji i formularzy. Artykuł SANJO ma licencję [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Dla pozostałych materiałów nie potwierdzono otwartej licencji na redystrybucję.

## Test odbiorczy H5P

Pakiet treści wymaga zainstalowanej biblioteki H5P.TrueFalse 1.8. Sprawdzono ZIP, CRC, manifest i JSON pytania. Nie wykonano importu w LMS. Po imporcie wybierz Prawda (0/1), ponów i wybierz Fałsz (1/1). Sprawdź oba komunikaty zwrotne.
