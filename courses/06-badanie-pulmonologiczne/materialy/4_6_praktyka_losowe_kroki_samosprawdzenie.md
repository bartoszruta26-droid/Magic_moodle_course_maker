# ✅ 4.6 — samotest nieoceniany
Wyłącznie model papierowy z [pracowni](4_6_praktyka_losowe_kroki.md).

1. LR po dwóch krokach: położenie? **0** — kolejność daje powrót do startu.
2. LR: droga? **2** — obie długości dodajemy bez znaku.
3. Ile historii trzykrokowych? **8** — każdy krok daje dwa przedłużenia niezależnej historii.
4. Ile historii kończy się w −1 po trzech krokach? **3** — LLR,LRL,RLL.
5. Średni kwadrat x po trzech niezależnych krokach? **3** — (9+6+9)/8.
6. Czy średnia x=0 oznacza brak rozrzutu? **Nie** — skrajne pozycje znoszą się ze względu na znak.
7. Ile historii czterokrokowych kończy się w 0? **6** — dwie litery L i dwie R.
8. W B powtarzającym pierwszy kierunek: średni x²? **16** — obie skrajne pozycje ±4.
9. W C naprzemiennym: średnia droga? **4** — mimo x=0 wszystkie kroki wykonane.
10. Czy w grze A można w trzy kroki dotknąć +2? **Tak** — RRL i RRR.
11. Ile historii B* kończy się na zatrzymującym brzegu +2? **2** — ostatnia zaplanowana litera nie zmienia pozycji.
12. Czy ten sam rozkład końców dowodzi tej samej historii? **Nie** — wariant startów rozproszonych i wariant spaceru mają te same zakończenia.

Źródła pojęć: [OpenStax §12.7](https://openstax.org/books/college-physics-2e/pages/12-7-molecular-transport-phenomena-diffusion-osmosis-and-related-processes) oraz [NPTEL, 2022](https://www.youtube.com/watch?v=KU3AO20cnZw), publiczne metadane, bez odtwarzania lub kopiowania.
