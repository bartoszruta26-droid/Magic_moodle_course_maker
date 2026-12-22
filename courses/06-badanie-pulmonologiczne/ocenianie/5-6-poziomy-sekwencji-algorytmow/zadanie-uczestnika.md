# 5.6. Liczebność elementów na dwóch poziomach DICOM (8 pkt)

**Cel:** Zbuduj regułę, która oddzielnie ocenia wymaganą charakterystykę i opcjonalną listę opisów algorytmów.

## Teoria
W wieloenergetycznym CT sekwencja charakterystyki (0018,9364) ma jeden element, jeśli występuje. Dla ramki VMI jest wymagana. W niej można umieścić opcjonalną sekwencję algorytmów pochodzenia (0022,1612), z jednym lub więcej elementami, jeśli ją podano. Dwa poziomy nie współdzielą limitu.

## Przykład rozwiązany
Pojedyncza charakterystyka ramki VMI wskazuje energię 66 keV i zawiera dwa wpisy algorytmów. Liczymy 1 element poziomu zewnętrznego oraz 2 na poziomie wewnętrznym. To zgodne z omawianą regułą, ale nie mówi, ile obrazów użyto do utworzenia wyniku.

## Zadanie
Pracujesz na kompletnej fikcyjnej liście **tych konkretnych pól** dla czterech ramek Enhanced CT, nie na pełnych obrazach. We wszystkich pokazanych charakterystykach pole energii zawiera 76 keV.

| Ramka | Frame Type, pozycja 5 | Liczba charakterystyk | Liczby wpisów algorytmów w kolejnych charakterystykach |
|---|---|---:|---|
| A | VMI | 1 | 4 |
| B | VMI | 2 | po jednym w każdej |
| C | VMI | 0 | nie dotyczy |
| D | VMI | 1 | brak opcjonalnej sekwencji |

1. Oceń A i B i wskaż poziom, którego dotyczy ewentualne naruszenie.
2. Oceń C i D. Rozróżnij brak wymaganej sekwencji od braku opcjonalnej.
3. Zapisz dwie krótkie reguły walidacji, które nie liczą elementów różnych poziomów razem.
4. Oceń zdanie: „A opisuje cztery obrazy wejściowe, a po zaliczeniu tego testu ramka nadaje się do rozpoznania”.

Źródło: [DICOM PS3.3, C.8.15.3.12](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.12.html).
