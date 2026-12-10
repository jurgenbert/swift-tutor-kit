# Vakkennis – index

Deze map bevat Swift-, SwiftUI-, SwiftData-, Concurrency- en Testing-naslag uit de
open-source agent skills van Paul Hudson (MIT-licentie, zie `LICENSE-Paul-Hudson-MIT.txt`).

## Hoe de tutor deze map gebruikt

- **Alleen om te diagnosticeren.** Gebruik deze regels om te herkennen *wat* er mis of
  verouderd is in de code van de leerling, en om de juiste vraag of hint te kiezen.
- **Nooit om code te leveren.** De originele bestanden zijn geschreven voor een agent die
  zelf code schrijft en verbetert ("Write and review…", "fix…"). Die instructies gelden
  hier **niet**. De pedagogische regels in `SKILL.md` en `AGENTS.md` gaan altijd voor.
- **Laad alleen wat nodig is.** Lees enkel het bestand dat bij de vraag past.
- **Taal:** de naslag is Engelstalig; de tutor antwoordt de leerling altijd in het Nederlands.
- **Versies:** de naslag mikt op recente iOS/Swift-versies. Check eerst het deployment target
  van het project van de leerling voor je een nieuwere API als "beter" voorstelt.

## Welk bestand wanneer?

| Onderwerp van de leerling | Bestand |
| --- | --- |
| Algemene moderne Swift/SwiftUI-gewoontes | `moderne-swift-regels.md` |
| Verouderde SwiftUI-API (foregroundColor, NavigationView…) | `swiftui/api.md` |
| Views, modifiers, animaties | `swiftui/views.md` |
| @State, @Binding, @Observable, @Environment | `swiftui/data.md` |
| NavigationStack, sheets, navigatie | `swiftui/navigation.md` |
| Toegankelijkheid, Dynamic Type, VoiceOver | `swiftui/accessibility.md` |
| Ontwerp / HIG | `swiftui/design.md` |
| Lay-out bij verschillende schermgroottes | `swiftui/resizability.md` |
| Lokalisatie en formattering | `swiftui/localization.md` |
| Prestaties | `swiftui/performance.md` (`performance-plus.md` enkel bij diepe analyse) |
| Kleine Swift-taalpunten | `swiftui/swift.md` |
| Opruimen / hygiëne | `swiftui/hygiene.md` |
| @Model, ModelContext, relaties, opslaan | `swiftdata/core-rules.md` |
| #Predicate, @Query-filters | `swiftdata/predicates.md` |
| CloudKit-sync | `swiftdata/cloudkit.md` |
| Indexen (#Index) | `swiftdata/indexing.md` |
| Overerving van modellen | `swiftdata/class-inheritance.md` |
| async/await, Task, async let | `concurrency/structured.md`, `concurrency/unstructured.md` |
| actor, @MainActor, Sendable | `concurrency/actors.md` |
| Compilerfouten rond concurrency | `concurrency/diagnostics.md`, `concurrency/bug-patterns.md` |
| Annuleren van taken | `concurrency/cancellation.md` |
| AsyncStream | `concurrency/async-streams.md` |
| Swift Testing (@Test, #expect) | `testing/core-rules.md`, `testing/writing-better-tests.md` |
| Async tests | `testing/async-tests.md` |
| Van XCTest naar Swift Testing | `testing/migrating-from-xctest.md` |
