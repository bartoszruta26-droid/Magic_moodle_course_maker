# 11.6. Sztuczna inteligencja w diagnostyce endokrynologicznej

Materiał edukacyjny do recenzji endokrynologa, specjalisty statystyki medycznej i próbnego importu Moodle. Wszystkie dane są syntetyczne; nie uruchamiamy modelu klinicznego, nie analizujemy prawdziwych obrazów ani dokumentacji pacjentów. Nie podejmujemy decyzji diagnostycznych i terapeutycznych na podstawie ćwiczeń.

## 1. Cele i przygotowanie

Uczestnik odróżnia klasyfikację, predykcję i wspomaganie interpretacji od rozpoznania choroby. Potrafi ocenić jakość danych, obliczyć czułość i swoistość, wyjaśnić wpływ częstości choroby na wartości predykcyjne, rozpoznać niedostateczną kalibrację i ograniczenia przenoszenia modelu do innej populacji. Przygotuj kalkulator, karty fikcyjnych raportów, arkusz macierzy pomyłek i checklisty STARD-AI i TRIPOD+AI. [1,2] To wytyczne raportowania badań, nie certyfikaty skuteczności narzędzia.

## 2. Przykładowe zastosowania

| Obszar | Potencjalna rola systemu | Weryfikacja niezależna |
|---|---|---|
| Wyniki hormonalne | Flaga niespójnych jednostek i braków | Metoda oznaczenia, zakres lokalny, pora, leki, kontekst |
| Klasyfikacja ryzyka | Ocena prawdopodobieństwa z wielu zmiennych | Populacja docelowa, punkt końcowy, kalibracja |
| USG tarczycy | Wspomaganie zaznaczania obszarów obrazu | Pełne badanie i opis odpowiednio uprawnionego lekarza |
| TK/MRI | Porządkowanie danych, pomiary wspomagane | Protokół, rozdzielczość, artefakty, ocena radiologa |
| Predykcja powikłań | Szacowanie ryzyka w określonym horyzoncie | Definicja zdarzenia, obserwacja, walidacja |
| System językowy | Streszczenie fikcyjnego raportu | Sprawdzenie każdego faktu ze źródłem |

Przy badaniu hormonalnym szczególnie istotna jest porównywalność metod i jednostek. Model uczony na oznaczeniach z jednego laboratorium może nie działać poprawnie w innym. Wynik algorytmu nie zastępuje oceny lekarskiej. WHO akcentuje nadzór człowieka, bezpieczeństwo, przejrzystość i sprawiedliwość. [3]

## 3. Pracownia A — macierz pomyłek (30 minut)

W fikcyjnym zbiorze A 1000 raportów, stan docelowy potwierdzono dla 100. Model zaznaczył 80 z nich; spośród 900 pozostałych zaznaczył błędnie 90. Nie są to rzeczywiste dane o chorobie endokrynologicznej ani parametry istniejącego urządzenia.

| Wynik | Stan docelowy obecny | Stan docelowy nieobecny |
|---|---:|---:|
| Dodatni | 80 | 90 |
| Ujemny | 20 | 810 |

- Czułość: 80/(80+20) = 80%.
- Swoistość: 810/(810+90) = 90%.
- PPV: 80/(80+90) = 47,06%.
- NPV: 810/(810+20) = 97,59%.

W zbiorze B 1000 raportów i częstość stanu 2%, załóżmy tę samą czułość i swoistość wyłącznie dla zadania matematycznego. Mamy 16 prawdziwie dodatnich, 4 fałszywie ujemne, 98 fałszywie dodatnich i 882 prawdziwie ujemne. PPV = 16/114 = 14,04%; NPV = 882/886 = 99,55%. Czułość i swoistość w realnym badaniu mogą również zmieniać się zależnie od populacji i spektrum choroby. Niższa PPV nie jest błędem rachunku, lecz skutkiem przyjętych założeń. Wynik dodatni nie przesądza o rozpoznaniu, a ujemny nie wyklucza choroby.

## 4. Pracownia B — kalibracja i przenoszenie modelu (25 minut)

