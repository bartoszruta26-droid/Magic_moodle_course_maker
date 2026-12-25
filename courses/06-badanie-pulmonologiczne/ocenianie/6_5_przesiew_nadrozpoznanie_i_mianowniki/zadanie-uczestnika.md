# 6.5. Zadanie oceniane: wynik przesiewu, nadrozpoznanie i czas obserwacji

## 🎯 Cele i organizacja

Uczestnik odróżnia nieprawidłowy wynik przesiewu od potwierdzenia choroby, fałszywy wynik dodatni od nadrozpoznania oraz czas przeżycia liczony od rozpoznania od śmiertelności w obserwowanej kohorcie. Potrafi podać właściwy mianownik odsetka, zachować informacje o nieukończonej weryfikacji i wskazać ograniczenia małego modelu. Czas przewidziany: 40 minut. Praca indywidualna, odpowiedź tekstowa lub równoważny dostępny format, kalkulator dopuszczalny. Wszystkie karty, liczby i zdarzenia są wymyślone. Nie są wynikami rzeczywistej populacji ani badań klinicznych. Zadanie nie służy kwalifikowaniu do przesiewu, interpretacji prawdziwej tomografii, szacowaniu ryzyka osoby, ustalaniu terminów badań i wyboru leczenia.

## 📖 Wprowadzenie

Przesiew jest ukierunkowany na wykrywanie stanów chorobowych w zdefiniowanej grupie, zanim pojawią się objawy stanowiące powód diagnostyki. Wynik dodatni oznacza przekroczenie kryterium przyjętego w programie, nie gotowe rozpoznanie. W badaniach nad przesiewem rzetelna ocena korzyści i szkód wymaga pełniejszego zakresu danych: liczby osób włączonych, informacji o ukończeniu oceny, niezależnych wyników odniesienia oraz obserwacji efektów zdrowotnych. Sam licznik dodatnich wyników nie odpowiada liczbie rzeczywistych rozpoznań.

Fałszywy wynik dodatni odnosi się do wyniku dodatniego przy braku badanej choroby według przyjętego standardu odniesienia. Nadrozpoznanie natomiast może dotyczyć rzeczywiście istniejącej choroby wykrytej w przesiewie, która bez tego wykrycia nie ujawniłaby się klinicznie w ciągu życia osoby. Są to odrębne pojęcia: w drugim przypadku nie chodzi jedynie o błąd klasyfikacji dodatni/ujemny. W rzeczywistości nadrozpoznania nie da się wiarygodnie przypisać konkretnej osobie na podstawie pojedynczego wyniku, rozmiaru zmiany lub braku objawów. Jest to zagadnienie analizowane w określonych badaniach populacyjnych.

Błąd wyprzedzenia diagnozy (lead-time bias) polega na tym, że wcześniejsze rozpoznanie może wydłużyć okres od dnia diagnozy do końca życia, mimo że sama data końca życia pozostała niezmieniona. Dlatego analiza odsetka przeżycia od diagnozy nie odpowiada automatycznie analizie wpływu przesiewu na zgony. Błąd długości trwania fazy bezobjawowej (length bias) wynika z różnic prawdopodobieństwa wykrycia zmian o różnych naturalnych przebiegach. Osoby zgłaszające się do programów mogą się także różnić od osób, które nie uczestniczą. Randomizowane badania NLST i NELSON analizowały śmiertelność z powodu raka płuca w porównywanych grupach; wykazały korzyść w zdefiniowanych warunkach badania. Nie należy przenosić ich wyników na każdą indywidualną sytuację.

```mermaid
flowchart TD
 A[Fikcyjna kohorta zaproszonych] --> B[Wyniki przesiewu]
 B --> C[Wynik dodatni]
 C --> D{Czy dostępny wynik odniesienia?}
 D -->|Nie| E[Niewiadoma, nie wynik fałszywy]
 D -->|Tak| F[Potwierdzenie lub brak potwierdzenia]
 A --> G[Obserwacja wszystkich od wspólnej daty]
 G --> H[Porównanie zgonów w określonym okresie]
 F --> I[Inny mianownik niż śmiertelność kohorty]
 H --> I
 I --> J[Opis korzyści i szkód bez indywidualnych wniosków]
```

Alternatywa tekstowa: od kohorty przejdź do wyników przesiewu, dla dodatnich rozróżnij dostępny wynik odniesienia od braku weryfikacji. Oddzielnie obserwuj wszystkie jednostki od wspólnej daty. Odsetek fałszywie dodatnich wśród zweryfikowanych dodatnich i śmiertelność kohorty wykorzystują różne mianowniki. Zakończ opisem zakresu danych, bez indywidualnej oceny.

## 📝 Przykład rozwiązany (odrębny od zadania)

W fikcyjnej populacji X zaproszono 50 osób, udział w jednej rundzie wzięło 40 osób. Dziesięć ma oznaczenie dodatnie. Osiem dodatnich zweryfikowano: dwie karty zawierają potwierdzoną chorobę, sześć brak choroby według modelowego wyniku odniesienia; dwie nadal są niewiadome. W grupie zaproszonych udział wyniósł 40/50 = 80%. Wśród uczestników rundy odsetek dodatnich to 10/40 = 25%. Wśród zweryfikowanych dodatnich odsetek fałszywie dodatnich to 6/8 = 75%. Nie jest to odsetek wszystkich uczestników i nie można utożsamić go z rzeczywistym odsetkiem dla wszystkich 10 dodatnich bez wyników odniesienia pozostałych dwóch. W modelu 6/40 = 15% opisuje udział już udokumentowanych fałszywie dodatnich wśród uczestników rundy, ale nie pozwala obliczyć klasycznej swoistości ani jej dopełnienia wobec wszystkich osób bez choroby, gdy nie ustalono ich liczby. Żaden wynik nie identyfikuje nadrozpoznania. 

