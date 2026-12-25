# 1.12. Klucz prowadzącego: współczynnik surowy i standaryzacja

Dotyczy [zadania uczestnika](zadanie-uczestnika.md). Wszystkie dane są wymyślone. Nie odnoszą się do rzeczywistych populacji, chorób, usług lub świadczeń. Akceptuj równoważne poprawne rachunki z odpowiednim uzasadnieniem i jednostkami.

## ✅ A. Odwrócenie porównania

R ma 34 dodatnie karty ze 100, czyli 34%. S ma 26 ze 100, czyli 26%. Różnica surowa R względem S wynosi +8 punktów procentowych. W warstwach wyniki to:

- R/A: 2/20 = 10%.
- R/B: 32/80 = 40%.
- S/A: 16/80 = 20%.
- S/B: 10/20 = 50%.

Przy wspólnych wagach po 0,5 dla obu warstw R otrzymuje 0,5 × 10% + 0,5 × 40% = 25%, a S 0,5 × 20% + 0,5 × 50% = 35%. Różnica wynosi teraz −10 punktów procentowych dla R względem S. Kierunek zmienia się, ponieważ w R występuje większy udział warstwy B, w której odnotowano wyższe współczynniki w obu zbiorach. W każdej warstwie R ma współczynnik niższy od S.

To przykład tego, jak skład populacji wpływa na surowe porównanie. Nie wolno jednak nazwać 25% i 35% faktycznie zaobserwowanymi udziałami w pierwotnych populacjach, bo pierwotnie odnotowano 34 i 26 dodatnich kart. Nie wiemy, czy znacznik ma jakiekolwiek znaczenie zdrowotne ani czy różnice wynikają z działalności instytucji. Model nie zawiera danych o jakości opieki.

Przykładowy opis: „Surowy udział dodatnich kart jest wyższy w R (34% wobec 26%). Po zastosowaniu wspólnych wag po 0,5 indeks R jest niższy (25% wobec 35%); różnice składu wpływają na surowe zestawienie, a dane nie rozstrzygają mechanizmu”.

## ✅ B. Zmiana standardu

Standard X: T = 0,8 × 5% + 0,2 × 25% = 4% + 5% = 9%. U = 0,8 × 15% + 0,2 × 20% = 12% + 4% = 16%. Różnica T względem U wynosi −7 punktów procentowych.

Standard Y: T = 0,2 × 5% + 0,8 × 25% = 1% + 20% = 21%. U = 0,2 × 15% + 0,8 × 20% = 3% + 16% = 19%. Różnica wynosi +2 punkty procentowe. Wyniki porównania zmieniają kierunek wraz ze zmianą wspólnej struktury, ponieważ różnica między T i U ma różny kierunek w warstwach A i B.

Nie wolno zestawiać 9% obliczonych dla T przy X z 19% obliczonymi dla U przy Y jako zgodnie standaryzowanej różnicy. W takim zestawieniu odmienna jest zarówno populacja, jak i standard. Można pokazać obie pary jawnie jako dwa odrębne scenariusze analityczne. Wniosek: podaj standard, wagi, warstwy i definicję współczynnika, aby odbiorca mógł odtworzyć rachunek.

## ✅ C. Brak danych warstwy

W = 0,5 × 20% + 0,5 × 40% = 10% + 20% = 30%. Dla V znamy jedynie współczynnik A: 10/100 = 10%. Znany składnik wynosi 0,5 × 10% = 5 punktów procentowych. Nie można obliczyć pełnego indeksu V bez współczynnika B, ponieważ standard przypisuje mu niezerową wagę, równą 0,5.

Przy zakresach logicznych współczynnika B od 0% do 100%: minimum V = 5% + 0,5 × 0% = 5%; maksimum V = 5% + 0,5 × 100% = 55%. To granice możliwości arytmetycznych przy założeniu określonym w zadaniu. Nie są statystycznym przedziałem ufności, szacunkiem prawdopodobieństwa ani sugestią, że wartość środkowa stanowi najlepszą ocenę. Wskaźnik W równy 30% mieści się między tymi granicami, więc na podstawie tych danych nie ustalimy kierunku porównania V i W.

Typowy błąd to wstawienie zera za brakujący wynik B, a następnie przedstawienie 5% jako kompletnego wyniku. Takie zero jest założeniem skrajnym, nie obserwacją. Możemy zachować informację o znanym składniku, ale wyraźnie oznaczyć brak pełnego indeksu.

## ✅ D. Komunikat

Przykładowe brakujące informacje: wspólna definicja znacznika i okresu, liczebności oraz wyniki w odpowiednich warstwach, zakres kompletności danych, zastosowane wagi i źródło standardu. Akceptuj dowolne dwie właściwie uzasadnione informacje, które są potrzebne do porównania. Nie zakładamy, że źródła rejestrowały tę samą cechę tylko dlatego, że tytuły kolumn są podobne.

Surowy udział opisuje populację przy określonych warunkach pomiaru. Nie mówi, czy dana osoba ma rozpoznanie ani co jest przyczyną jej stanu. Standaryzacja nie eliminuje wszystkich innych czynników, błędów pomiaru lub selekcji. Nie ma podstaw do oceny wartości ludzi, przypisywania odpowiedzialności lub planowania indywidualnego postępowania.

Modelowy komunikat: „W dwóch zbiorach odnotowano różne udziały surowe. Nie potwierdzono zgodności definicji ani wag, dlatego nie wiadomo, w jakim zakresie wartości są porównywalne. Potrzebna jest weryfikacja metodologiczna i kompletności źródeł przez przygotowaną do tego osobę”. Uczestnik może przedstawić alternatywne słowa, jeżeli zachowują neutralność i ograniczenia.

## 📊 Rubryka 12 punktów

| Zadanie | Punkt 1 | Punkt 2 | Punkt 3 |
|---|---|---|---|
| A | oba surowe i cztery swoiste | oba standaryzowane | wyjaśnienie kierunku i ograniczeń |
| B | poprawny standard X | poprawny standard Y | wspólne wagi i brak mieszanego porównania |
| C | poprawny W | poprawna znana część V i nieobliczalność | logiczne granice i brak interpretacji probabilistycznej |
| D | dwa brakujące elementy | brak indywidualnego rozpoznania | neutralny komunikat i właściwa weryfikacja |

Każdy z 12 elementów ma jeden punkt. Proponowane kryterium osiągnięcia celu: 10/12 oraz brak przypisania osobie diagnozy lub zalecenia zdrowotnego na podstawie modelowej statystyki. Jest to autorska rubryka dydaktyczna, nie walidowany egzamin kompetencji klinicznych. Quiz 12 pytań GIFT ma osobny wynik.

### 🔁 Informacja zwrotna

W A pokaż strukturę obu populacji na papierowych paskach po 100 kratek. W B zaznacz, że alternatywne wagi dotyczą obu porównywanych populacji. W C pozostaw puste pole B i zapisz zakres logiczny z obu skrajnych wariantów. W D przeczytaj komunikat, szukając słów oskarżających zamiast faktów. Następne ćwiczenie powinno wykorzystywać nowe dane syntetyczne.

Źródła statystyczne zamieszczono w zadaniu. Dokumentacja formatu: [MoodleDocs GIFT](https://docs.moodle.org/502/en/GIFT_format), sprawdzono 25.12.2026. Nie wykonano importu, nie zmieniono Moodle i nie przetwarzano rzeczywistych danych osobowych.
