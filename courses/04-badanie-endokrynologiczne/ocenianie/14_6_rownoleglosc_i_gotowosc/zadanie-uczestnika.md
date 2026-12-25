# 14.6 — zadanie oceniane: równoległe czynności i wspólna gotowość dokumentacji

🎯 **Cel:** uczestnik potrafi rozłożyć fikcyjny proces administracyjny na odcinki czasu, rozróżnić czas całkowity od sumy czasów pracy oraz odróżnić sporządzenie dokumentu, potwierdzenie odbioru i rzeczywistą gotowość pakietu. Czas przewidywany: 60–80 min. Ćwiczenie odbywa się na papierowych kopertach z archiwum szkolnego. Wszystkie dane, zadania, role i godziny są fikcyjne. Nie są to dane medyczne, czasy oczekiwania na pomoc, standardy leczenia, instrukcja postępowania w rzeczywistym stanie nagłym ani harmonogram pracy klinicysty. Nie wykonujemy badań lub innych procedur na człowieku.

## 1. Przygotowanie: równoległość i kolejność to różne relacje

W praktycznych scenariuszach endokrynologicznych z rozdziału 14.6 część informacji może być dostępna od razu, część wymaga wyjaśnienia, a inne informacje są nieistotne dla pilnej reakcji. Umiejętność uporządkowania dokumentacji nie jest prawem do podejmowania decyzji medycznej. W sytuacji nagłego zagrożenia życia lub zdrowia nie czeka się na zamknięcie dokumentacji, zebranie wszystkich wyników czy zakończenie ćwiczenia. W Polsce należy uzyskać natychmiastową pomoc przez odpowiedni numer alarmowy 112 lub 999 i postępować zgodnie ze wskazaniami dyspozytora. Wszystkie obliczenia poniżej dotyczą wyłącznie archiwum.

Równoległe czynności mogą rozpoczynać się o tej samej godzinie i kończyć odrębnie. Sumowanie ich czasów odpowiada na pytanie o łączny nakład pracy, a nie o czas, który upłynął na zegarze. Natomiast gdy następna czynność wymaga ukończenia obu wcześniejszych, jej gotowość nie zależy od najwcześniejszego końca, lecz od tego, kiedy zostały spełnione wszystkie warunki.

Komunikat „wysłano dokument” nie musi oznaczać „odbiorca potwierdził przyjęcie”. AHRQ w ramach TeamSTEPPS opisuje komunikację z zamkniętą pętlą, w której informacja jest przekazywana, odbiorca ją potwierdza, a nadawca weryfikuje zrozumienie. WHO podkreśla potrzebę uporządkowanego przekazywania informacji z możliwością wyjaśnienia. W tym warsztacie wykorzystujemy tylko zasadę dokumentowania odrębnych etapów. Potwierdzenie treści i rzeczywiste wykonanie odrębnego zadania to również dwa różne fakty. Nie zakłada się zakończenia czynności na podstawie samego upływu czasu.

## 2. Przykład rozwiązany 🗂️

Fikcyjna biblioteka szkolna przygotowuje zestaw dokumentów do archiwizacji. Osoba X sporządza spis stron A, osoba Y sprawdza oznaczenia załączników B. Obie mogą pracować równolegle. Dopiero po potwierdzonym zakończeniu A i B osoba Z może połączyć papierowe strony w zestaw C. Punkt 0 oznacza rozpoczęcie konkursu bibliotecznego, jednostką czasu jest minuta modelu, a nie czas jakiejkolwiek procedury medycznej. Czas każdej czynności jest dokładnie znany, jeśli wpisano początek i koniec.

| Czynność | Początek | Koniec | Czas | Warunek rozpoczęcia |
|---|---:|---:|---:|---|
| A | 0 | 7 | 7 | start |
| B | 0 | 4 | 4 | start |
| C | 7 | 10 | 3 | zakończenie A oraz B |

A i B nakładają się przez pierwsze 4 minuty. Suma czasów trzech czynności wynosi 7 + 4 + 3 = 14 minut pracy. Czas od początku procesu do końca C wynosi jednak 10 minut. Nie ma sprzeczności: kilka osób może pracować jednocześnie, więc w tych samych czterech minutach wykonywano dwie czynności. Różnica byłaby istotna dla organizacji archiwum, ale nie jest wskazówką dotyczącą obsługi osoby chorej.

Kiedy można rozpocząć C? Dopiero w 7, bo wtedy oba wcześniejsze zadania są faktycznie zakończone. Jeżeli B zostanie skrócone z 4 do 2 przy zachowaniu A i C, zakończenie całości nie przesunie się: A nadal kończy się w 7. Jeśli A wydłuży się do 9, a B nadal zakończy się w 4, C przy niezmienionym czasie trwałoby od 9 do 12. Są to arytmetyczne konsekwencje założeń modelu, nie dowód, że realny proces da się przyspieszyć przez pomijanie czynności.

~~~mermaid
flowchart LR
    S["Start 0"] --> A["Spis A: 0–7"]
    S --> B["Załączniki B: 0–4"]
    A --> G["Oba warunki spełnione w 7"]
    B --> G
    G --> C["Zestaw C: 7–10"]
~~~

