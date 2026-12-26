import json
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from unittest import TestCase

from math_explorer.engine import Invalid, analyze, compile_library, load, replay
from math_explorer.workflow import evaluate, fingerprint, integrate, verify_run, write_run
from math_explorer.view import render
from math_explorer.sweep import discover, evaluate as poly_value, instantiate, sample, DEFAULT
from math_explorer.rencheck import WORD
import planner

LIB = Path(__file__).resolve().parents[1] / "exploration/jones/library.json"


def item(label, head, *need, state="input"):
    return {"id": label, "then": head, "if": list(need), "status": state,
            "reason": label, "source": "test", "test": "stress", "query": "sample"}


def model(items):
    return {"sorts": {}, "goal": "z", "items": items,
            "predicates": {k: {"types": [], "meaning": k} for k in "abcdefz"}}


class EngineTests(TestCase):
    def test_cycle(self):
        lib = model([item("az", "z", "a"), item("za", "a", "z")])
        self.assertEqual(analyze(lib)["state"], "no_viable_route")
        lib["items"].append(item("candidate", "a", state="open"))
        out = evaluate(lib)
        self.assertEqual(out["state"], "conditional")
        self.assertTrue(out["groups"][0]["single_equivalent"])
        self.assertRaises(Invalid, replay, compile_library(lib), "z", ["candidate", "az"])
        self.assertRaises(Invalid, replay, compile_library(lib), "z", ["za", "az"])

    def test_unsupported_and_conflicting(self):
        lib = model([item("a", "a", state="open"), item("az", "z", "a"),
                     item("ac", "c", "a"), item("ruled-out", "c", state="refuted")])
        out = evaluate(lib)
        self.assertEqual(out["state"], "no_viable_route")
        self.assertEqual(out["claims"]["z"]["plans"][0]["conflicts"], ["ruled-out"])
        lib["items"][0]["status"] = "input"
        self.assertRaises(Invalid, analyze, lib)

    def test_scope(self):
        lib = model([item("start", "v int"), item("step", "w ?q", "v ?q")])
        lib["sorts"]["rings"] = ["int", "mod"]
        lib["predicates"].update({s: {"types": ["rings"], "meaning": s} for s in ("v", "w")})
        lib["goal"] = "w mod"
        self.assertEqual(analyze(lib)["established"], ["v int", "w int"])
        lib["goal"] = "w complex"
        self.assertRaises(Invalid, analyze, lib)

    def test_guardrails(self):
        for rows in [[item("blank", "z", state="open")],
                     [item("dup", "a"), item("dup", "b")],
                     [dict(item("e", "a"), source="")],
                     [item("loop", "z", state="checked")]]:
            self.assertRaises(Invalid, analyze, model(rows))
        self.assertRaises(Invalid, analyze, model([item("start", "a")]), budget=0)

    def test_candidate_review(self):
        lib = model([item("a", "a")])
        sub = dict(item("az", "z", "a", state="candidate"), author="A")
        pending = integrate(lib, sub)
        self.assertEqual(analyze(pending)["state"], "conditional")
        review = dict(submission_id=fingerprint(sub), library_id=fingerprint(lib),
                      verdict="accept", reviewer="B", evidence="test review")
        self.assertEqual(analyze(integrate(lib, sub, review))["state"], "derived")
        self.assertRaises(Invalid, integrate, lib, sub, dict(review, reviewer="A"))
        self.assertRaises(Invalid, integrate, lib, dict(sub, reason="changed"), review)
        self.assertRaises(Invalid, integrate, lib, sub, dict(review, library_id="old"))

    def test_differential_against_first_planner(self):
        random = Random(713)
        for trial in range(150):
            nodes = list("abcdefz")
            facts, candidates = ["a"], list("bcd")
            rules = [{"if": random.sample(nodes, random.randrange(1, 4)), "then": random.choice(nodes)}
                     for _ in range(12)]
            rows = [item("base", "a")] + [item(c, c, state="open") for c in candidates]
            rows.extend(item("edge" + str(i), r["then"], *r["if"]) for i, r in enumerate(rules))
            result = analyze(model(rows))
            self.assertEqual([frozenset(p["missing"]) for p in result["claims"]["z"]["plans"]],
                             planner.minimal_sets("z", facts, candidates, rules), trial)

    def test_cannot_redefine_an_existing_term(self):
        lib = model([item("a", "a")])
        sub = dict(item("ab", "b", "a", state="candidate"), author="explorer",
                   introduce={"predicates": {"a": {"types": [], "meaning": "different"}}})
        self.assertRaises(Invalid, integrate, lib, sub)

    def test_new_vocabulary_does_not_settle_old_goal(self):
        folder = LIB.parent
        lib = load(LIB)
        sub, review = load(folder / "transfer.json"), load(folder / "review.json")
        r = analyze(integrate(lib, sub, review))
        self.assertIn("twists", r["established"])
        self.assertNotIn("twists", analyze(integrate(lib, sub))["established"])
        self.assertEqual(r["claims"][r["goal"]], analyze(lib)["claims"][lib["goal"]])

    def test_jones_replay(self):
        lib = load(LIB)
        result = evaluate(lib)
        self.assertEqual(result["state"], "conditional")
        self.assertEqual(len(result["groups"]), 6)
        self.assertEqual(len({g["class"] for g in result["groups"]}), 4)
        self.assertEqual(sum(g["single_equivalent"] for g in result["groups"]), 3)
        self.assertEqual(len(result["tasks"]), 7)
        self.assertNotIn("detect Jones", result["established"])
        self.assertIn("certificate Jones", analyze(lib, without=["rarity"])["established"])
        self.assertNotIn("certificate Jones", analyze(lib, without=["rarity", "degree-barrier"])["established"])
        with TemporaryDirectory() as tmp:
            write_run(tmp, lib, result)
            self.assertEqual(verify_run(tmp)["state"], "conditional")
            p = Path(tmp) / "report.json"
            p.write_text(json.dumps(dict(result, state="derived")))
            self.assertRaises(Invalid, verify_run, tmp)
        self.assertNotIn("<script>", render(dict(result, title="<script>")))


class LawTests(TestCase):
    def test_synthesis(self):
        self.assertEqual(instantiate(DEFAULT, 3), WORD)
        pattern = discover()
        law, = pattern["laws"]
        self.assertEqual((law["root"], law["G_multiplier"], law["DF_multiplier"]), (-2, 3, (0, 2)))
        for k in (-6, -2, -1, 4, 9):
            ev = sample(DEFAULT, k)
            self.assertEqual(ev, {key: [poly_value(p, k) for p in values]
                                  for key, values in pattern["polynomials"].items()})
            for f, g, df in zip(ev["F"], ev["G"], ev["DF"]):
                for x in (*f, 3*g[0]-2*df[1], 3*g[1]+2*df[0]):
                    self.assertEqual(x if k == -2 else x % (k+2), 0)

    def test_holdout_family(self):
        pattern = discover([-2, [-1], -2, 4, [5], 4])
        self.assertEqual([a["root"] for a in pattern["laws"]], [2])
        self.assertRaises(ValueError, discover, [-2, [1], [2]])
