# 14.8. Zadanie oceniane – równoważność formatu w warsztacie i oddzielenie dostępu od wyniku

🎯 **Cel:** rozpoznawanie, czy odmienne sposoby przedstawienia danych pozwalają wykazać tę samą kompetencję, oraz odróżnianie braku dostępu, braku odpowiedzi i odpowiedzi niepoprawnej. Powiązanie z lekcją 14.8, część 14.8.2 (dobór narzędzia), 14.8.3–4 (identyfikacja i kontrola danych) i 14.8.7 (omówienie wyników). Nauczanie teorii i praktyki na fikcyjnych kartach, około 50 minut.

**Bezpieczeństwo:** wszystkie osoby, pliki, etykiety, raporty i wyniki są fikcyjne. Wystarczą papier i kalkulator. Nie uruchamiamy aplikacji, symulatorów urządzeń, pomp, czujników, rzeczywistych systemów dokumentacji ani narzędzi klinicznych. Nie analizujemy danych rzeczywistych osób, nie konfigurujemy oprogramowania, nie testujemy infrastruktury ani nie wykonujemy żadnych procedur na człowieku. Nie stawiamy diagnoz, nie wydajemy zaleceń i nie oceniamy sprawności zawodowej. Udział jest dobrowolny; nie żądamy ujawniania niepełnosprawności ani odgrywania cudzych ograniczeń. W rzeczywistej sytuacji zagrożenia życia należy szukać odpowiedniej pomocy, a nie wykonywać ćwiczenia.

## 📖 Teoria – porównywalność zadania a jednolitość formatu

Celem oceniania w tej pracowni jest sprawdzenie, czy uczestnik prawidłowo rozpoznaje brak danych, status raportu i tożsamość fikcyjnego rekordu. Umiejętność obsługi określonej marki aplikacji, szybkość kliknięcia, rozpoznawanie koloru ikon i umiejętność odczytania małego tekstu nie są częścią tego celu. Jeżeli sukces zależy głównie od takich czynników, ocena nie mierzy w pełni zamierzonego efektu. W podejściu Universal Design for Learning (UDL) CAST proponuje różne drogi dostępu do informacji i wyrażania wiedzy. Nie oznacza to obniżenia wymagań merytorycznych. Dwa różne formaty mogą mieć ten sam cel i te same kryteria oceny, jeśli przekazują odpowiadające sobie dane oraz pozwalają na niezależną odpowiedź.

Alternatywa tekstowa nie jest tylko hasłem „rysunek pokazuje wykres”. Powinna przenosić te informacje, bez których nie można wykonać zadania. W3C WAI rozróżnia prostą informację obrazową i złożone diagramy, dla których odpowiednik tekstowy powinien przekazać istotne dane i relacje. W symulowanym raporcie kluczowe mogą być identyfikator, jednostka, znacznik czasu, status weryfikacji i sposób powiązania. Jeśli tekst pomija pole, które grafika udostępnia, nie jest równoważny dla tego efektu uczenia się. I odwrotnie: jeśli tekst wprost mówi, którą odpowiedź wybrać, podczas gdy grafika wymaga własnego rozumowania, tekst może stać się niezamierzoną podpowiedzią. Alternatywa zachowuje fakty i strukturę, lecz nie dopisuje interpretacji, której wykonanie jest przedmiotem oceny.

Nie każda trudność jest barierą niezwiązaną z celem. Rozpoznanie sprzeczności między dwoma poprawnie dostępnymi raportami jest zamierzonym wyzwaniem merytorycznym. Niewidoczny znacznik, brak jednostki w alternatywie lub niemożność zapisania odpowiedzi są elementami formatu i organizacji sytuacji. Rozróżnienie wymaga dokładnego zdefiniowania celu i dowodów, a nie przypisywania uczestnikowi braków na podstawie pojedynczego zdarzenia. W tym warsztacie nie próbujemy „symulować niepełnosprawności”; analizujemy tylko niespójne materiały. Nie trzeba uzasadniać prośby o alternatywną wersję ujawnieniem diagnozy lub cechy zdrowotnej.

W raporcie z przebiegu ćwiczenia liczba osób, którym przypisano zadanie, liczba osób, które otrzymały równoważne informacje, liczba kompletnych odpowiedzi i liczba poprawnych odpowiedzi to odrębne mianowniki. Brak odpowiedzi wskutek niedostępnego pola nie oznacza zera punktów merytorycznych. Odpowiedź niepoprawna przy dostępie do wszystkich informacji może otrzymać zero za konkretne kryterium; nie oznacza to automatycznie braku zdolności do uczenia się. Prowadzący powinien osobno zapisać przeszkodę, zorganizować równoważne warunki i umożliwić ponowną próbę, zgodnie z zasadami kursu. Nie wybiera się dogodniejszego mianownika tylko po to, aby uzyskać atrakcyjniejszy wynik.

```mermaid
flowchart TD
A[Cel oceny: kontrola fikcyjnych danych] --> B[Wersja wizualna i tekstowa]
B --> C{Czy oba warianty mają te same informacje}
C -->|Nie| D[Oznacz nierównoważność i wstrzymaj ocenę]
C -->|Tak| E{Czy można udzielić odpowiedzi}
E -->|Nie| F[Zapisz barierę bez przypisywania 0]
E -->|Tak| G[Oceń merytorycznie wspólną rubryką]
D --> H[Omów i udostępnij równoważny wariant]
F --> H
G --> H
```

**Tekstowy odpowiednik:** cel merytoryczny określa wymagane informacje w wersji wizualnej i tekstowej. Jeżeli warianty nie są równoważne, zaznacz brak i wstrzymaj ocenę. Jeżeli są równoważne, sprawdź możliwość udzielenia odpowiedzi. Przy barierze nie przypisuj zera za wiedzę; dopiero odpowiedź w równoważnych warunkach podlega wspólnej rubryce. Omów przebieg i udostępnij równoważny wariant.

