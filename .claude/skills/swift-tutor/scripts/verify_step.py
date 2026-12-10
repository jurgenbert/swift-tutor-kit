#!/usr/bin/env python3
"""
verify_step.py – deterministische controle van Swift-leerlingcode.

Gebruik (vanuit de hoofdmap van het project):
  python3 .claude/skills/swift-tutor/scripts/verify_step.py --lijst
  python3 .claude/skills/swift-tutor/scripts/verify_step.py --oefening 01-even-totaal <map-leerling>
  python3 .claude/skills/swift-tutor/scripts/verify_step.py --vrij <map-leerling>

Fases:
  1. bestanden   – de gevraagde .swift-bestanden zoeken
  2. statisch    – broncode-analyse (verplichte en verboden constructies, met regelnummers)
  3. swift-test  – verborgen Swift Testing-tests in een tijdelijk Swift-pakket (macOS + Xcode)
  4. xcode-build – het Xcode-project van de leerling bouwen voor de iOS-simulator (optioneel)

Uitvoer: JSON op stdout. Exitcode 0 = geslaagd, 1 = niet geslaagd, 2 = kon niet controleren.
Alleen standaardbibliotheek, Python 3.9+ (komt mee met de Xcode Command Line Tools).
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
OEFENINGEN_DIR = SCRIPT_DIR / "oefeningen"
REGELS_FILE = SCRIPT_DIR / "regels" / "moderne-swift.json"

SKIP_DIRS = {".build", "DerivedData", ".git", ".claude", ".swiftpm", "build", "Pods", "oefenplaats"}
MAX_OUTPUT = 4000  # tekens ruwe uitvoer die we teruggeven


# --------------------------------------------------------------------------- #
# Swift-broncode voorbereiden: commentaar en strings blanco maken (regelnummers blijven)
# --------------------------------------------------------------------------- #
def strip_swift(source: str) -> str:
    """Vervangt commentaar en stringinhoud door spaties, behoudt newlines en lengte."""
    out = []
    i, n = 0, len(source)
    depth = 0  # geneste /* */ zoals Swift toelaat

    def blank(s: str) -> str:
        return "".join("\n" if c == "\n" else " " for c in s)

    while i < n:
        c = source[i]
        nxt = source[i + 1] if i + 1 < n else ""
        if depth == 0 and c == "/" and nxt == "/":
            j = source.find("\n", i)
            j = n if j == -1 else j
            out.append(blank(source[i:j]))
            i = j
        elif c == "/" and nxt == "*":
            depth += 1
            out.append("  ")
            i += 2
        elif depth > 0:
            if c == "*" and nxt == "/":
                depth -= 1
                out.append("  ")
                i += 2
            else:
                out.append("\n" if c == "\n" else " ")
                i += 1
        elif source.startswith('"""', i):
            j = source.find('"""', i + 3)
            j = n if j == -1 else j + 3
            out.append('"' + blank(source[i + 1 : j - 1]) + '"' if j - i >= 2 else blank(source[i:j]))
            i = j
        elif c == '"':
            j = i + 1
            while j < n and source[j] not in '"\n':
                j += 2 if source[j] == "\\" else 1
            j = min(j + 1, n)
            out.append('"' + blank(source[i + 1 : j - 1]) + '"' if j - i >= 2 else blank(source[i:j]))
            i = j
        else:
            out.append(c)
            i += 1
    return "".join(out)


def line_of(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


# --------------------------------------------------------------------------- #
# Bestanden zoeken
# --------------------------------------------------------------------------- #
def iter_swift_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames
            if d not in SKIP_DIRS and not d.endswith((".xcassets", ".xcodeproj", ".xcworkspace"))
            and not d.endswith(("Tests", "UITests"))
        ]
        for f in filenames:
            if f.endswith(".swift"):
                yield Path(dirpath) / f


def find_files(root: Path, patterns: list[str]) -> tuple[list[Path], list[str]]:
    all_files = list(iter_swift_files(root))
    found, missing = [], []
    for pat in patterns:
        hits = [p for p in all_files if fnmatch.fnmatch(p.name, pat)]
        if hits:
            for h in hits:
                if h not in found:
                    found.append(h)
        else:
            missing.append(pat)
    return found, missing


