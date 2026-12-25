# 6.8. Zadanie oceniane: punkt końcowy złożony, wspólne zdarzenia i niepełna obserwacja IPF

> Materiał dydaktyczny do niezależnej recenzji. Dane są całkowicie fikcyjne. Nie stosować do oceny rzeczywistych pacjentów, kwalifikowania do terapii ani samodzielnych badań czynnościowych. Zadanie dotyczy czytania wyników badań naukowych.

## 🎯 Cele i organizacja

Po zakończeniu zadania uczestnik rozróżni zmianę pomiaru czynności płuc od zdarzenia definiowanego przez protokół badania, punkt końcowy pojedynczy od złożonego, a liczbę osób od liczby wystąpień zdarzeń. Obliczy zakres możliwej częstości zdarzeń przy brakujących danych oraz wyjaśni, dlaczego analiza wyłącznie osób z końcowym pomiarem może nie odpowiadać pytaniu badania. Sporządzi krótką notatkę zawierającą mianowniki, definicję okna obserwacji i ograniczenia.

Czas pracy: 50–70 minut i osobny quiz z 12 pytaniami. Można odpowiadać ustnie, w tekście lub na papierze. Nie trzeba oglądać grafik ani używać kolorów. Nie prosimy o wykonanie spirometrii, narażanie na jakikolwiek bodziec, uzupełnianie dokumentacji klinicznej, ujawnianie danych osobistych czy modyfikację leczenia. Analizujemy jedynie karty badania szkoleniowego z umownymi jednostkami i zdarzeniami.

## 📚 Wprowadzenie teoretyczne

Idiopatyczne włóknienie płuc (IPF) jest chorobą, w której badania naukowe opisują między innymi zmiany czynności płuc, działania niepożądane, funkcjonowanie, hospitalizacje i przeżycie. Każdy punkt końcowy badania odpowiada określonemu pytaniu, a badania nie muszą korzystać z tych samych definicji ani metod analizy. Przykładowo w projektach INPULSIS oceniano tempo zmian FVC, zaś w ASCEND analizowano zmianę FVC w odniesieniu do wartości należnej w zdefiniowanym czasie; raportowano również wyniki dotyczące progresji i przeżycia. Sama zmiana wielkości FVC i przeżycie nie są tożsamymi wielkościami. Nie odtwarzamy kryteriów kwalifikacyjnych, schematów leczenia ani protokołów tych badań, lecz przyjmujemy je jako kontekst metodologiczny.

Punkt złożony obejmuje więcej niż jeden z góry zdefiniowany składnik, przykładowo określone zdarzenie czynnościowe lub odrębne zdarzenie kliniczne. Jeśli pytamy o odsetek uczestników z co najmniej jednym składnikiem, jedna osoba powinna znaleźć się w tym liczniku najwyżej jeden raz. Jeżeli wystąpią oba zdarzenia, jest nadal jedną osobą w liczniku złożonym, chociaż w zestawieniu składników wystąpi dwukrotnie. Takie podejście jest inne niż analiza liczby wszystkich wystąpień zdarzeń, inna także jest analiza czasu do pierwszego zdarzenia. W tej ostatniej ważny jest nie tylko fakt zdarzenia, ale także czas obserwacji i sposób postępowania z osobami bez zaobserwowanego zdarzenia przed zakończeniem obserwacji.

Brak końcowego pomiaru nie jest wynikiem równym zero. W badaniach nad IPF brak może współwystępować z ważnym zdarzeniem końcowym, np. zgonem, albo wynikać z różnych innych powodów. Nie wolno samodzielnie przypisać brakującej wartości liczbowej. Badacze mogą przewidzieć w planie analizy jawne sposoby uwzględnienia brakujących danych, lecz dla uczestnika kursu najważniejsze jest poprawne nazwanie statusu oraz nieprzypisywanie nieobserwowanego wyniku.

