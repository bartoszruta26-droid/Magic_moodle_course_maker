# 9.1 Planowanie pracy zespołu — ścieżka krytyczna w zadanym grafie

**Powiązana stabilna lekcja:** [Planowanie pracy zespołu](../chapters/01-planowanie-pracy-zespolu.md). Uzupełniający rejestr do recenzji specjalisty, bez zmiany lekcji, banku i H5P.

**Cel pojęciowy:** odróżnić w prostym matematycznym modelu CPM (Critical Path Method, Kelley i Walker, 1959) najdłuższą drogę liczoną sumą założonych czasów od najwcześniejszego końca całej sieci i zapasu w krótszej gałęzi. To inny cel niż WBS, który porządkuje zakres pracy. Tutaj istnieje z góry zadana sieć zależności. Nie tworzymy planu rzeczywistej pracy, nie przydzielamy ludzi, zasobów lub urządzeń.

## 🗂️ Fikcyjna układanka z czterech kart

Umowa papierowego modelu: A trwa 2 jednostki, B 3, C 1, D 2. Po zakończeniu A można równolegle rozpocząć B i C; D rozpoczyna się dopiero po obu. Czas startu A wynosi symbolicznie 0, liczby są deterministyczne, brak innych ograniczeń, zasobów współdzielonych, przesunięć i dodatkowych krawędzi. To nie są godziny pracy osoby, czas leczenia, badania czy świadczenia.

| Karta | Czas symboliczny | Zależność |
|---|---:|---|
| A | 2 | start |
| B | 3 | po A |
| C | 1 | po A, równolegle z B |
| D | 2 | po obu B i C |

Droga A–B–D ma długość 2 + 3 + 2 = 7. Droga A–C–D ma długość 2 + 1 + 2 = 5. D musi czekać na obie gałęzie; przy podanych założeniach koniec najwcześniejszy to max(7, 5) = 7, a nie minimum, suma obu dróg, ani suma dwóch gałęzi i wspólnych węzłów liczonych podwójnie. A, B i D leżą tu na jedynej ścieżce krytycznej. Wartość 2 jest zapasem czasu C względem tego konkretnego końca (przy nieruchomych pozostałych założeniach). Gdy w umownym modelu B przyjmie 4 zamiast 3, koniec wyniesie 8. Gdy jedynie C zmieni się na 2, koniec nadal wyniesie 7. Nie uogólniamy tego na inne sieci ani rzeczywiste sytuacje.

W różnych grafach może istnieć więcej niż jedna najdłuższa droga. Krytyczność w modelu CPM nie oznacza pilności klinicznej, wagi moralnej lub znaczenia w zespole. Nie jest kryterium wyboru działania ani gwarancją terminu w rzeczywistym projekcie. Ustalenie rzeczywistych cząstkowych czasów i ograniczeń zasobowych wykracza poza przykład.

![Graf: A prowadzi równolegle do B i C, a obie gałęzie zbiegają się przed D. Sumy 7 i 5 dają najwcześniejszy koniec 7 w przyjętym modelu, z różnicą gałęzi 2.](09_01_sciezka_krytyczna.svg)

- [Mermaid — polskie etykiety](09_01_sciezka_krytyczna.mmd)
- [Edytowalny diagram draw.io XML](09_01_sciezka_krytyczna.drawio.xml)
- Alternatywa tekstowa: górna część diagramu przedstawia graf z dwiema drogami, dolna niezależne porównanie ich sum. Początek A i koniec D są wspólne. Koniec całej sieci wymaga zakończenia obu gałęzi; maksimum wynosi 7. Różnica 2 dotyczy tylko zadanego grafu.

## 📚 Rejestr sprawdzonych źródeł i materiałów (29.12.2026)

| Autor / organizacja, tytuł, data i język | Rodzaj i znaczenie | URL oraz status dostępu |
|---|---|---|
| James E. Kelley Jr., Morgan R. Walker, *Critical-Path Planning and Scheduling*, 1959, EN | Źródło historyczne pierwotnego pojęcia sieci zależności i czasu; nie odtwarzamy modeli rzeczywistych przedsięwzięć | [ACM DOI](https://doi.org/10.1145/1460299.1460318), [metadane CiNii](https://cir.nii.ac.jp/crid/1364233270854294400). Publiczne metadane; pełny tekst może mieć ograniczenia i nie kopiujemy grafiki |
| IIT Roorkee / NPTEL, *Lecture 20: Critical Path Method (CPM)*, 17.01.2024 (wideo), EN | Wideo akademickie; tylko terminologia: ścieżka, czas i zapas | [YouTube](https://www.youtube.com/watch?v=fDh0K3SYT6A), [strona NPTEL](https://nptel.ac.in/courses/110107430/lesson/71427). Metadane tytułu/kanału/daty potwierdzone, odtwarzanie/napisy/licencja niepotwierdzone |
| University of Toronto, Engineering Education Technology Office, *Module 5: Project Time Management*, EN, dokładna data niepodana | Publiczny katalog materiałów wideo CPM 1a/1b; odczyt pojęć, nie realizacja harmonogramu | [katalog uczelni](https://edtech.engineering.utoronto.ca/project-catalog/project-management/module-5-project-time-management/). Zweryfikowany spis materiałów, bez potwierdzenia odtwarzania i praw |
| Universitat Politècnica de València, *Programación de proyectos I: Método del Camino Crítico*, 2016, ES | Film akademicki, terminologia hiszpańska camino crítico; nie stosować przykładów do rzeczywistego zarządzania | [UPV TV](https://www.upv.es/visor/media/aed44480-021e-11e6-851a-656f7e06a374/c). Publiczna karta materiału; odtwarzanie/licencja niepotwierdzone |
| Silvie Bilková, Jiřina Hrbáčková, Markéta Kovaříková, Eva Punčochářová, Erika Putnová, Petra Stejskalová, Ladislav Václavík, Masaryk University Language Centre, *BE-Learning – Project Management: Listening activity*, EN, dokładna data niepodana | Edukacyjny materiał językowy z odsyłaczem do filmu o CPM. W tym kursie tylko słownictwo critical path | [repozytorium dydaktyczne MUNI](https://is.muni.cz/do/rect/el/estud/esf/js24/be_learning/web/pages/04_02_listening.html). Dostępna karta; odtwarzanie i prawa nagrania zewnętrznego niepotwierdzone |
| Operations Research & Scheduling Research Group, Ghent University, *Project Management @ Amazon*, EN, data niepotwierdzona | Katalog zajęć wideo m.in. o network analysis i CPM; wyłącznie nazwy pojęć, nie przykłady rzeczywistej firmy | [UGent](https://www.projectmanagement.ugent.be/node/725). Metadane kursu dostępne; dostęp do wszystkich filmów zależy od kursu, brak potwierdzenia odtwarzania/licencji |

Źródła są wyłącznie odsyłaczami: nie kopiujemy ani nie pobieramy nagrań, muzyki, tekstów źródłowych czy diagramów. Publiczna dostępność linku nie oznacza praw do reprodukcji. Własny diagram jest statyczny i fikcyjny, nie zawiera danych, kliniki, oceny osób lub instrukcji operacyjnych.
