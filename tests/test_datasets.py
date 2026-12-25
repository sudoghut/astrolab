"""Open datasets (design/033): every registered table is fully described, builds from results/
with exactly the declared columns, and the Wiki Data block matches what the tooling generates."""
from __future__ import annotations

import pytest

from astrolab import datasets as D

STUDIES = D.studies_with_datasets()


def test_some_study_registers_datasets():
    assert STUDIES, "no studies/*/datasets.py found"


@pytest.mark.parametrize("study", STUDIES, ids=lambda p: p.name)
def test_spec_complete(study):
    spec = D.load_spec(study)
    assert D.validate(spec) == []
    for s in spec.SOURCES.values():
        assert "TBD" not in (s["terms"]["en"], s["ack"]["en"], s["terms_url"], s["checked"]), \
            f"source terms not yet checked: {s['url']}"


@pytest.mark.parametrize("study", STUDIES, ids=lambda p: p.name)
def test_tables_build_with_declared_columns(study):
    spec = D.load_spec(study)
    for t in spec.TABLES:
        df = D.build_table(spec, t)
        assert len(df) > 0, t["name"]
        for name, dtype, _, _ in t["columns"]:
            s = df[name].dropna()
            if dtype == "int":
                assert all(float(x).is_integer() for x in s), f"{t['name']}.{name} not integer"
            elif dtype == "float":
                assert s.map(lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)).all(), f"{t['name']}.{name}"
            elif dtype == "bool":
                assert s.map(lambda x: isinstance(x, bool) or str(x) in ("True", "False")).all(), f"{t['name']}.{name}"


@pytest.mark.parametrize("study", STUDIES, ids=lambda p: p.name)
def test_wiki_data_block_in_sync(study):
    if not D.OWNER:
        pytest.skip("datasets.OWNER not set yet")
    spec = D.load_spec(study)
    tables = {t["name"]: D.build_table(spec, t) for t in spec.TABLES}
    assert D.sync_wiki(spec, D.OWNER, tables, check=True), \
        f"run: python -m astrolab datasets {study.name} --wiki"