## 🧩 Rozwiązany przykład

Wersja wizualna jest opisana bez rzeczywistego ekranu: napis „L-17”, znacznik czasu t=4, status wstępny, wartość 30 J, jednostka J. Drugi rekord L-17 ma t=6, status końcowy, wartość 32 J. W ćwiczeniu należy rozpoznać, który zapis jest aktualnie potwierdzonym raportem, bez analizowania znaczenia wartości. Wadliwa alternatywa tekstowa: „Dwa rekordy L-17, wartości 30 i 32 J”. W tej formie nie da się ustalić ze źródła statusów, nawet jeżeli ktoś przypadkowo wybierze 32 J. Nieprawidłowość dotyczy materiału.

Poprawna alternatywa: „Rekord L-17, t=4, wstępny, 30 J. Rekord L-17, t=6, końcowy, 32 J”. Odwołuje się do tych samych pól; nie pisze „wybierz drugi”. Wspólna rubryka dopiero po odpowiedzi sprawdza poprawny wybór, wskazanie statusu i zachowanie historii. Jeżeli uczestnik z wadliwą wersją wskazał 30 J, nie wolno interpretować tej próby jako niezrozumienia statusu, którego w ogóle nie otrzymał. Trzeba zaoferować poprawny wariant.

## 📝 Praca samodzielna

### A. Papierowe karty wariantów

W każdym wierszu oceń, czy alternatywa daje równoważną podstawę do wykonania zadania, wskaż brak lub podpowiedź i przygotuj tekst bez udzielania odpowiedzi.

| Karta | Cel | Dane wariantu wizualnego (opis) | Alternatywa proponowana |
|---|---|---|---|
| A | wykryć niezgodność jednostek | S1: 20 J; S2: 20 K; J i K są odrębnymi fikcyjnymi jednostkami | „S1 i S2 mają wartość 20” |
| B | wykryć błędne powiązanie | raport R5 wskazuje obraz O7; obraz O7 ma identyfikator SY2, raport R5 ma SY1 | „R5: SY1 → O7: SY2” |
| C | ustalić brak pola | rekord M1: liczba nieustalona, jednostka J; M2: liczba 0, jednostka J | „M1 i M2: 0 J” |
| D | wybrać wersję potwierdzoną | K3-v1: t=1, końcowy; K3-v2: t=3, projekt | „Wybierz K3-v1; wersja v2 to projekt” |

1. Dla A–D podaj status równoważności, popraw alternatywę i uzasadnij.
2. Zdefiniuj trzy wspólne kryteria, które da się zastosować niezależnie od sposobu udzielenia odpowiedzi: rozpoznanie pola, wskazanie podstawy i granica wnioskowania.
3. Wyjaśnij dlaczego nie wolno udzielić pomocy merytorycznej przez opis alternatywny, a jednocześnie należy zapewnić pełną informację.

### B. Dwie grupy fikcyjnych prób

Karty X i Y przedstawiają inne zestawy 10 przypisanych zadań, a nie rzeczywistych uczestników ani randomizowany eksperyment.

| Wariant | przypisane | równoważny dostęp | ważna odpowiedź | poprawna odpowiedź |
|---|---:|---:|---:|---:|
| X | 10 | 8 | 6 | 5 |
| Y | 10 | 10 | 8 | 6 |

4. Dla X i Y oblicz dostęp względem przypisanych, ważne odpowiedzi względem przypisanych oraz poprawność wśród ważnych odpowiedzi. Wyjaśnij, dlaczego 5/10 i 6/10 to inne pytanie niż poprawność wśród ważnych.
5. Ustal liczby prób bez równoważnego dostępu i prób z dostępem, ale bez ważnej odpowiedzi. Nie wymyślaj przyczyny niezłożenia odpowiedzi.
6. Przygotuj krótką notatkę omówienia: co zmienić w kartach i jak później udostępnić równoważną wersję, bez diagnozowania potrzeb zdrowotnych, bez oceniania ludzi na podstawie formatu. Wyjaśnij, jak nie dopuścić do podwójnego liczenia jednej próby po korekcie.

## 🌍 Źródła

- [CAST: UDL and Assessment](https://udloncampus.cast.org/page/assessment_udl), USA, angielski, edukacyjna metodologia; [UDL Guidelines 3.0: Action & Expression](https://udlguidelines.cast.org/action-expression/). Wspólne wymagania przy różnych drogach odpowiedzi.
- W3C WAI, [Complex Images](https://www.w3.org/WAI/tutorials/images/complex/), międzynarodowe materiały instytucjonalne, angielski; kompletne odpowiedniki istotnych informacji.
- W3C WAI, [Text to Speech – Web Accessibility Perspectives](https://www.w3.org/WAI/perspective-videos/speech/), publiczne edukacyjne wideo i transkrypcja z opisem obrazu, angielski. Sprawdzono stronę i publiczny opis, nie odtwarzano nagrania, nie kopiujemy mediów.
- AHRQ, USA, [Simulation To Improve Patient Safety: Getting Started](https://www.ahrq.gov/sites/default/files/wysiwyg/patient-safety/resources/simulation/simulation-issue-brief.pdf), angielski, instytucjonalny materiał dotyczący edukacji symulacyjnej i omówienia.
- [MoodleDocs: GIFT format](https://docs.moodle.org/401/en/GIFT), angielski. Dokumentacja formatu, bez importu.

Bank: `../../question-bank/14_8.gift`. Klucz prowadzącego jest oddzielnym plikiem.
