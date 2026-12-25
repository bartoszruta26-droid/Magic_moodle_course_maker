# 6.7. Zadanie oceniane: kalendarz miesiączkowania a udokumentowany odstęp

🎯 **Cel:** umieć oddzielić częstość, regularność i czas trwania zapisanego krwawienia od hipotez dotyczących jego przyczyny. Powiązanie z rozdziałem 6.7, zwłaszcza częścią 3.1 (historia miesiączkowania), 5.1 (pojęcia klasyfikacyjne) oraz 20 (dokumentacja rozumowania).

**Zakres bezpieczeństwa:** wszystkie opisane osoby i liczby są fikcyjne. Wystarczą papier, ołówek i kalkulator. Nie zbieraj historii własnej ani innych uczestników; nie dokonuj badań, nie rozpoznawaj schorzeń, nie wyznaczaj płodności, nie podejmuj decyzji dotyczących leków. W realnej sytuacji interpretacja kliniczna należy do wykwalifikowanego zespołu. Niepokojące rzeczywiste dolegliwości wymagają profesjonalnej oceny, a nie wykonywania tego ćwiczenia. Materiał nie nadaje uprawnień klinicznych.

## 📖 Podstawy

Kalendarz to zapis zdarzeń, nie bezpośrednia obserwacja aktywności wszystkich elementów osi reprodukcyjnej. Krwawienie może być związane z różnymi mechanizmami. Nawet podobny przebieg czasowy nie dowodzi wspólnej przyczyny, a regularnie powtarzające się zgłoszenia nie potwierdzają samoistnie owulacji. W terminologii FIGO do opisu historii krwawień wykorzystuje się odrębne cechy: odstępy między początkami, zmienność tych odstępów, trwanie i odczuwaną obfitość, a także zdarzenia między miesiączkami. W tym warsztacie klasyfikujemy wyłącznie pewność zapisów liczbowych. Nie stosujemy norm zależnych od wieku ani progów klinicznych.

Długość pełnego odstępu jest różnicą ordinalnych numerów dwóch kolejnych początków. Czas trwania pojedynczego epizodu z pełną obserwacją od dnia a do b włącznie to b minus a plus jeden. Te dwa rachunki mają różne konwencje, ponieważ odstęp między początkami nie obejmuje ponownie dnia następnego początku. Jeśli początek jest poprzedzony przerwą w dokumentowaniu, może reprezentować pierwszy dzień zauważony, niekoniecznie dzień rozpoczęcia. Podobnie ostatni dzień zgłoszenia nie zawsze jest dniem zakończenia. Rozpatruj zapis daty oddzielnie od sposobu ustalenia daty.

W analizie dydaktycznej używamy etykiet: P oznacza potwierdzony początek, K koniec epizodu potwierdzony dalszą obserwacją, B obserwację bez zdarzenia, X brak materiału, a E zdarzenie o nieustalonym początku. Brak wpisu nie jest równoważny B. Osoba może nie chcieć prowadzić zapisków; nie stanowi to jej winy ani dowodu nieprawidłowości biologicznej. W fikcyjnym modelu B oznacza taką relację uczestniczki, nie wynik obiektywnego badania. Nie konstruuj kategorii „normalna osoba” z kompletności formularza.

```mermaid
flowchart TD
A[Zapis epizodów i dni obserwacji] --> B{Dwa potwierdzone początki i ciągła obserwacja}
B -->|Tak| C[Oblicz odstęp między początkami]
B -->|Nie| D[Odstęp niepewny lub otwarty]
C --> E[Porównaj tylko pełne odstępy]
D --> F[Zachowaj brak i źródło]
E --> G[Opis historii bez rozpoznania]
F --> G
```

**Alternatywa tekstowa:** najpierw ustal początek i ciągłość. Dopiero dwa potwierdzone kolejne początki umożliwiają obliczenie odstępu. Gdy obserwacja jest niepełna, zachowaj źródło i niepewność, a pełne odstępy zestawiaj bez dopisywania brakujących. Ostateczny wniosek jest opisem historii, nie rozpoznaniem.

## 🧩 Rozwiązany przykład

Karta W obejmuje 70 umownych dni. Pierwsze zapisane epizody to dni 4–7, 30–34 i 58–61. Każdy początek został potwierdzony; wszystkie pozostałe dni są oznaczone B. Zatem dwa pełne odstępy wynoszą 26 i 28 dni. Ich średnia w tej karcie to 27 dni, a rozpiętość 2 dni. Trwanie epizodów wynosi odpowiednio 4, 5 i 4 dni. Od dnia 58 do końca obserwacji upłynęło 12 dni pomiędzy znanymi numerami; nie jest to pełny odstęp, gdyż nie znamy następnego początku. Można nazwać ten fragment prawostronnie otwartą obserwacją, bez twierdzenia, że następny epizod wystąpi lub nie wystąpi w konkretnym dniu.

