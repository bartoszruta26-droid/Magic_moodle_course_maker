# Zadanie 107. Mała ikona i równoważny przycisk

**Cel:** rozpoznać, kiedy mały cel wskaźnika może korzystać z wyjątku dla równoważnej kontrolki. **Maksimum: 8 pkt.**

W WCAG 2.2 **2.5.8 (AA)** cel obsługiwany wskaźnikiem ma co do zasady minimum **24 × 24 piksele CSS**. Wyjątek „Equivalent” dotyczy sytuacji, gdy tę samą funkcję da się wykonać inną kontrolką **na tej samej stronie**, która spełnia to kryterium. Podobny napis, opcja na innej stronie lub sama obsługa klawiaturą nie potwierdzają tego wyjątku.

**Przykład rozwiązany:** mała ikonka i przycisk 32 × 30 px CSS na tej samej stronie pobierają ten sam plik. Jeśli większy przycisk spełnia kryterium, jest równoważną kontrolką dla tej czynności. To ocena rozmiaru celu, nie całej dostępności strony.

## Zadanie

W trzech niezależnych makietach kursu mała ikonka ma cel 16 × 16 px CSS. Przyjmij, że nie spełnia wyjątku odstępu ani innych wyjątków. Na każdą makietę oceń jedynie, czy wskazana alternatywa pozwala zastosować wyjątek równoważnej kontrolki, i uzasadnij.

1. Obok ikonki „Pobierz kartę” znajduje się przycisk 30 × 26 px CSS, który pobiera dokładnie ten sam plik na tej samej stronie. (2 pkt)
2. Przycisk do pobrania tego samego pliku ma 32 × 32 px CSS, ale pojawia się dopiero po przejściu na odrębną stronę „Materiały”. (2 pkt)
3. Przycisk 28 × 28 px CSS jest obok ikonki. Przycisk wyświetla podgląd, ikonka pobiera plik. (2 pkt)
4. Zaproponuj jedną poprawkę w makiecie 3, z podaniem czynności i rozmiaru celu. (2 pkt)

[Źródło: W3C, WCAG 2.2, 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