# --------------------------------------------------------------------------- #
# Statische controles
# --------------------------------------------------------------------------- #
def static_checks(files: list[Path], root: Path, required: list[dict], forbidden: list[dict]):
    errors = []
    stripped = {f: strip_swift(f.read_text(encoding="utf-8", errors="replace")) for f in files}

    for rule in forbidden:
        rx = re.compile(rule["pattern"], re.M)
        for f, text in stripped.items():
            for m in rx.finditer(text):
                errors.append({
                    "type": "verboden",
                    "file": str(f.relative_to(root)),
                    "line": line_of(text, m.start()),
                    "message": rule["message"],
                    "concept": rule.get("concept", ""),
                })

    for rule in required:
        rx = re.compile(rule["pattern"], re.M | re.S)
        scope = [f for f in files if fnmatch.fnmatch(f.name, rule.get("file", "*"))]
        if not any(rx.search(stripped[f]) for f in scope):
            errors.append({
                "type": "ontbreekt",
                "file": ", ".join(str(f.relative_to(root)) for f in scope) or None,
                "line": None,
                "message": rule["message"],
                "concept": rule.get("concept", ""),
            })
    return errors


def style_warnings(files: list[Path], root: Path) -> list[dict]:
    if not REGELS_FILE.exists():
        return []
    rules = json.loads(REGELS_FILE.read_text(encoding="utf-8"))
    warnings = []
    for f in files:
        text = strip_swift(f.read_text(encoding="utf-8", errors="replace"))
        for rule in rules:
            for m in re.finditer(rule["pattern"], text, re.M):
                warnings.append({
                    "type": "stijl",
                    "file": str(f.relative_to(root)),
                    "line": line_of(text, m.start()),
                    "message": rule["message"],
                    "reference": rule.get("reference", ""),
                })
    return warnings


# --------------------------------------------------------------------------- #
# Uitvoer van compiler en tests vertalen
# --------------------------------------------------------------------------- #
COMPILER_RX = re.compile(r"^(?P<path>[^:\n]+\.swift):(?P<line>\d+):(?P<col>\d+): error: (?P<msg>.+)$", re.M)
SWIFT_TESTING_FAIL_RX = re.compile(r'Test (?:"(?P<name>[^"]+)"|(?P<fn>\w+\(\))) recorded an issue(?: at (?P<loc>[^:]+:\d+:\d+))?: (?P<msg>.+)')
SWIFT_TESTING_ERROR_RX = re.compile(r'Test (?:"(?P<name>[^"]+)"|(?P<fn>\w+\(\))) failed after')
XCTEST_FAIL_RX = re.compile(r"error: -\[\S+ (?P<name>\w+)\] : (?P<msg>.+)")
CRASH_RX = re.compile(r"(Fatal error: .+|Thread \d+: .+|error: Exited with (?:signal|unexpected signal) .+)")


def map_path(path: str, mapping: dict[str, str]) -> str:
    name = Path(path).name
    return mapping.get(name, name)


def parse_build_errors(output: str, mapping: dict[str, str], hidden_names: set[str]) -> list[dict]:
    errors, seen = [], set()
    for m in COMPILER_RX.finditer(output):
        name = Path(m["path"]).name
        if name in hidden_names:
            # fout in de verborgen tests = meestal een verkeerde naam/signatuur bij de leerling
            key = ("api", m["msg"])
            if key in seen:
                continue
            seen.add(key)
            errors.append({
                "type": "api",
                "file": None,
                "line": None,
                "message": "De tests kunnen jouw code niet gebruiken. Controleer namen, "
                           "parameterlabels en types tegenover de opdracht. Compiler: " + m["msg"],
                "concept": "signatuur volgens de opdracht",
            })
            continue
        key = (name, m["line"], m["msg"])
        if key in seen:
            continue
        seen.add(key)
        errors.append({
            "type": "compileerfout",
            "file": map_path(m["path"], mapping),
            "line": int(m["line"]),
            "message": m["msg"],
            "concept": "",
        })
    return errors


