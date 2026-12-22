# Moduł 34. Dlaczego wspólny błąd może zniknąć w różnicy?

**Cel:** rozpoznasz wspólny składnik dwóch pomiarów i obliczysz niepewność ich różnicy w prostym modelu z tym samym przesunięciem.

## Teoria

Jeżeli oba odczyty mogą zawierać dokładnie to samo przesunięcie, np. ten sam błąd zera w jednej sesji, przy odejmowaniu wspólny składnik się znosi: (B + przesunięcie) − (A + przesunięcie) = B − A. Nie znika z pojedynczych odczytów i nie znoszą się niezależne składniki. To przypadek dodatniej korelacji między wynikami. Nie zakładamy go tylko dlatego, że oba pomiary wykonano tym samym przyrządem; trzeba wiedzieć, czy składnik jest wspólny i czy działa identycznie.

## Rozwiązany przykład

W fikcyjnej karcie pomiaru A ma 8,0 g, a B 8,6 g. Gdy do obu odczytów dodamy to samo przesunięcie +0,7 g, dostaniemy 8,7 g i 9,3 g, a różnica nadal wynosi 0,6 g. W budżecie szkoleniowym każdy odczyt ma wspólny składnik standardowy 0,4 g oraz niezależny składnik 0,3 g. Pojedynczy odczyt ma niepewność √(0,4² + 0,3²) = 0,5 g. Różnica ma niepewność √(0,3² + 0,3²) ≈ 0,424 g, bo wspólny składnik występuje z przeciwnymi znakami.

## Samodzielna praktyka

Dwa fikcyjne odczyty mają ten sam budżet co wyżej, a ich różnica to 0,9 g. W warsztacie umówiono próg równy dwóm niepewnościom standardowym różnicy. Porównaj wniosek w modelu wspólnego przesunięcia z błędnym założeniem, że oba pełne budżety 0,5 g są niezależne. Co zapiszesz, jeśli nie masz dowodu, że składnik 0,4 g był w obu odczytach wspólny?

## Odpowiedź i uzasadnienie

W modelu wspólnego przesunięcia próg to około 2 × 0,424 = 0,849 g; różnica 0,9 g go przekracza. Po potraktowaniu obu pełnych budżetów jako niezależnych próg wyniósłby około 2 × √(0,5² + 0,5²) = 1,414 g i różnica zmieściłaby się w nim. Przy braku dowodu wspólności raportujemy wynik warunkowy i nie wybieramy modelu tylko dlatego, że daje oczekiwany wniosek.

Źródło: [JCGM VIM 2.47, uwaga 2 o korelacji i niepewności różnicy](https://jcgm.bipm.org/vim/en/2.47.html). Wartości są fikcyjne, nie są normą laboratoryjną.