## 🧩 Zadanie A – właściwy mianownik

Wymyślony program P zaprosił 120 jednostek. W jednej rundzie wzięło udział 100 jednostek, każda ma dokładnie jeden wynik przesiewu. Dodatni wynik ma 25 jednostek. Z tych dodatnich 20 ma zakończoną weryfikację: 4 potwierdzoną chorobę i 16 brak choroby zgodnie z fikcyjnym standardem odniesienia. Pozostałe 5 nadal oczekuje. Dla 75 ujemnych nie ma odrębnych wyników odniesienia. Nie ma informacji o udziale kolejnym.

1. Oblicz odsetek udziału wśród zaproszonych, odsetek dodatnich wśród uczestników i odsetek zweryfikowanych wśród dodatnich.
2. Oblicz udział udokumentowanych fałszywych dodatnich wśród zweryfikowanych dodatnich oraz udział wśród wszystkich uczestników. Wyjaśnij różne mianowniki i brak możliwości ustalenia pełnego odsetka wszystkich wyników fałszywych lub swoistości.

## ⏳ Zadanie B – czas do rozpoznania a długość życia

W dwóch kontrfaktycznych historiach jednej fikcyjnej postaci O, przy wspólnym umownym początku roku 0, zapisano:

| Model | Rozpoznanie | Koniec obserwowanego życia |
|---|---:|---:|
| Bez wcześniejszego wykrycia | rok 6 | rok 9 |
| Wcześniejsze wykrycie | rok 3 | rok 9 |

Oblicz czas od rozpoznania do końca życia w każdym modelu, porównaj go z długością życia liczona od roku 0 i wyjaśnij, dlaczego te dane nie dowodzą wydłużenia życia. Nie zaliczaj tych dwóch alternatyw jako dwóch rzeczywistych osób.

## 📊 Zadanie C – kohorta, rozpoznania i zgony

Dwie niezależne, fikcyjne grupy P i Q po 200 jednostek obserwowano od wspólnej daty przez jednakowy czas, mówiąc w tym modelu o pełnej obserwacji wszystkich.

| Grupa | Rozpoznania | Zgony z badanego powodu |
|---|---:|---:|
| P | 30 | 8 |
| Q | 15 | 8 |

Oblicz udział rozpoznań i udział zgonów w każdej kohorcie. Wyjaśnij, co oznacza większa liczba rozpoznań przy identycznym udziale zgonów. Nie uznawaj automatycznie 15 dodatkowych rozpoznań za udowodnione nadrozpoznania. Wymień przynajmniej dwie informacje, których potrzebowałby rzeczywisty badacz, zanim wyciągnąłby taki wniosek.

## 💬 Zadanie D – komunikacja i ograniczenia

Popraw trzy zdania fikcyjnego sprawozdania: „Dodatni wynik oznacza chorobę”; „Oceny oczekujące są fałszywie dodatnie”; „Każda potwierdzona bezobjawowa choroba jest nadrozpoznaniem”. Wyjaśnij też, dlaczego nie wolno wstrzymywać pilnej oceny objawowej w oczekiwaniu na przesiew. Celem jest odpowiedzialna komunikacja, nie wybór ścieżki diagnostycznej konkretnej osoby.

## 📚 Źródła do przygotowania

- NLST Research Team, [Reduced Lung-Cancer Mortality with Low-Dose Computed Tomographic Screening](https://www.nejm.org/doi/10.1056/NEJMoa1102873), 2011, badanie randomizowane.
- de Koning HJ i wsp., [Reduced Lung-Cancer Mortality with Volume CT Screening in a Randomized Trial](https://www.nejm.org/doi/full/10.1056/NEJMoa1911793), 2020, NELSON, badanie randomizowane.
- NCI, [What Cancer Screening Statistics Really Tell Us](https://www.cancer.gov/about-cancer/screening/research/what-screening-statistics-mean), angielski, objaśnienie błędów w interpretacji.
- NCI, [Lung Cancer Screening (PDQ)](https://www.cancer.gov/types/lung/hp/lung-screening-pdq), angielski, szkody i korzyści.
- NCI, [National Lung Screening Trial: Questions and Answers](https://www.cancer.gov/types/lung/research/nlst-qa), różnica fałszywego dodatniego wyniku i nadrozpoznania, populacyjne punkty końcowe.
- Nienke de Glas MD PhD, [Screening Bias Explained](https://www.youtube.com/watch?v=BtvWMRUALeg), 03.04.2021, angielski, Holandia, materiał społecznościowy o błędach epidemiologicznych.
- VJOncology, prof. John Field (University of Liverpool), [Lung cancer screening: NELSON and NLST](https://www.youtube.com/watch?v=59r7qSQo9kE), 25.03.2021, angielski, Wielka Brytania, rozmowa konferencyjna o badaniach.
- Narodowy Instytut Onkologii, [Rak płuca (NDRP) – ścieżka leczenia](https://nio.gov.pl/twoja-droga/nowotwory/rak-pluca-ndrp), polski, instytucjonalny materiał o odrębności diagnostyki i potwierdzania rozpoznania; nie jest instrukcją kwalifikacji w tym zadaniu.

Źródła i opisy filmów sprawdzono 25.12.2026. Nagrania nie zostały odtworzone. Innych regionów nie dodano bez konkretnych potwierdzonych zasobów. Praca nie wymaga oglądania filmu, ujawniania danych zdrowotnych ani kontaktu z pacjentami. Oddaj odpowiedzi A–D. Maksymalnie 8 punktów; odrębny klucz przeznaczony jest dla prowadzącego.
