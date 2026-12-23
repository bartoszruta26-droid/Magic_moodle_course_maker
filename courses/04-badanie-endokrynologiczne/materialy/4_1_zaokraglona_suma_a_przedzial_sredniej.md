# 4.1. Zaokrąglona suma zawęża średnią, ale jej nie odtwarza

**Cel:** Z połączonych informacji o wyświetlonych odczytach i zaokrąglonej sumie ustalisz możliwy zakres średniej.

## Teoria

Suma policzona z dwóch pierwotnych odczytów i dopiero potem zaokrąglona jest inną informacją niż dodanie dwóch liczb już widocznych na ekranie. Każdy z tych odczytów ogranicza możliwe wartości źródłowe. Nałóż na siebie dopuszczalne sumy z obu wierszy i wartości zgodne z zapisem sumy; dopiero wspólne wartości podziel przez dwa. W tej makiecie źródło zapisuje setne, a przy zaokrągleniu do dziesiątych dokładne połowy kieruje do parzystej cyfry dziesiątych.

## Przykład rozwiązany

Ekran pokazuje 2,0 i 2,1. Pierwsza wartość źródłowa może wynosić od 1,95 do 2,05, druga od 2,06 do 2,14. Z samych wierszy suma mieści się w 4,01–4,19. Niezależnie wyświetlona suma źródłowa to 4,2, co dopuszcza 4,15–4,25. Wspólny zakres sumy to **4,15–4,19**, więc średnia źródłowa mieści się w **2,075–2,095**. Nie wynosi z definicji 4,2/2.

## Ćwiczenie samodzielne

Dwa fikcyjne odczyty są wyświetlone jako 6,2 i 6,3. System najpierw zsumował dwie wartości źródłowe, a potem wyświetlił 12,5. Podaj zakres sumy z dwóch wierszy, zakres zgodny z polem sumy i odpowiedni końcowy zakres średniej. Czy z tych informacji wynika, że średnia jest większa niż 6,25? Co by się zmieniło, gdyby potraktowano pole sumy jako dokładne 12,50?

## Odpowiedź i uzasadnienie

Z wierszy: 6,15–6,25 oraz 6,26–6,34, stąd suma **12,41–12,59**. Z pola sumy: **12,46–12,54**, bo dokładne połowy 12,45 i 12,55 zaokrąglają się do parzystych sąsiadów. Wspólny zakres daje średnią **6,23–6,27**. Przekroczenie 6,25 nie jest pewne: pary (6,20; 6,26) i (6,20; 6,34) ilustrują oba krańce. Gdyby suma była dokładnie 12,50, średnia rzeczywiście wyniosłaby 6,25; wyświetlenie 12,5 nie wystarcza do takiego wniosku.

Źródła: [NIST GLP 9, zasady zaokrągleń](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.6969-2018.pdf#page=22) oraz [NIST DLMF §3.1, arytmetyka przedziałowa](https://dlmf.nist.gov/3.1.ii). Dane są fikcyjne; granice pochodzą z zapisu liczb, nie z niepewności pomiaru ani progu klinicznego.