def parse_test_failures(output: str) -> list[dict]:
    failures = []
    for m in SWIFT_TESTING_FAIL_RX.finditer(output):
        failures.append({
            "type": "test",
            "file": None,
            "line": None,
            "test": m["name"] or m["fn"],
            "message": m["msg"].strip(),
            "concept": "",
        })
    if not failures:
        for m in XCTEST_FAIL_RX.finditer(output):
            failures.append({"type": "test", "file": None, "line": None,
                             "test": m["name"], "message": m["msg"].strip(), "concept": ""})
    if not failures:
        for m in SWIFT_TESTING_ERROR_RX.finditer(output):
            failures.append({"type": "test", "file": None, "line": None,
                             "test": m["name"] or m["fn"], "message": "test faalde", "concept": ""})
    crash = CRASH_RX.search(output)
    if crash:
        failures.append({"type": "runtime", "file": None, "line": None,
                         "message": "Je code crasht tijdens het testen: " + crash.group(1),
                         "concept": "runtime-fout (force unwrap, index buiten bereik, fatalError…)"})
    return failures


def tail(text: str) -> str:
    return text[-MAX_OUTPUT:]


# --------------------------------------------------------------------------- #
# Fase 3: verborgen tests in een tijdelijk Swift-pakket
# --------------------------------------------------------------------------- #
PACKAGE_TEMPLATE = """// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "Controle",
    platforms: [.macOS(.v14), .iOS(.v17)],
    targets: [
        .target(name: "Oefening", path: "Sources/Oefening"),
        .testTarget(name: "OefeningTests", dependencies: ["Oefening"], path: "Tests/OefeningTests"),
    ],
    swiftLanguageModes: [.v5]
)
"""


