from pathlib import Path

from scripts.slop_audit import evaluate, main, scan_text


def test_clean_r1_dashboard_passes(tmp_path: Path) -> None:
    sample = tmp_path / "QueueTable.tsx"
    sample.write_text(
        """
        import { motion } from "motion/react";
        export function QueueTable() {
          return (
            <main className="min-h-dvh bg-white text-slate-900">
              <button className="rounded-md px-3 py-1.5 outline-none focus-visible:ring-2">
                Approve release
              </button>
            </main>
          );
        }
        """,
        encoding="utf-8",
    )
    report = evaluate([sample], register="R1")
    assert report["verdict"] == "PASS"
    assert report["floor_violations"] == 0
    assert report["reflex_warnings"] == 0


def test_removed_focus_triggers_floor_revise() -> None:
    findings = scan_text(
        '<button className="px-4 py-2 outline-none">Save</button>',
        "Button.tsx",
        register="R2",
    )
    assert any(f.rule_id == "FLOOR_FOCUS_REMOVED" and f.tier == "FLOOR" for f in findings)


def test_r1_bans_glass_while_r3_allows_it() -> None:
    code = 'import LiquidGlass from "liquid-glass-react";\n<div className="backdrop-blur-md" />'
    r1_findings = scan_text(code, "Panel.tsx", register="R1")
    r3_findings = scan_text(code, "Hero.tsx", register="R3")
    assert any(f.rule_id == "REFLEX_R1_GLASS_BAN" for f in r1_findings)
    assert not any(f.rule_id == "REFLEX_R1_GLASS_BAN" for f in r3_findings)


def test_catches_common_ai_slop_reflexes() -> None:
    sloppy = """
    import { motion } from "framer-motion";
    export function Hero() {
      return (
        <section className="h-screen bg-gradient-to-r from-indigo-500 to-purple-600 transition-all">
          <h1 className="bg-clip-text text-transparent">Unlock the power of workflows</h1>
        </section>
      );
    }
    """
    findings = scan_text(sloppy, "Hero.tsx", register="R2")
    rules = {f.rule_id for f in findings}
    assert "REFLEX_LEGACY_FRAMER_MOTION" in rules
    assert "REFLEX_VIEWPORT_100VH" in rules
    assert "REFLEX_PURPLE_GRADIENT" in rules
    assert "REFLEX_TRANSITION_ALL" in rules
    assert "REFLEX_GRADIENT_TEXT" in rules
    assert "REFLEX_VERB_SLOP" in rules


def test_inline_disable_waives_rule(tmp_path: Path) -> None:
    sample = tmp_path / "Modal.tsx"
    sample.write_text(
        '<div className="backdrop-blur-sm" /> {/* slop-disable REFLEX_R1_GLASS_BAN */}\n',
        encoding="utf-8",
    )
    exit_code = main([str(sample), "--register", "R1", "--strict"])
    assert exit_code == 0
