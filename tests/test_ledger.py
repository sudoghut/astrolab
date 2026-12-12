"""Offline tests of astrolab/ledger.py: framework and ledger validation (plan 030, Z00 README 4.4)."""
import copy

import pytest

from astrolab import ledger as L


@pytest.fixture(scope="module")
def fw():
    return L.load_framework()


def entry(eid, kind="certain", inputs=None, **kw):
    e = {"id": eid, "kind": kind, "statement": "s", "statement_zh": "陈述",
         "inputs": inputs if inputs is not None else [{"class": "M", "what": "arithmetic"}]}
    if kind == "certain":
        e["lean"] = "ledger/X.lean"
    if kind == "frontier":
        e.update(frontier="inference", needs="data", needs_zh="数据")
    e.update(kw)
    return e


def _current_version():
    import yaml
    from pathlib import Path
    p = Path(__file__).resolve().parents[1] / "studies/013-z00-zero-assumption-framework/framework.yaml"
    return yaml.safe_load(p.read_text(encoding="utf-8"))["version"]


CURRENT = _current_version()


def led(entries, track="main", version=None):
    return {"track": track, "framework_version": version or CURRENT, "entries": entries}


def test_repo_framework_valid(fw):
    assert L.framework_errors(fw) == []


def test_weakest_class():
    assert L.weakest(["M", "O", "L"]) == "L" and L.weakest(["O", "H", "E"]) == "H" and L.weakest([]) == "M"


def test_series_code():
    assert L.series_code("014-z11-sky") == "z11" and L.series_code("020-zd01-desi") == "zd01"
    assert L.series_code("006-m08-z14-galaxies") is None


def test_valid_chain(fw):
    ledgers = {"014-z11-sky": led([entry("z11.a", inputs=[
                   {"class": "O", "what": "angles", "source": "Gaia DR3"},
                   {"class": "L", "block": "K02", "what": "c", "source": "lab"}])]),
               "015-z12-sun": led([entry("z12.b", inputs=[{"class": "DER", "ref": "z11.a"}])])}
    assert L.ledger_errors(ledgers, fw) == []
    cls, errs = L.entry_classes(ledgers)
    assert cls == {"z11.a": "L", "z12.b": "L"} and errs == []


def test_extrapolation_cannot_be_certain(fw):
    errs = L.ledger_errors({"014-z11-sky": led([entry("z11.a", inputs=[{"class": "E", "what": "isotropy"}])])}, fw)
    assert any("marked certain but its class is E" in e for e in errs)


def test_certain_needs_lean(fw):
    e = entry("z11.a")
    e.pop("lean")
    assert any("Lean module" in x for x in L.ledger_errors({"014-z11-sky": led([e])}, fw))


def test_der_cycle_and_unknown(fw):
    ledgers = {"014-z11-sky": led([entry("z11.a", inputs=[{"class": "DER", "ref": "z11.b"}]),
                                   entry("z11.b", inputs=[{"class": "DER", "ref": "z11.a"}]),
                                   entry("z11.c", inputs=[{"class": "DER", "ref": "z11.zz"}])])}
    errs = L.ledger_errors(ledgers, fw)
    assert any("DER cycle" in e for e in errs) and any("unknown entry 'z11.zz'" in e for e in errs)


def test_certain_cannot_cite_frontier(fw):
    ledgers = {"014-z11-sky": led([entry("z11.a", "frontier", inputs=[{"class": "E", "what": "x"}]),
                                   entry("z11.b", inputs=[{"class": "DER", "ref": "z11.a"}])])}
    assert any("which is not certain" in e for e in L.ledger_errors(ledgers, fw))


def test_one_way_rule(fw):
    ledgers = {"020-zd01-desi": led([entry("zd01.v", "dialogue_verdict", verdict="extended", claim="paper",
                                           inputs=[{"class": "M", "what": "x"}])], track="dialogue"),
               "014-z11-sky": led([entry("z11.a", "frontier", inputs=[{"class": "DER", "ref": "zd01.v"}],
                                         frontier="measurement")])}
    assert any("one-way rule" in e for e in L.ledger_errors(ledgers, fw))


def test_main_unit_may_hold_dialogue_layer(fw):
    # framework v2: a main unit's own dialogue entries are allowed and may cite its certain entries
    ledgers = {"014-z11-sky": led([entry("z11.a"),
                                   entry("z11.talk", "dialogue_verdict", verdict="extended", claim="paper",
                                         inputs=[{"class": "DER", "ref": "z11.a"}])])}
    assert L.ledger_errors(ledgers, fw) == []


def test_one_way_rule_inside_a_unit(fw):
    # framework v2: the rule is per entry, so a frontier entry may not cite its own unit's dialogue entry
    ledgers = {"014-z11-sky": led([entry("z11.talk", "dialogue_verdict", verdict="extended", claim="paper"),
                                   entry("z11.b", "frontier", inputs=[{"class": "DER", "ref": "z11.talk"}],
                                         frontier="measurement")])}
    assert any("one-way rule" in e for e in L.ledger_errors(ledgers, fw))


def test_z00_holds_no_dialogue_verdict(fw):
    ledgers = {"013-z00-frame": led([entry("z00.talk", "dialogue_verdict", verdict="extended", claim="paper")],
                                    track="framework")}
    assert any("Z00 holds no dialogue_verdict" in e for e in L.ledger_errors(ledgers, fw))


