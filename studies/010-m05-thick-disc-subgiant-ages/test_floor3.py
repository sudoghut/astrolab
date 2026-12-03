"""Offline tests of R1-FLOOR3 (README 2.12, T-075)."""
import importlib.util
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))


def _import(name):
    spec = importlib.util.spec_from_file_location(f"study010f3_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


selaux = _import("selaux")
run = _import("run")
m0 = run.m0


def test_cell_terms_sum_to_ll():
    rng = np.random.default_rng(1)
    age = rng.normal(9.0, 1.5, 4000)
    err = np.abs(rng.normal(0.6, 0.1, 4000))
    C = run.Ctx(dict(run.PARAMS))
    model = run.onedim(C, age, err, True, f=1.0)
    th = np.array([9.0, np.log(1.5)])
    p = m0.mix_cells(C.grid, th, 1)
    assert abs(run.floor3_cell_terms(model, p).sum() - model.ll_p(p)) < 1e-6


def test_pileup_label():
    P = dict(run.PARAMS)
    flat = np.random.default_rng(2).uniform(9.35, 10.45, 11000)
    assert run.floor3_pileup(flat, P)["label"] == "no pile-up"
    spike = np.concatenate([flat, np.full(3000, 9.9)])
    assert run.floor3_pileup(spike, P)["label"] == "an age pile-up near 9.9 Gyr"


def test_mockstore_records_a_manual_continuation(tmp_path):
    s1 = selaux.MockStore(tmp_path, "key1", name="T", rule="r")
    s1.put(0, 0, {"x": 1}, 1.0)
    s1.release()
    s2 = selaux.MockStore(tmp_path, "key1", name="T", rule="r")
    try:
        assert s2.continued and not s2.resumed
        assert s2.resumes()[-1]["kind"] == "continued" and s2.resumes()[-1]["mocks_done"] == 1
    finally:
        s2.release()
