# Oefening 02 – Model voor een takenlijst

**Fase:** types, modellen en observatie · **Bestanden:** `Taak.swift`, `Takenlijst.swift`

Je bouwt het *model* (de data en de logica) voor een to-do-app. Er is nog geen scherm:
dat maak je in oefening 03.

## `Taak.swift`
Een `struct Taak` die `Identifiable` is, met:
- `id` van het type `UUID` (automatisch ingevuld)
- `titel: String`
- `isKlaar: Bool`, standaard `false`

Je moet een taak kunnen maken met `Taak(titel: "Afwas")`.

## `Takenlijst.swift`
Een **waarneembare** klasse `Takenlijst` (moderne manier, op de main actor) met:

| Naam | Wat het doet |
| --- | --- |
| `var taken: [Taak]` | begint leeg |
| `var aantalOpen: Int` | *computed property*: hoeveel taken nog niet klaar zijn |
| `func voegToe(titel: String)` | voegt een nieuwe taak toe, maar **niet** als de titel leeg is of enkel spaties bevat |
| `func wisselStatus(van taak: Taak)` | zet `isKlaar` om (klaar ↔ niet klaar) |
| `func verwijder(_ taak: Taak)` | verwijdert die taak |

## Voorwaarden
- Geen `ObservableObject` of `@Published`.
- Geen `import SwiftUI` in deze modelbestanden.
- Geen force unwraps (`!`).

## Denk na over
- Waarom is `Taak` een struct maar `Takenlijst` een class?
- Hoe vind je de juiste taak terug in de array als je alleen een `Taak` krijgt? (Tip: `id`.)
- Wat moet er gebeuren als iemand een taak wil verwijderen die niet in de lijst staat?

## Extra uitdaging
Schrijf zelf een test met Swift Testing (`@Test`, `#expect`) voor `voegToe`.
