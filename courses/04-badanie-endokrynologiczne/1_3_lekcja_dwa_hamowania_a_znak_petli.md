# 1.3. Hamowanie hamulca to nie to samo co hamowanie końcowego sygnału

**Cel:** prześledzisz znaki wpływów w uproszczonym schemacie regulacji i odróżnisz efekt na pojedynczej ścieżce od znaku całej pętli.

## Teoria

W modelu strzałka „+” oznacza, że niewielki wzrost sygnału wejściowego zwiększa następną wielkość, a „−”, że ją zmniejsza, o ile inne warunki pozostają stałe. Jeżeli A hamuje B, a B hamuje C, wzrost A zmniejsza B. Słabsze B mniej hamuje C, więc C rośnie. To wypadkowy znak **tej ścieżki**, nie jeszcze znak sprzężenia zwrotnego. O pętli można mówić dopiero wtedy, gdy wpływ wraca do jej początku.

## Przykład rozwiązany

Na papierowym schemacie A hamuje B, a B hamuje C. Zwiększenie A zmniejsza B i zwiększa C: dwa znaki ujemne składają się na wpływ dodatni wzdłuż tej drogi. Jeżeli następnie C hamuje A, powrót przez pełną pętlę przeciwdziała początkowej zmianie A. Liczenie samych słów „hamuje” bez sprawdzenia, dokąd prowadzą strzałki, może więc dać zły wniosek.

## Zadanie samodzielne

W fikcyjnym modelu X pobudza Y, Y hamuje Z, a Z hamuje X. Rozpatrz małe zwiększenie X i przejdź po strzałkach jeden raz.

1. Co stanie się najpierw z Y, a następnie z Z?
2. Czy wpływ wracający z Z na X przeciwdziała początkowemu wzrostowi, czy go wzmacnia?
3. Co można powiedzieć o sprzężeniu, jeśli odłączysz strzałkę Z–X, pozostawiając pozostałe?

## Odpowiedź i uzasadnienie

Y rośnie, Z maleje. Mniejsze Z słabiej hamuje X, więc wpływ wracający w tej pętli **wzmacnia** początkowy wzrost. Po odłączeniu strzałki Z–X nadal jest ścieżka X → Y → Z, ale nie ma opisanej pętli. Wniosek dotyczy znaków w modelu, nie siły ani szybkości odpowiedzi. Sam znak nie pozwala obliczyć przebiegu czasowego, przewidzieć wyniku badania ani postawić rozpoznania.

Źródło kontekstu: [OpenStax, Anatomy and Physiology 2e — regulacja wydzielania hormonów](https://openstax.org/books/anatomy-and-physiology-2e/pages/17-2-hormones).