def run_swift_tests(ex_dir: Path, cfg: dict, files: list[Path], root: Path, timeout: int):
    swift = shutil.which("swift")
    if not swift:
        return None, [{"stage": "swift-test", "reason": "Het commando 'swift' is niet gevonden. "
                       "Installeer Xcode (of de Command Line Tools) en open Xcode één keer."}], ""
    tests_dir = ex_dir / "Tests"
    test_files = sorted(tests_dir.glob("*.swift"))
    if not test_files:
        return [], [{"stage": "swift-test", "reason": "Geen verborgen tests voor deze oefening."}], ""

    only = cfg.get("tests", {}).get("source_files")  # welke leerlingbestanden meegaan
    src = [f for f in files if not only or any(fnmatch.fnmatch(f.name, p) for p in only)]

    with tempfile.TemporaryDirectory(prefix="swift-tutor-") as tmp:
        tmp = Path(tmp)
        (tmp / "Sources/Oefening").mkdir(parents=True)
        (tmp / "Tests/OefeningTests").mkdir(parents=True)
        (tmp / "Package.swift").write_text(PACKAGE_TEMPLATE, encoding="utf-8")
        mapping = {}
        for f in src:
            text = f.read_text(encoding="utf-8", errors="replace")
            # @main (App-struct) hoort niet in een bibliotheek
            if re.search(r"^\s*@main\b", strip_swift(text), re.M):
                continue
            (tmp / "Sources/Oefening" / f.name).write_text(text, encoding="utf-8")
            mapping[f.name] = str(f.relative_to(root))
        for t in test_files:
            shutil.copy(t, tmp / "Tests/OefeningTests" / t.name)
        hidden = {t.name for t in test_files} | {"Package.swift"}
        try:
            proc = subprocess.run(
                [swift, "test", "--package-path", str(tmp)],
                capture_output=True, text=True, timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return [{"type": "runtime", "file": None, "line": None,
                     "message": f"De tests duurden langer dan {timeout} s. Zit er een oneindige lus in je code?",
                     "concept": "lussen die stoppen"}], [], ""
        output = proc.stdout + "\n" + proc.stderr
        errors = parse_build_errors(output, mapping, hidden)
        if not errors and proc.returncode != 0:
            errors = parse_test_failures(output)
            if not errors:
                errors = [{"type": "onbekend", "file": None, "line": None,
                           "message": "De tests slaagden niet; zie raw_output.", "concept": ""}]
        # ruwe uitvoer enkel bij fouten (bij succes zou ze testnamen verklappen)
        return errors, [], (tail(output) if errors else "")


# --------------------------------------------------------------------------- #
# Fase 4: Xcode-project bouwen (optioneel)
# --------------------------------------------------------------------------- #
def find_xcodeproj(root: Path) -> Path | None:
    for depth in range(0, 4):
        hits = sorted(root.glob("/".join(["*"] * depth + ["*.xcodeproj"])) if depth else root.glob("*.xcodeproj"))
        hits = [h for h in hits if not any(part in SKIP_DIRS for part in h.relative_to(root).parts)]
        if hits:
            return hits[0]
    return None


def run_xcode_build(root: Path, scheme: str | None, timeout: int):
    xcodebuild = shutil.which("xcodebuild")
    if not xcodebuild:
        return None, [{"stage": "xcode-build", "reason": "xcodebuild niet gevonden (enkel beschikbaar op een Mac met Xcode)."}], ""
    proj = find_xcodeproj(root)
    if not proj:
        return None, [{"stage": "xcode-build", "reason": "Geen .xcodeproj gevonden in de map van de leerling."}], ""
    if not scheme:
        try:
            info = subprocess.run([xcodebuild, "-list", "-json", "-project", str(proj)],
                                  capture_output=True, text=True, timeout=120)
            schemes = json.loads(info.stdout).get("project", {}).get("schemes", [])
            scheme = schemes[0] if schemes else proj.stem
        except Exception:
            scheme = proj.stem
    cmd = [xcodebuild, "-project", str(proj), "-scheme", scheme,
           "-destination", "generic/platform=iOS Simulator", "-quiet",
           "build", "CODE_SIGNING_ALLOWED=NO"]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, [{"stage": "xcode-build", "reason": f"Bouwen duurde langer dan {timeout} s."}], ""
    output = proc.stdout + "\n" + proc.stderr
    if proc.returncode == 0:
        return [], [], ""
    errors = []
    for m in COMPILER_RX.finditer(output):
        p = Path(m["path"])
        try:
            rel = str(p.resolve().relative_to(root.resolve()))
        except ValueError:
            rel = p.name
        errors.append({"type": "compileerfout", "file": rel, "line": int(m["line"]),
                       "message": m["msg"], "concept": ""})
    if not errors:
        errors = [{"type": "build", "file": None, "line": None,
                   "message": "Het Xcode-project bouwt niet; zie raw_output.", "concept": ""}]
    return errors, [], tail(output)


# --------------------------------------------------------------------------- #
# Hoofdprogramma
# --------------------------------------------------------------------------- #
def list_exercises() -> list[dict]:
    result = []
    for cfg_file in sorted(OEFENINGEN_DIR.glob("*/oefening.json")):
        cfg = json.loads(cfg_file.read_text(encoding="utf-8"))
        result.append({"id": cfg_file.parent.name, "titel": cfg.get("titel", ""),
                       "fase": cfg.get("fase", ""), "bestanden": cfg.get("files", [])})
    return result


def finish(result: dict) -> None:
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["passed"] is True:
        sys.exit(0)
    sys.exit(1 if result["passed"] is False else 2)


def main() -> None:
    ap = argparse.ArgumentParser(description="Controleer Swift-leerlingcode.")
    ap.add_argument("map", nargs="?", default=".", help="map met de code van de leerling")
    ap.add_argument("--oefening", help="id van de oefening (zie --lijst)")
    ap.add_argument("--vrij", action="store_true", help="geen oefening: enkel stijl + Xcode-build")
    ap.add_argument("--lijst", action="store_true", help="toon beschikbare oefeningen")
    ap.add_argument("--geen-tests", action="store_true", help="sla swift test over")
    ap.add_argument("--geen-build", action="store_true", help="sla xcodebuild over")
    ap.add_argument("--build", action="store_true", help="forceer xcodebuild ook als de oefening het niet vraagt")
    ap.add_argument("--timeout", type=int, default=600)
    args = ap.parse_args()

    if args.lijst:
        print(json.dumps({"oefeningen": list_exercises()}, indent=2, ensure_ascii=False))
        return

    root = Path(args.map).resolve()
    result = {"oefening": args.oefening or ("vrij" if args.vrij else None), "passed": False,
              "stage": "bestanden", "errors": [], "warnings": [], "skipped": [], "raw_output": ""}

    if not root.is_dir():
        result["errors"].append({"type": "bestanden", "message": f"Map niet gevonden: {root}"})
        finish(result)

    if not args.oefening and not args.vrij:
        result["passed"] = None
        result["errors"].append({"type": "gebruik", "message": "Geef --oefening <id> of --vrij mee. Zie --lijst."})
        finish(result)

    # ------------------------------ vrije modus
    if args.vrij:
        files = list(iter_swift_files(root))
        if not files:
            result["errors"].append({"type": "bestanden", "message": "Geen .swift-bestanden gevonden."})
            finish(result)
        result["warnings"] = style_warnings(files, root)
        result["stage"] = "xcode-build"
        if args.geen_build:
            result["skipped"].append({"stage": "xcode-build", "reason": "overgeslagen op vraag"})
            result["passed"] = None
            finish(result)
        errors, skipped, raw = run_xcode_build(root, None, args.timeout)
        result["skipped"] += skipped
        result["raw_output"] = raw
        if errors is None:
            result["passed"] = None  # niets kunnen controleren behalve stijl
        else:
            result["errors"] = errors
            result["passed"] = not errors
            if not errors:
                result["stage"] = "klaar"
        finish(result)

    # ------------------------------ oefening
    ex_dir = OEFENINGEN_DIR / args.oefening
    cfg_file = ex_dir / "oefening.json"
    if not cfg_file.exists():
        result["passed"] = None
        result["errors"].append({"type": "gebruik", "message": f"Onbekende oefening '{args.oefening}'. Zie --lijst."})
        finish(result)
    cfg = json.loads(cfg_file.read_text(encoding="utf-8"))

    files, missing = find_files(root, cfg.get("files", ["*.swift"]))
    if missing:
        for pat in missing:
            result["errors"].append({"type": "bestanden", "file": pat, "line": None,
                                     "message": f"Bestand '{pat}' niet gevonden. Heb je het juist genoemd en bewaard?",
                                     "concept": "bestandsnamen volgens de opdracht"})
        finish(result)

    # fase 2: statisch
    result["stage"] = "statisch"
    errors = static_checks(files, root, cfg.get("required", []), cfg.get("forbidden", []))
    result["warnings"] = style_warnings(files, root)
    if errors:
        result["errors"] = errors
        finish(result)

    # fase 3: verborgen tests
    could_verify_behaviour = False
    if cfg.get("tests", {}).get("kind") == "swiftpm":
        result["stage"] = "swift-test"
        if args.geen_tests:
            result["skipped"].append({"stage": "swift-test", "reason": "overgeslagen op vraag"})
        else:
            errors, skipped, raw = run_swift_tests(ex_dir, cfg, files, root, args.timeout)
            result["skipped"] += skipped
            result["raw_output"] = raw
            if errors:
                result["errors"] = errors
                finish(result)
            if errors is not None and not skipped:
                could_verify_behaviour = True

    # fase 4: Xcode-build
    if (cfg.get("xcode_build") or args.build) and not args.geen_build:
        result["stage"] = "xcode-build"
        errors, skipped, raw = run_xcode_build(root, cfg.get("scheme"), args.timeout)
        result["skipped"] += skipped
        if raw:
            result["raw_output"] = raw
        if errors:
            result["errors"] = errors
            finish(result)
        if errors is not None:
            could_verify_behaviour = True

    result["stage"] = "klaar"
    needs_runtime = cfg.get("tests", {}).get("kind") == "swiftpm" or cfg.get("xcode_build")
    result["passed"] = True if (could_verify_behaviour or not needs_runtime) else None
    finish(result)


if __name__ == "__main__":
    main()
