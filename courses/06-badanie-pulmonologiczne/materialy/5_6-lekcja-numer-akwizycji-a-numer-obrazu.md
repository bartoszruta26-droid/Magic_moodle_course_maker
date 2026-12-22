# 5.6. Numer akwizycji nie jest numerem pojedynczego obrazu

**Cel:** odróżnij grupę obrazów powstałych z jednego zebrania danych od numeracji prezentowanej na poziomie obrazu.

## Teoria

W module CT Image standard DICOM opisuje `Acquisition Number` (0020,0012) jako numer zebrania danych, w wyniku którego powstał obraz. Kilka obrazów może odwoływać się do jednej akwizycji. `Instance Number` (0020,0013) identyfikuje obraz w opisie, ale nie jest jego globalnym `SOP Instance UID`. Sam numer obrazu nie podaje chwili akwizycji ani położenia przekroju. Jeżeli katalog obejmuje różne serie, nie łącz rekordów na podstawie samej liczby.

## Przykład rozwiązany

Fikcyjna seria S zawiera A z numerem akwizycji 4 i numerem obrazu 11 oraz B z numerem akwizycji 4 i numerem obrazu 12. Rekordy wskazują wspólną akwizycję w S, lecz różne numery obrazów. Z faktu, że B ma numer 12, nie obliczymy czasu między zebraniem danych dla A a B ani odległości przekrojów.

## Ćwiczenie samodzielne

- C: seria T, numer akwizycji 7, numer obrazu 3.
- D: seria T, numer akwizycji 7, numer obrazu 4.
- E: seria U, numer akwizycji 7, numer obrazu 3.
- F: seria T, brak numeru akwizycji w wykazie, numer obrazu 5.

Które wpisy można pogrupować jako tę samą numerowaną akwizycję w obrębie serii T? Czy C i E oznaczają ten sam obraz? Co należy wyjaśnić przed dołączeniem F do grupy?

## Odpowiedź i uzasadnienie

W obrębie T C i D wskazują akwizycję 7, ale mają różne numery obrazów. W E numery się powtarzają w innej serii, więc nie dowodzą tożsamości obrazu lub wspólnej akwizycji. Tożsamość obiektu sprawdź po `SOP Instance UID`. W F numer obrazu nie pozwala zastąpić brakującego numeru akwizycji. Jeśli celem jest ustalenie czasu lub przestrzennego porządku, trzeba sprawdzić właściwe metadane czasu lub położenia. To fikcyjny wykaz, nie zadanie kliniczne.

Źródła: [DICOM PS3.3, CT Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html#table_C.8-3), [General Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.html) i [SOP Common Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.html).