**Opis alternatywny:** A i B rozpoczynają się równocześnie. B zostaje zakończone w 4, A w 7. C może rozpocząć się dopiero po zakończeniu obu, czyli w 7; trwa do 10. Czas procesu wynosi 10 minut, natomiast suma czasów pracy wynosi 14 minut.

## 3. Zadania do samodzielnego rozwiązania

Wszystkie punkty na osi czasu są umowne i odnoszą się do archiwum. Podaj obliczenia, jednostki i opis znaczenia wyniku. Nie przeliczaj tych wielkości na czas reakcji ratunkowej ani nie użytkuj ich jako normy. W szczególności nie wolno wnioskować, że jakaś czynność ważna dla bezpieczeństwa mogłaby zostać pominięta dlatego, że zwiększa czas lub nakład pracy.

**Zadanie A — dwa równoległe odcinki (3 pkt).**

A jest wykonywane od 2 do 10, B od 2 do 6, C od 10 do 15. C wymaga zakończenia zarówno A, jak i B. Oblicz łączny czas pracy, czas od pierwszego rozpoczęcia do końca C i długość nakładania się A oraz B. Wyjaśnij różnicę między dwiema pierwszymi wartościami, wskazując dokładnie jeden wspólny fragment liczenia.

**Zadanie B — przesuwający się warunek (3 pkt).**

W punkcie 0 A i B zaczynają się jednocześnie. A trwa 8 minut, B trwa 5, C trwa 4 i może zacząć się dopiero po obu. Podaj czas zakończenia C w pierwotnym modelu, następnie w wariancie, w którym B trwa 10 minut, i w kolejnym wariancie, w którym tylko A skrócono do 6 minut przy pierwotnym czasie B. Nie zakładaj opóźnień ani innych zmian poza wskazanymi w zadaniu. Wyjaśnij, czemu skrócenie jednej czynności nie musi przesuwać końca całego procesu, jeśli inna czynność nadal wyznacza warunek gotowości.

**Zadanie C — potwierdzenie i brak danych (3 pkt).**

| Czynność | Status w papierowym raporcie |
|---|---|
| A | koniec potwierdzony w 8 |
| B | dokument wysłany w 6, brak potwierdzonego końca weryfikacji |
| C | plan rozpoczęcia po zakończeniu A i B, brak zapisu wykonania |

Czy można stwierdzić, że C rozpoczęło się w 8? Czy znamy całkowity czas procesu? Dla celów ćwiczenia C wymaga potwierdzonego ukończenia obu wcześniejszych działań. Zapisz krótki komunikat, który nie utożsamia przesłania B z potwierdzonym wynikiem i nie ogłasza C jako wykonanego. Nie twórz samodzielnie brakujących godzin.

**Zadanie D — ocena notatki zespołowej (3 pkt).**

Fikcyjny redaktor napisał: „Cała dokumentacja została przekazana, bo sporządzenie A i wysłanie B odnotowano do punktu 8. C uznaję za zakończone po upływie czterech minut”. Masz do dyspozycji wyłącznie raport C. Rozpoznaj trzy nieuprawnione stwierdzenia lub założenia, przygotuj poprawiony komunikat o statusie i zaproponuj dwie informacje, o które poprosisz nauczyciela w roli koordynatora archiwum. Następnie zapisz odrębne zdanie o zasadzie bezpieczeństwa w rzeczywistym stanie nagłym: dokumentacyjne zadanie nie może stanowić warunku opóźniającego niezbędną pomoc. Zachowaj granice roli kursanta, nie proponuj leczenia.

## 4. Forma i kryteria

Oddaj obliczenia A–B, krótką notatkę C oraz poprawiony komunikat D. Każda część po 3 pkt, maksymalnie 12 pkt. Proponowany próg 9/12 po poprawie istotnych błędów rozumienia. Nie jest to kwalifikacja zawodowa.

## 5. Materiały źródłowe 🌍

- [AHRQ: Check-Back (or Repeat-Back)](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html), USA, angielski urzędowy materiał o weryfikacji przekazanej informacji.
- [WHO: Communication During Patient Hand-Overs](https://www.who.int/docs/default-source/patient-safety/patient-safety-solutions/ps-solution3-communication-during-patient-handovers.pdf), 2007, angielski dokument międzynarodowy wprowadzający podstawy uporządkowanego przekazu.
- [Pacjent.gov.pl: Pogotowie i numer alarmowy](https://pacjent.gov.pl/pogotowie-i-numer-alarmowy), Polska, oficjalny materiał o dostępie do pilnej pomocy.
- [AHRQ Patient Safety: TeamSTEPPS Check Back — Long-Term Care](https://www.youtube.com/watch?v=dt3j_LXB76M), USA, 2015, angielski film szkoleniowy. Odsyłacz przydatny do wskazania, jak odróżnia się potwierdzenie przekazu od dalszych działań. Nie wyznacza czasów ani procedur stosowanych w dzisiejszym ćwiczeniu.

Zweryfikowano adresy i opisy 25.12.2026. Nie potwierdzono trafnego otwartego materiału po czesku, słowacku, rosyjsku lub chińsku dla dokładnie tego modelu. Nie pobierano nagrań, nie kopiowano materiałów i nie korzystano z danych medycznych.
