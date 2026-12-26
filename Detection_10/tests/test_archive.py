"""Exercise retrieval using small, disposable source trees."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from math_explorer.archive import build, search


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.dest = self.root / "index dir" / "cache?#.sqlite"

    def source(self, relative, text):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_tex_statements_and_proofs_are_distinct(self):
        path = "jones-round/sub/note.tex"
        self.source(path, r"""\begin{document}
% \begin{thm}[Phantom] No such theorem.\end{thm}
\section{The angle estimate}
\begin{lem}\label{small}
For a small angle use interpolation.
\end{lem}
\begin{thm}[Cyclotomic order]\label{bound}
The order of a primitive root is bounded.
\end{thm}
\begin{proof}[Proof of the lemma]Apply continuity.\end{proof}
\end{document}
""")
        stats = build(self.root, self.dest)
        self.assertEqual(stats["statements"], 2)
        self.assertEqual(search(self.dest, "phantom"), [])
        lemma = search(self.dest, "interpolation")[0]
        self.assertEqual((lemma["path"], lemma["line"], lemma["kind"]), (path, 4, "lemma"))
        self.assertIn("angle estimate", lemma["title"])
        theorem = search(self.dest, "cyclotomic order")[0]
        self.assertEqual((theorem["line"], theorem["proof_type"]), (7, "statement"))
        self.assertIn("primitive root", theorem["snippet"])
        self.assertNotIn("continuity", theorem["snippet"])
        proof = search(self.dest, "continuity")[0]
        self.assertEqual((proof["line"], proof["proof_type"]), (10, "proof"))
        self.assertNotIn("verified", theorem)

    def test_markdown_and_scope(self):
        self.source("unrelated/ignore.tex", r"\begin{thm}Unrelated.\end{thm}")
        self.source("jones-test/ignore.py", "Unrelated")
        self.source("prime-jones-distribution/review.md", """# Notes
~~~
**Theorem.** Phantom.
~~~
**Theorem 1.** The distances are even.
**Proof.** Sum the parities.
## Remaining gap
An isolated example defeats the transfer.
""")
        stats = build(self.root, self.dest)
        self.assertEqual((stats["files"], stats["statements"], stats["obstructions"]),
                         (1, 1, 1))
        self.assertFalse(search(self.dest, "unrelated phantom"))
        self.assertEqual(search(self.dest, "distances")[0]["line"], 5)
        hit = search(self.dest, "obstruction")[0]
        self.assertEqual((hit["kind"], hit["line"]), ("obstruction", 7))
        self.assertIn("isolated example", hit["snippet"])

    def test_controlled_terms_and_ranking(self):
        self.source("jones-01/a.md", "A code sample that illustrates a theory.\n")
        self.source("jones-01/b.md", "The Hamming distance is positive.\n")
        self.source("jones-01/c.tex", r"\begin{prop}Hamming distances are bounded.\end{prop}")
        self.source("jones-01/d.tex", r"\begin{prop}Hamming distances are bounded.\end{prop}")
        self.source("jones-01/e.md", "Many assignments give this answer.\n")
        build(self.root, self.dest)
        hits = search(self.dest, "discipline: coding theory")
        self.assertEqual([h["kind"] for h in hits], ["proposition", "discussion"])
        self.assertGreater(hits[0]["score"], hits[1]["score"])
        self.assertEqual(hits[:1], search(self.dest, "coding theory", 1))
        self.assertEqual(search(self.dest, "effect: amplification")[0]["path"], "jones-01/e.md")

    def test_rebuild_rollback_and_literal_input(self):
        path = self.source("jones-01/a.md", "Unique sample token.")
        with self.assertRaises(FileNotFoundError):
            search(self.dest, "sample")
        build(self.root, self.dest)
        self.assertFalse(search(self.dest, "!!!"))
        self.assertFalse(search(self.dest, "sample", 0))
        self.assertTrue(search(self.dest, 'x:"sample" OR ( * - {^'))
        with patch.object(Path, "read_text", side_effect=OSError("bad file")):
            with self.assertRaises(OSError):
                build(self.root, self.dest)
        self.assertTrue(search(self.dest, "unique"))
        path.write_text("Different contents.", encoding="utf-8")
        build(self.root, self.dest)
        self.assertFalse(search(self.dest, "unique"))
        self.assertTrue(search(self.dest, "different"))


if __name__ == "__main__":
    unittest.main()
