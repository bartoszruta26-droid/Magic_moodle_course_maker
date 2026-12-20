# 5.6. Powietrze w obszarze obliczeń to nie to samo co element stołu

**Cel:** policzyć, jak poszerzenie obszaru obliczeń o powietrze albo element o niezerowym osłabieniu wpływa na średnicę równoważną wodzie w fikcyjnym przekroju TK.

## Teoria

W poprzedniej lekcji obliczaliśmy średnicę równoważną wodzie D𝑤 z pola obszaru i średniej liczby CT. To samo można wykonać, sumując wkład rozłącznych fragmentów: **A𝑤 = Σ Aᵢ·(1 + HUᵢ/1000)**, gdy HUᵢ to średnia liczba CT w i-tym fragmencie. Następnie **D𝑤 = 2√(A𝑤/π)**. W idealnym modelu powietrze o −1000 HU daje mnożnik 0, więc jego dodatkowe pole nie zmienia sumy. W rzeczywistym obrazie wkład otaczającego powietrza jest zwykle bliski zeru, a nie z definicji idealnie zerowy. Element stołu może wnieść dodatni wkład. AAPM zaleca wykluczyć elementy spoza ciała, takie jak stół, gdy interesuje nas parametr dotyczący osoby.

## Rozwiązany przykład

W fikcyjnym obrazie fantom ma **64π cm²** i 0 HU. Sam fantom daje A𝑤 = 64π cm² i D𝑤 = **16 cm**. Dołączenie **36π cm²** idealnego powietrza nic nie zmienia. Jeśli omyłkowo dołączymy jeszcze fragment podpory **20π cm²** o średniej −150 HU, doda on **17π cm²** pola równoważnego wodzie. Suma wzrośnie do **81π cm²**, a D𝑤 do **18 cm**. Fantom się nie zmienił; do obliczeń weszła podpora.

## Zadanie samodzielne

Drugi syntetyczny fantom ma **49π cm²** i 0 HU. Wokół niego jest **100π cm²** idealnego powietrza. Obok znajduje się odrębny element testowy **15π cm²**, również o 0 HU. Oblicz D𝑤 dla samego fantomu, dla fantomu z powietrzem i dla wszystkich trzech obszarów. Czy większa wartość w trzecim zapisie dowodzi, że fizycznie zmienił się fantom? Czy z tego rachunku otrzymujemy dawkę?

### Odpowiedź i uzasadnienie

- Sam fantom: **A𝑤 = 49π cm²; D𝑤 = 14 cm**.
- Z idealnym powietrzem: dalej **14 cm**, bo jego wkład wynosi zero.
- Po dołączeniu elementu: **A𝑤 = 64π cm²; D𝑤 = 16 cm**. Zmieniło się pole brane do obliczenia, nie rozmiar fantomu.
- **Nie otrzymujemy dawki ani jej indywidualnej oceny.** Gdy obrys lub zakres pomiaru jest niejasny, nie należy przypisywać tej różnicy zmianie obiektu bez sprawdzenia danych źródłowych przez uprawnioną osobę.

[Źródło: AAPM Report 220, równania 3–4 i uwagi o obszarze pomiaru](https://www.aapm.org/pubs/reports/RPT_220.pdf#page=8). Dane fikcyjne, bez obrazów osób.
