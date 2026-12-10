import Foundation
import SwiftData
import Testing
@testable import Oefening

@MainActor
@Suite("Notitie-model")
struct NotitieTests {
    private func maakContext() throws -> ModelContext {
        let config = ModelConfiguration(isStoredInMemoryOnly: true)
        let container = try ModelContainer(for: Notitie.self, configurations: config)
        return ModelContext(container)
    }

    @Test("notitie kan bewaard en terug opgehaald worden")
    func bewaren() throws {
        let context = try maakContext()
        context.insert(Notitie(titel: "Boodschappen", inhoud: "melk"))
        try context.save()
        let alle = try context.fetch(FetchDescriptor<Notitie>())
        #expect(alle.count == 1)
        #expect(alle.first?.titel == "Boodschappen")
        #expect(alle.first?.inhoud == "melk")
    }

    @Test("aanmaakdatum wordt automatisch ingevuld")
    func datum() {
        let notitie = Notitie(titel: "a", inhoud: "b")
        #expect(abs(notitie.aangemaaktOp.timeIntervalSinceNow) < 5)
    }

    @Test("notitie verwijderen")
    func verwijderen() throws {
        let context = try maakContext()
        let notitie = Notitie(titel: "weg", inhoud: "")
        context.insert(notitie)
        try context.save()
        context.delete(notitie)
        try context.save()
        #expect(try context.fetchCount(FetchDescriptor<Notitie>()) == 0)
    }
}
