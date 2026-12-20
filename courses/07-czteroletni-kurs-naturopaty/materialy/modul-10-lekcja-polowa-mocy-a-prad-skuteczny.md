# Moduł 10. Połowa mocy nie oznacza połowy prądu

**Cel:** w modelu szeregowym RLC obliczyć, jaki prąd skuteczny odpowiada połowie maksymalnej mocy w oporniku.

## Teoria

W idealizowanym szeregowym obwodzie RLC opornik R rozprasza średnią moc **P = Iₛₖ²R**. Zakładamy sinusoidalne źródło o stałym napięciu skutecznym, stały R oraz idealną cewkę i kondensator. W rezonansie reaktancje cewki i kondensatora znoszą się w impedancji całego obwodu, więc wartość skuteczna prądu osiąga maksimum. Po odejściu od rezonansu prąd maleje. Ponieważ w równaniu mocy jest **kwadrat** prądu, spadek do połowy mocy oznacza prąd równy **1/√2**, czyli około **70,7%**, prądu w rezonansie. Połowa prądu daje jedną czwartą mocy.

## Przykład rozwiązany

W fikcyjnym modelu R = 6 Ω, a w rezonansie prąd skuteczny wynosi 2 A. Opornik rozprasza średnio **2² × 6 = 24 W**. Przy prądzie **1 A** moc to **6 W**, czyli jedna czwarta. Żeby uzyskać połowę, **12 W**, potrzeba **√(12/6) = √2 A**, około 1,41 A.

Można to narysować na papierze: jeśli bok kwadratu oznacza prąd, jego pole oznacza I². Skrócenie boku o połowę daje cztery razy mniejsze pole.

## Zadanie samodzielne

W drugim modelu R = 4 Ω, a prąd skuteczny w rezonansie to 3 A.

1. Oblicz średnią moc w rezonansie.
2. Jaki prąd i jaka moc odpowiadają połowie mocy rezonansowej?
3. Oblicz moc przy połowie prądu rezonansowego. W jednym zdaniu wyjaśnij różnicę między wynikami 2 i 3.

### Odpowiedź i uzasadnienie

1. **36 W**, bo 3² × 4 = 36.
2. **18 W** i **3/√2 A**, czyli około **2,12 A**.
3. **9 W**, bo 1,5² × 4 = 9. Przy niezmiennym R moc jest proporcjonalna do kwadratu prądu, nie do prądu.

Model służy wyłącznie do nauki fizyki na papierze. Nie opisuje ustawień ani bezpieczeństwa urządzeń używanych na człowieku.

**Źródło:** [OpenStax, University Physics, §15.5: rezonans w obwodzie prądu przemiennego](https://openstax.org/books/university-physics-volume-2/pages/15-5-resonance-in-an-ac-circuit).
