# Oefening 04 – Notities bewaren met SwiftData

**Fase:** SwiftData · **Bestanden:** `Notitie.swift`, `NotitiesView.swift`, `<JouwApp>App.swift`

## Voorbereiding in Xcode
File → New → Project → iOS → App. Interface: SwiftUI, Storage: **None**
(je stelt SwiftData zelf in, zo leer je meer).

## `Notitie.swift`
Een SwiftData-model `Notitie` met:
- `titel: String`
- `inhoud: String`
- `aangemaaktOp: Date`, automatisch "nu" bij het aanmaken
- een initializer `init(titel: String, inhoud: String)`

## `<JouwApp>App.swift`
Vertel SwiftData welke modellen je app bewaart.

## `NotitiesView.swift`
- Navigatiecontainer met titel "Notities".
- Een lijst van alle notities, **nieuwste bovenaan**, met titel en datum.
- Een knop (bv. in de toolbar) die een nieuwe notitie toevoegt.
- Vegen om te verwijderen.
- Een `#Preview` die werkt (tip: een database die enkel in het geheugen leeft).

## Voorwaarden
- Geen Core Data, geen `NavigationView`, geen force unwraps of `try!`.

## Denk na over
- Waarom moet een `@Model` een class zijn en geen struct?
- Wie zorgt ervoor dat je lijst automatisch ververst als er een notitie bijkomt?
- Waarom crasht een preview zonder modelContainer?

## Extra uitdaging
Tik op een notitie om ze te bewerken in een detailscherm (`@Bindable`).
