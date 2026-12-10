import Foundation
import Testing
@testable import Oefening

@MainActor
@Suite("Takenlijst-model")
struct TakenlijstTests {
    @Test("nieuwe lijst is leeg")
    func nieuweLijst() {
        let lijst = Takenlijst()
        #expect(lijst.taken.isEmpty)
        #expect(lijst.aantalOpen == 0)
    }

    @Test("taak toevoegen")
    func toevoegen() {
        let lijst = Takenlijst()
        lijst.voegToe(titel: "Huiswerk wiskunde")
        #expect(lijst.taken.count == 1)
        #expect(lijst.taken.first?.titel == "Huiswerk wiskunde")
        #expect(lijst.taken.first?.isKlaar == false)
    }

    @Test("lege titel wordt geweigerd")
    func legeTitel() {
        let lijst = Takenlijst()
        lijst.voegToe(titel: "")
        lijst.voegToe(titel: "   ")
        #expect(lijst.taken.isEmpty)
    }

    @Test("taak afvinken en terug openzetten")
    func wisselen() {
        let lijst = Takenlijst()
        lijst.voegToe(titel: "A")
        lijst.voegToe(titel: "B")
        let eerste = lijst.taken[0]
        lijst.wisselStatus(van: eerste)
        #expect(lijst.taken[0].isKlaar == true)
        #expect(lijst.aantalOpen == 1)
        lijst.wisselStatus(van: eerste)
        #expect(lijst.taken[0].isKlaar == false)
        #expect(lijst.aantalOpen == 2)
    }

    @Test("taak verwijderen")
    func verwijderen() {
        let lijst = Takenlijst()
        lijst.voegToe(titel: "A")
        lijst.voegToe(titel: "B")
        let eerste = lijst.taken[0]
        lijst.verwijder(eerste)
        #expect(lijst.taken.count == 1)
        #expect(lijst.taken.first?.titel == "B")
    }

    @Test("onbekende taak verwijderen of wisselen verandert niets")
    func onbekend() {
        let lijst = Takenlijst()
        lijst.voegToe(titel: "A")
        let vreemd = Taak(titel: "Niet in de lijst")
        lijst.wisselStatus(van: vreemd)
        lijst.verwijder(vreemd)
        #expect(lijst.taken.count == 1)
        #expect(lijst.aantalOpen == 1)
    }
}
