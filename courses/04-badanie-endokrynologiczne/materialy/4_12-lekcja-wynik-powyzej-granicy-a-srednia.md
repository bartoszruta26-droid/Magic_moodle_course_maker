# 4.12. „Powyżej 120” nie pozwala wpisać 120 jako pomiaru

**Cel:** oblicz dolną granicę średniej, gdy karta zawiera jawny wynik większy od ustalonej granicy raportowania.

## Teoria

Zakres roboczy opisuje, gdzie procedura daje wyniki o odpowiednich właściwościach. W ćwiczeniu pracownia zapisuje wynik powyżej umownej górnej granicy jako `>120`. Znak `>` podaje granicę, nie wartość dokładną. Jeżeli pozostałe dwa wyniki są liczbami, można ograniczyć średnią od dołu; bez dodatkowych informacji nie można ustalić jej dokładnej wartości ani skończonej granicy od góry. Ćwiczenie zakłada, że oznaczenie nierówności zapisano prawidłowo. Nie każda awaria lub sygnał spoza zakresu uzasadnia zapis `>`.

## Przykład rozwiązany

Fikcyjna seria A: 80, 100, `>120` jednostek. Suma liczb jest większa niż 300, więc średnia **jest większa niż 100**. Nie wynosi dokładnie 100. Gdy porównywana seria ma 90, 100 i 110, jej średnia jest dokładnie 100; w tym modelu średnia A jest wyższa, ale różnica nie jest ustalona.

## Ćwiczenie samodzielne

Seria C: 70, 90, `>110`. Seria D: 80, 100, 105. Oblicz dolną granicę średniej C i dokładną średnią D. Czy można wskazać, która seria ma wyższą średnią? Pokaż dwie przykładowe wartości brakującej liczby C zgodne z zapisem `>110`, dla których odpowiedź jest różna.

## Odpowiedź i uzasadnienie

C ma średnią **większą niż 90**, D ma średnią **95**. Nie znamy kolejności: gdy trzecia wartość C wynosi 113, średnia to 91; przy 140 wynosi 100. Obie hipotetyczne wartości pasują do nierówności, ale żadna nie zastępuje odczytu. Zapisz granicę i nie dopisuj ani pomiaru, ani interpretacji dla pacjenta. To papierowe liczby, bez oznaczeń laboratoryjnych albo progów klinicznych.

Źródło pojęcia zakresu roboczego: [Eurachem, *The Fitness for Purpose of Analytical Methods*, wyd. 3, część „Working range”](https://www.eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf#page=44).