Oficjalne wytyczne ATS/ERS/JRS/ALAT z 2022 r. dotyczące IPF i postępującego włóknienia płuc (PPF) pomagają rozpoznać, że definicje stosowane w badaniach i w różnych kontekstach klinicznych wymagają rozróżnienia. W tym zadaniu nie stosujemy kryteriów PPF do IPF ani nie rozstrzygamy żadnej klasyfikacji klinicznej. Litery A i B oznaczają wyłącznie umowne składniki fikcyjnego punktu końcowego.

## 🧮 Przykład rozwiązany (odrębny od zadania)

Papierowa kohorta liczy 8 kart. Zdarzenie A (umowny wskaźnik czynnościowy) wystąpiło u 3 osób, B (umowny ważny wynik kliniczny) u 2 osób. U jednej osoby wystąpiły oba zdarzenia. Dwie kolejne karty mają nieustalony status do końca okna, nie są w żadnym z wymienionych zbiorów.

Liczba osób z potwierdzonym A lub B wynosi 3 + 2 − 1 = 4. W całej kohorcie jest to 4/8 = 50%. Liczba kart z potwierdzonym brakiem zdarzenia wynosi 8 − 4 − 2 = 2. Status jest rozstrzygnięty w 6 kartach, więc odsetek wśród kart o rozstrzygniętym statusie wynosi 4/6, czyli około 66,7%. To inny mianownik niż cała kohorta. Bez dodatkowych założeń opisowy zakres odsetka zdarzeń w pełnej kohorcie wynosi od 4/8 do (4+2)/8, czyli 50–75%. Zakres nie jest przedziałem ufności i nie oszacowano ryzyka przy nierównych okresach obserwacji. Nie ustaliliśmy, czy którakolwiek niepełna karta zawiera zdarzenie. Granice pokazują tylko skrajne logiczne możliwości na podstawie tych kart.

```mermaid
flowchart TD
 A["Fikcyjna kohorta pod obserwacją"] --> B["Zdarzenie A lub B do końca okna?"]
 B -->|Tak| C["Jedna osoba w liczniku złożonym"]
 B -->|Nie| D{"Status do końca okna potwierdzony?"}
 D -->|Tak| E["Potwierdzony brak zdarzenia"]
 D -->|Nie| F["Status nieustalony; nie wpisuj zera"]
 C --> G["Raportuj osobno składniki i pokrycie"]
 E --> G
 F --> G
```

Alternatywa tekstowa: najpierw sprawdzamy zdarzenia A i B. Potwierdzenie przynajmniej jednego zalicza jedną osobę do licznika. Jeżeli nie odnotowano żadnego, sprawdzamy kompletność statusu do końca okna: potwierdzony brak zapisujemy osobno, a status nieustalony pozostaje brakiem. Następnie raportujemy składniki, liczebność kohorty i zakres dostępności danych.

## 📝 Zadanie do oddania

W nowej kohorcie 12 kart obserwację planowano do umownego dnia 12. Kolumna A oznacza zdarzenie czynnościowe zdefiniowane wyłącznie przez fikcyjny protokół. Kolumna B oznacza osobne zdarzenie kliniczne. W modelu zdarzenie B może nastąpić przed planowanym pomiarem czynnościowym i uniemożliwić uzyskanie wyniku. Nie podajemy klinicznych definicji ani progów. Dzień pierwszego zdarzenia liczy się od początku obserwacji. „Nie” oznacza potwierdzony brak danego składnika do końca okna lub w dostępnej części obserwacji; rozstrzygnięcie pełnego statusu podano w ostatniej kolumnie.

| Karta | A, dzień lub brak | B, dzień lub brak | Status złożony do dnia 12 |
|---|---|---|---|
| P01 | 4 | nie | znany |
| P02 | 6 | 9 | znany |
| P03 | nie | 5 | znany |
| P04 | nie | nie | znany |
| P05 | 8 | nie | znany |
| P06 | brak danych | nie | nieustalony, koniec kontaktu dzień 7 |
| P07 | nie | nie | znany |
| P08 | brak pomiaru | 3 | znany |
| P09 | nie | nie | znany |
| P10 | brak danych | brak danych | nieustalony, koniec kontaktu dzień 6 |
| P11 | 10 | 11 | znany |
| P12 | nie | nie | znany |