Model predykcji fikcyjnego zdarzenia w ciągu roku przypisuje 50 raportom ryzyko 20%. Zdarzenie wystąpiło u 15 osób, czyli 30%. Oczekiwana liczba wynosi 10, obserwowana 15, różnica 5 zdarzeń, a różnica odsetka +10 punktów procentowych. W tej grupie model zaniża ryzyko. Nie wyciągaj z jednej grupy wniosku o całym modelu: potrzebne są większe zbiory, krzywa kalibracji i oszacowanie niepewności. Sama miara zdolności rozróżniania (np. AUROC) nie zastępuje oceny zgodności ryzyka przewidywanego z obserwowanym.

Przykład rozdzielenia zbiorów: raporty jednej osoby nie mogą trafiać jednocześnie do zbioru treningowego i niezależnego testowego w sposób powodujący przeciek informacji. Dane z innej placówki i okresu pozwalają badać przenośność. Raportowanie obejmuje wersję modelu, definicję punktu końcowego, kryteria włączenia, braki danych i metodę oceny. [1,2,4]

## 5. Pracownia C — stronniczość i kontrola obrazu (25 minut)

W fikcyjnej grupie A model przeoczył 6 z 60 raportów z obecnym stanem docelowym, w grupie B 8 z 20. Czułość odpowiednio 54/60 = 90% i 12/20 = 60%. Różnica 30 punktów procentowych wymaga zbadania, ale liczby są małe, a różnica może zależeć od składu populacji, jakości danych i innych czynników. Nie ustalaj progów indywidualnych wyłącznie na podstawie przynależności do grupy.

Karta jakości syntetycznego opisu USG: brak wersji aparatu, nieznana skala, częściowo obcięty opis i ocena AI bez uzasadnienia. Zadanie: wskazać luki i poprosić o pełny raport. Wyjaśnialność modelu (np. mapa wskazywanego obszaru) może pomóc prześledzić uwagę algorytmu, ale nie potwierdza poprawności diagnozy. Nie analizujemy faktycznych obrazów.

## 6. Sześć przypadków

| Fikcyjna sytuacja | Właściwa odpowiedź |
|---|---|
| Model myli nmol/l z inną jednostką | Zablokuj wykorzystanie wyniku, zweryfikuj źródło i jednostki. |
| Algorytm pomija porę pobrania hormonu | Uzupełnij metadane; nie interpretuj wyniku bez kontekstu. |
| Model oceniony wyłącznie przez twórców na danych treningowych | Wymagaj niezależnego testu i oceny populacji. |
| System wskazuje zmianę obrazową bez raportu radiologa | Nie uznawaj flagi za diagnozę; konieczna ocena specjalistyczna. |
| Program językowy dopisuje nieistniejącą wartość | Porównaj z oryginałem, oznacz błąd, nie przekazuj niezweryfikowanego raportu. |
| Osoba zgłasza nagłe ciężkie objawy, model daje niski wynik | Priorytet oceny klinicznej i pilnej pomocy, nie wyniku AI. |

## 7. Karta audytu i ocena

Zapis: cel systemu, wersja, dane wejściowe, typ błędu, populacja docelowa, niezależny wynik, ograniczenia, osoba odpowiedzialna, sposób zgłoszenia nieprawidłowości. Dane pacjentów nie trafiają do niezatwierdzonych systemów. Zasady GMLP opisują potrzebę kontroli jakości przez cały cykl życia urządzenia, z uwzględnieniem interakcji człowieka z modelem. [4] Pięć kryteriów po 0–2: poprawne obliczenia, jakość danych, ocena generalizacji, świadomość stronniczości, granice zastosowania. Próg dydaktyczny 8/10; decyzja kliniczna bez nadzoru wymaga ponownego omówienia. Nie oznacza kwalifikacji do wdrażania urządzenia medycznego.

## 8. Źródła

1. STARD-AI Group. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. Nat Med. 2025. [Publikacja](https://www.nature.com/articles/s41591-025-03953-8).
2. Collins GS i wsp. TRIPOD+AI statement. BMJ. 2024;385:e078378. [Publikacja](https://www.bmj.com/content/385/bmj-2023-078378).
3. WHO. Ethics and governance of artificial intelligence for health. 2021. [Wytyczne](https://www.who.int/publications/i/item/9789240029200).
4. FDA/IMDRF. Good Machine Learning Practice for Medical Device Development: Guiding Principles. 2025. [FDA](https://www.fda.gov/medical-devices/software-medical-device-samd/good-machine-learning-practice-medical-device-development-guiding-principles).
