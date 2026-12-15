# 4.12. Przedział odniesienia a granica raportowania

**Cel:** nie mylić tego, co zapisano o samym wyniku, z zakresem podanym do porównania. Wszystkie dane dotyczą fikcyjnego analitu X i umownej jednostki U/L. Nie są progami klinicznymi.

| Raport | Zapis wyniku | Przedział referencyjny w tym raporcie |
| --- | --- | --- |
| A | 7 U/L | 5–10 U/L |
| B | <8 U/L | 5–10 U/L |
| C | <4 U/L | brak informacji |

**Zadanie:** opisz, czy na podstawie samego zapisu można umieścić wynik względem podanego przedziału. Nie podstawiaj liczby granicznej zamiast znaku nierówności i nie przenoś zakresu z jednego raportu do innego.

**Klucz:**
- **A:** 7 mieści się w podanym przedziale. To porównanie liczb, nie rozpoznanie.
- **B:** „<8” nie wyznacza pojedynczej wartości. W ramach ćwiczenia dopuszcza zarówno wartość poniżej 5, jak i wartość od 5 do poniżej 8. Nie da się rozstrzygnąć, czy wynik mieści się w przedziale.
- **C:** „<4” ogranicza możliwe wartości, ale w tym raporcie nie podano przedziału. Nie podstawiaj przedziału A lub B. W rzeczywistej dokumentacji słowny opis granicy i właściwy przedział potwierdza laboratorium lub uprawniona osoba przed dalszą interpretacją.

**Ocena (3 punkty):** po 1 punkcie za zachowanie operatora lub liczby oraz poprawny wniosek w każdym wierszu.

**Źródło techniczne:** [HL7 FHIR R4: Observation.referenceRange](https://hl7.org/fhir/R4/observation-definitions.html#Observation.referenceRange) oraz [Quantity](https://hl7.org/fhir/R4/datatypes.html#Quantity). Przedział i komparator wartości pełnią odrębne role. Z samego znaku „<” nie ustalamy przyczyny sposobu raportowania ani właściwości metody.