1. Podaj identyfikatory kart z A, z B, z obydwoma oraz z co najmniej jednym składnikiem. Podaj liczby osób i liczbę odnotowanych składników. Wyjaśnij różnicę.
2. Oblicz liczbę osób z potwierdzonym zdarzeniem, potwierdzonym brakiem i nieustalonym statusem. Oblicz odsetek wśród wszystkich 12 kart, wśród kart rozstrzygniętych i logiczne granice zakresu przy brakujących danych.
3. Ułóż chronologicznie pierwsze zdarzenia punktu złożonego, zachowując po jednym dniu na kartę. Wskaż, dlaczego P06 i P10 nie powinny zostać uznane za karty z pełnym brakiem zdarzenia do dnia 12. Nie obliczaj krzywej przeżycia.
4. Odnieś się do następującego komunikatu: „P08 nie ma pomiaru końcowego, a więc nie miała zdarzenia i można usunąć kartę z analizy”. Napisz trzyzdaniową poprawkę. Następnie przedstaw porównanie dwóch wymyślonych raportów: R1 analizuje tylko wynik pomiaru czynnościowego, R2 analizuje A lub B. Czy można traktować ich odsetki jako zamienne? Wyjaśnij.
5. Przygotuj krótkie podsumowanie (80–150 słów), dostępne jako czysty tekst. Musi uwzględnić zakres obserwacji, wszystkie trzy kategorie statusu, licznik składników i licznik osób, oba mianowniki oraz granice wniosku. Nie używaj sformułowań o skuteczności konkretnej terapii i nie rozpoznawaj choroby.

## 🌍 Materiały źródłowe dla kursanta

- [Oficjalne wytyczne ATS/ERS/JRS/ALAT, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9851481/), język angielski: porównywanie kontekstów klinicznych IPF i PPF, bez przenoszenia definicji.
- [Projekt badań INPULSIS, 2014](https://www.resmedjournal.com/article/S0954-6111%2814%2900156-5/fulltext), język angielski: rozróżnienie punktów końcowych pojedynczych i złożonych.
- [ASCEND, 2014](https://www.nejm.org/doi/full/10.1056/NEJMoa1402582) oraz [analiza wrażliwości FVC i braków, 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4493875/), język angielski: przykłady niezależnych pytań analitycznych i znaczenia sposobu uwzględnienia braków. Nie kopiujemy dawek ani zaleceń.
- [Lung Foundation Australia, 08.06.2021, Understanding Pulmonary Fibrosis Clinical Trials](https://www.youtube.com/watch?v=g6SH09gsSjY), angielski; Dan Chambers i Kevin Harrison, webinar o perspektywie klinicznej i uczestnika badania.
- [Pulmonary Fibrosis Foundation, 21.05.2024, Pulmonary fibrosis clinical trials](https://www.youtube.com/watch?v=0hnL3u2XHnU), angielski, materiał społecznościowy z USA o badaniach. Opisy i adresy zweryfikowano 25.12.2026, filmów nie odtworzono w całości. Nie są źródłem protokołu, a ich historyczne informacje nie stanowią aktualnej listy badań. Nie znaleziono odpowiednio zweryfikowanych filmów polsko-, czesko-, słowacko-, rosyjsko- ani chińskojęzycznych o tym wąskim zagadnieniu; pominięto je zamiast wpisywać niepewne linki.

Zadanie oceniane jest za zrozumienie definicji, rachunek i ograniczenia. Quiz jest odrębnym materiałem samosprawdzającym; robotniczy plik GIFT nie oznacza, że pytania zaimportowano do Moodle.
