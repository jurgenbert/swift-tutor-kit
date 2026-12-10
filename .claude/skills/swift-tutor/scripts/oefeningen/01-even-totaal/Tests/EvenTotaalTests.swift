import Testing
@testable import Oefening

@Suite("Som van de even getallen")
struct EvenTotaalTests {
    @Test("gemengde getallen")
    func gemengd() {
        #expect(evenTotaal([1, 2, 3, 4, 5, 6]) == 12)
    }

    @Test("alleen even getallen")
    func alleenEven() {
        #expect(evenTotaal([10, 20, 30]) == 60)
    }

    @Test("geen even getallen geeft 0")
    func geenEven() {
        #expect(evenTotaal([1, 3, 5]) == 0)
    }

    @Test("lege lijst geeft 0")
    func leeg() {
        #expect(evenTotaal([]) == 0)
    }

    @Test("negatieve even getallen tellen mee")
    func negatief() {
        #expect(evenTotaal([-4, 3, 2]) == -2)
    }

    @Test("nul is even")
    func nul() {
        #expect(evenTotaal([0, 7]) == 0)
    }
}
