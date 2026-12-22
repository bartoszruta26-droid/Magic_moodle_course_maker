# Moduł 34. Punkt nietypowy dla procesu nie musi być poza specyfikacją

**Cel:** rozdziel sygnał do sprawdzenia procesu od zgodności pojedynczego odczytu z wymaganiem zadania.

## Teoria

Granice kontrolne odnoszą się do oczekiwanej zmienności procesu w ustalonych warunkach. Granice specyfikacji wynikają z wymagań dla wyniku. Punkt poza granicami kontrolnymi jest sygnałem do sprawdzenia procesu, a punkt poza specyfikacją nie spełnia przyjętego wymagania liczbowego. Jury szkolne może wymagać węższego lub szerszego przedziału niż ten obserwowany podczas stabilnej pracy. Nie utożsamiaj stabilności z przydatnością ani nie oceniaj jej po jednym punkcie.

## Rozwiązany przykład

Komplet papierowych kart ma mieć szerokość od 98 do 102 mm. W przykładowym procesie granice kontrolne odczytu to 99–101 mm. Wartość 101,5 mm mieści się w specyfikacji, ale przekracza górną granicę kontrolną. To „wymiar spełnia szkolne wymaganie, sprawdź nietypowy odczyt”, nie „karta niespełniająca wymagania”. Granice są podane, nie wyznaczamy ich w tym zadaniu.

## Ćwiczenie samodzielne

- Stanowisko A: granice kontrolne 98–102 mm, wymaganie 99–101 mm, odczyt 101,6 mm.
- Stanowisko B: granice kontrolne 99–101 mm, wymaganie 98–102 mm, odczyt 98,6 mm.

Dla każdego stanowiska zapisz osobno: czy odczyt mieści się w podanych granicach kontrolnych i czy spełnia umowną specyfikację. Dlaczego zdanie „proces A jest stabilny” nie wynika z jednego odczytu?

## Odpowiedź i uzasadnienie

A: **w granicach kontrolnych, poza wymaganiem**. B: **poza granicami kontrolnymi, w wymaganiu**. W A jeden odczyt nie pokazuje zachowania procesu w czasie; do oceny trzeba obejrzeć kolejne obserwacje i umówione reguły kontroli. W B nie poprawiaj odczytu tylko dlatego, że jest nietypowy. Papierowe dane pomijają niepewność decyzji o zgodności i nie opisują wyniku klinicznego.

Źródło: [NIST/SEMATECH, *What is Process Capability?*](https://itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm).
