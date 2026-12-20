# Moduł 10. Wspólny spadek ciśnienia a podział przepływu

**Cel:** W papierowym modelu dwóch równoległych rur obliczysz przepływ każdej gałęzi i odróżnisz wspólny spadek ciśnienia od równego podziału przepływu.

Uzupełnienie [modułu 10](../course.md) i [lekcji o dwóch rurach w szeregu](modul-10-lekcja-spadki-cisnienia-w-dwoch-rurach.md). Nie budujemy układu ciśnieniowego; wystarczą litery, strzałki i kartka.

## Teoria

Narysuj dwa węzły: wejście i wyjście. Połącz je dwiema rurami. Obie mają te same ciśnienia na końcach, więc **spadek ciśnienia Δp jest w obu taki sam**. W liniowym modelu ustalonego przepływu Q = Δp/R. Przy różnych oporach R gałęzie mają różne przepływy. Jeśli w węźle nic się nie gromadzi, oba przepływy sumują się do całkowitego.

W układzie szeregowym role są inne: przez obie rury płynie tyle samo, a dodajemy spadki ciśnienia. Pytanie „co jest wspólne?” zależy zatem od połączenia, nie od liczby rur.

## Przykład rozwiązany

Rury A i B mają opory odpowiednio 2 i 6 jednostek, a wspólny spadek ciśnienia to 12 jednostek. A przenosi **12/2 = 6**, B **12/6 = 2**, razem **8** jednostek przepływu. Udziały to 75% i 25%, choć oba spadki ciśnienia wynoszą 12.

## Zrób samodzielnie

W drugim modelu C ma opór 3, a D opór 12. Spadek ciśnienia między wspólnymi węzłami wynosi 24.

1. Oblicz przepływy C i D, ich sumę oraz udział C.
2. Jeśli usuniemy D, ale źródło utrzyma ten sam spadek ciśnienia między węzłami, co stanie się z przepływem C i z całkowitym przepływem?
3. Czy w punkcie 2 możesz zastosować poprzednią odpowiedź bez żadnych zmian, jeśli źródło zamiast spadku ciśnienia utrzymuje stały **całkowity przepływ 10**? Ustal nowy spadek w tym modelu.

## Odpowiedź i uzasadnienie

1. C: **8**, D: **2**; razem **10**. Udział C to **8/10 = 80%**.
2. C nadal przewodzi **8**, bo jego opór i spadek są takie same. Spada jedynie przepływ całkowity: z **10 do 8**.
3. **Nie.** Po usunięciu D całe **10** przepływa przez C. Aby uzyskać 10 przy oporze 3, potrzeba spadku **30** zamiast 24. Warunek o źródle zmienia odpowiedź. To model fizyczny, a nie opis indywidualnego krążenia.

**Źródło:** [Jiří Dostál, Hydronic network control, sekcja o szeregowym i równoległym połączeniu oporów hydraulicznych](https://wiki.control.fel.cvut.cz/mediawiki/images/f/f3/Diz_2023_dostal_jiri.pdf#page=171).