Karta W2 ma inny zapis: epizody 4–7 i 30–34 pozostały potwierdzone, ale dni 50–57 oznaczono X. Na dzień 58 wpisano E, dalsze dni 59–61 zawierają relację o tym samym zdarzeniu, a dzień 62 opisano jako B. Zachowujemy 26 dni jako jedyny pełny odstęp. Liczba 28 jest różnicą między datami widocznymi na kartach, lecz nie potwierdza kolejnego odstępu. Nie znamy początku ostatniego epizodu, a brak obserwacji mógł ukryć wcześniejsze zdarzenie. Cztery dni zapisów o krwawieniu nie muszą oznaczać czterech dni całego zdarzenia. W2 nie daje podstaw do obliczenia zmienności pełnych odstępów, bo dysponujemy tylko jednym. Nie zastępujemy braku zerem.

## 📝 Praca samodzielna (45 minut)

### A. Cztery karty

Każdy dzień niewymieniony jako epizod lub X jest B. Początki wymienionych epizodów są P, z wyjątkiem jawnie oznaczonych E. Daty końców przed X lub końcem okna nie potwierdzają końca. Każda karta jest niezależnym fikcyjnym przykładem.

| Karta | Okno | Zdarzenia | Braki |
|---|---|---|---|
| A | 1–100 | P 5–9; P 32–35; P 60–65; P 91–94 | brak |
| B | 1–100 | P 5–9; P 32–35; E 60–65; P 91–94 | 52–59 |
| C | 1–75 | E 1–4; P 26–29; P 54–57 | brak w oknie; przed początkiem okna brak materiału |
| D | 1–75 | P 5–9; P 35–38; P 72–75 | brak w oknie; po 75 brak materiału |

1. Dla każdej karty wymień pełne odstępy między kolejnymi potwierdzonymi początkami. Wyjaśnij dlaczego nie wolno połączyć P 32 i P 91 w karcie B w jeden pełny odstęp.
2. Dla każdego kompletnego epizodu oblicz czas trwania. Dla nierozstrzygniętego podaj tylko liczbę faktycznie zapisanych dni, bez imputacji.
3. Wyznacz średnią i rozpiętość pełnych odstępów tylko tam, gdzie istnieją co najmniej dwa. Podaj mianownik, a wyniku z podzbioru nie porównuj jako charakterystyki pełnego życia osoby.
4. Wskaż przedziały otwarte i brak materiału, który może zmieniać interpretację.

### B. Korekta dokumentacji

W fikcyjnym raporcie dla B widać zdanie: „średnia 28,7 dnia, trzy pełne cykle, regularna czynność jajnika”. Napisz bezpieczne, krótkie sprostowanie zawierające liczbę faktycznie pełnych odstępów, źródło niepewności, co można obliczyć, oraz czego nie można wnioskować. Nie diagnozuj.

Osobna karta E zawiera informacje o epizodzie zapisanym między dniami 12 i 14. W osobnym polu osoba wskazuje znaczące ograniczenie aktywności społecznej, ale nie ma danych ilościowych o obfitości. Oceniający ma zrekonstruować liczbę mililitrów z samych trzech dni. Wyjaśnij, dlaczego żądanie jest nieuzasadnione. Ułóż dwa oddzielne zdania dokumentujące czas trwania i wpływ na funkcjonowanie.

### C. Jakość komunikacji i źródła

Napisz notatkę przekazania dla fikcyjnej osoby prowadzącej zajęcia. Zawrzyj datę zamknięcia okna, konwencję odstępu, liczbę kompletnych obserwacji i powód niewłączania reszty. Nie umieszczaj żadnych identyfikatorów rzeczywistych osób. Na końcu podaj dwie rzeczy, których sam kalendarz nie dowodzi, oraz jedno neutralne zdanie wyjaśniające różnicę między brakiem obserwacji i brakiem zgłoszonych dolegliwości. Nie oczekuj od nikogo ujawnienia prywatnej historii.

## 🔗 Źródła do pracy

- FIGO, rewizja dwóch systemów terminologicznych z 2018 r., artykuł konsensusowy, język angielski: [tekst źródłowy](https://obgyn.onlinelibrary.wiley.com/doi/10.1002/ijgo.12666). Podstawa odrębności cech opisu historii. Nie przenosimy tu progów klinicznych.
- Practice Committee ASRM, 2024, [Current evaluation of amenorrhea](https://www.asrm.org/practice-guidance/practice-committee-documents/current-evaluation-of-amenorrhea/), USA, angielski. Podstawa zrozumienia, że brak miesiączkowania ma różne możliwe mechanizmy; nie jest instrukcją samodzielnej oceny.
- NHS, Wielka Brytania, angielski, 16.01.2018: [Periods: what is a period?](https://www.youtube.com/watch?v=SQ5KqPCjasU), publiczny materiał edukacyjny, przydatny do porównania języka dla odbiorcy nieprofesjonalnego. Sprawdzono publiczny opis i autora, nie odtwarzano filmu; nie kopiujemy materiału. To źródło edukacji, nie dowód kliniczny.
- [MoodleDocs: GIFT format](https://docs.moodle.org/401/en/GIFT), język angielski, dokumentacja formatu. Nie wykonano importu.

Bank powiązany: `../../question-bank/6_7.gift`. Klucz prowadzącego jest oddzielnym plikiem w tym katalogu.