def test_one_way_rule_across_main_studies(fw):
    ledgers = {"014-z11-sky": led([entry("z11.talk", "dialogue_verdict", verdict="extended", claim="paper")]),
               "015-z12-grav": led([entry("z12.a", "in_resolution", inputs=[{"class": "DER", "ref": "z11.talk"}],
                                          resolution={"route": "measure"})])}
    assert any("one-way rule" in e for e in L.ledger_errors(ledgers, fw))


def test_dialogue_may_cite_dialogue(fw):
    ledgers = {"020-zd01-desi": led([entry("zd01.v", "dialogue_verdict", verdict="extended", claim="paper")],
                                    track="dialogue"),
               "014-z11-sky": led([entry("z11.talk", "dialogue_verdict", verdict="extended", claim="paper",
                                         inputs=[{"class": "DER", "ref": "zd01.v"}])])}
    assert not any("one-way rule" in e for e in L.ledger_errors(ledgers, fw))


def test_dialogue_verdict_exempt_from_block_closure(fw):
    # K08 enters at Z23; a Z12 dialogue entry may still class a paper's use of it as L
    ledgers = {"015-z12-grav": led([entry("z12.talk", "dialogue_verdict", verdict="extended", claim="paper",
                                          inputs=[{"class": "L", "block": "K08", "what": "lines",
                                                   "source": "lab"}])])}
    assert not any("prerequisites" in e for e in L.ledger_errors(ledgers, fw))


def test_dialogue_study_holds_only_verdicts(fw):
    ledgers = {"020-zd01-desi": led([entry("zd01.a", "frontier", inputs=[{"class": "E", "what": "x"}])],
                                    track="dialogue")}
    assert any("every entry of a dialogue study" in e for e in L.ledger_errors(ledgers, fw))


def test_block_outside_prerequisite_closure(fw):
    # K08 enters at Z23, which is not in Z12's closure
    ledgers = {"015-z12-grav": led([entry("z12.a", inputs=[{"class": "L", "block": "K08", "what": "lines",
                                                            "source": "lab"}])])}
    assert any("not Z12 or one of its prerequisites" in e for e in L.ledger_errors(ledgers, fw))


def test_inference_frontier_needs_assumption(fw):
    ledgers = {"014-z11-sky": led([entry("z11.a", "frontier")])}
    assert any("inference frontier without any E/H" in e for e in L.ledger_errors(ledgers, fw))


def test_track_and_version(fw):
    errs = L.ledger_errors({"014-z11-sky": led([entry("z11.a")], track="dialogue", version="v0")}, fw)
    assert any("track dialogue" in e for e in errs) and any("framework_version" in e for e in errs)


def test_framework_cycle_and_block_limit(fw):
    bad = copy.deepcopy(fw)
    by = {u["code"]: u for u in bad["units"]}
    by["Z11"]["prereq"] = ["Z14"]
    by["Z14"]["blocks"] = ["K05", "K06", "K04"]
    for b in bad["knowledge_blocks"]:
        if b["id"] == "K04":
            b["unit"] = "Z14"
    by["Z13"]["blocks"] = []
    errs = L.framework_errors(bad)
    assert any("prerequisite cycle" in e for e in errs)
    assert any("introduces 3 blocks" in e for e in errs)


def test_frontier_needs_chinese(fw):
    e = entry("z11.a", "frontier", inputs=[{"class": "E", "what": "x"}])
    e.pop("needs_zh")
    assert any("needs_zh" in x for x in L.ledger_errors({"014-z11-sky": led([e])}, fw))


def test_framework_track_only_z00(fw):
    errs = L.ledger_errors({"014-z11-sky": led([entry("z11.a")], track="framework")}, fw)
    assert any("track framework" in e for e in errs)


def test_lean_path_form(fw):
    errs = L.ledger_errors({"014-z11-sky": led([entry("z11.a", lean="proofs/x.lean")])}, fw)
    assert any("lean must look like" in e for e in errs)


def test_measurement_frontier_rules(fw):
    ledgers = {"014-z11-sky": led([entry("z11.a", "frontier", frontier="measurement", lean="ledger/A.lean",
                                         inputs=[{"class": "H", "what": "model"}])])}
    errs = L.ledger_errors(ledgers, fw)
    assert any("carry no Lean module" in e for e in errs)
    assert any("measurement frontier with an E/H input" in e for e in errs)


def test_aggregate_assumptions_follow_der(fw):
    ledgers = {"014-z11-sky": led([entry("z11.a", "frontier", inputs=[{"class": "E", "what": "isotropy"}]),
                                   entry("z11.b", "frontier", inputs=[{"class": "DER", "ref": "z11.a"}])])}
    rows = {r["id"]: r for r in L.aggregate(ledgers, fw)["frontier"]}
    assert rows["z11.b"]["assumptions"] == ["isotropy"]


def test_aggregate_frontier(fw):
    ledgers = {"014-z11-sky": led([entry("z11.a", "frontier", inputs=[{"class": "H", "what": "dark matter"}])])}
    agg = L.aggregate(ledgers, fw)
    assert agg["counts"]["frontier"] == 1 and agg["frontier"][0]["assumptions"] == ["dark matter"]
