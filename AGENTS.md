# Instructions for AI agents

Read [`README.md`](README.md), [`ORIENTATION.md`](ORIENTATION.md) and
[`AI-USE.md`](AI-USE.md) first. This file is the short version of the rules.

- **Delivery.** Never push to `main`. Push a branch named `claude/<topic>` and let
  the owner open and merge the pull request. Pushing directly to the `output`
  branch is allowed (figures, rendered notebooks and narrated pages only) and is disclosed in
  `AI-USE.md`. Commit as `Claude <claude@anthropic.invalid>`.
- **Before committing markdown:** `npm install katex mathjax-full` once, then
  `PYTHONPATH=src python3 -m ozlib.check_md_math analysis supplement notebooks talks README.md ORIENTATION.md AI-USE.md AGENTS.md GLOSSARY.md references`.
  Notebooks: `PYTHONPATH=src python3 -m ozlib.check_notebook_math notebooks`.
  Ladder: `PYTHONPATH=src python3 -m ozlib.check_abstracts analysis` (README entry
  = the note's title blockquote, word for word) and
  `PYTHONPATH=src python3 -m ozlib.check_index analysis` (every labelled result
  and open item has a row in `analysis/INDEX.md`).
- **Math in markdown:** GitHub conventions as described in the docstring of
  `src/ozlib/check_md_math.py` (inline math in backtick-dollar form, display math
  in fenced `math` blocks).
- **Output paths:** write every generated file through `ozlib.utils.output_path`
  (and `docs_path` for the `output` branch). No hardcoded paths, no `shutil.copy2`.
- **Never commit:** copyrighted PDFs (link to arXiv, the publisher or ResearchGate
  in `references/bibliography.md`), unpublished drafts, personal or admin files.
  The one exception is a talk in `talks/` that the owner has decided to include
  (slides as images, transcript, recording), each with a `NOTICE.md` saying what
  is Oziewicz's and that it is outside the repository licences. Never add the
  PDF itself.
- **Narrated pages** go to `narrated/` on `output`; they are published only when
  their SHA-256 is listed in `talks/narrated.sha256` on `main` (see
  `talks/npa2009/README.md`). Publish only a page the owner has checked.
- **Claims about Oziewicz's papers** are interpretations. Say which paper and
  which statement, and do not present a summary as verified fact about the paper.
- **Proved, then exact, then numerical** (decided 3 December 2026). What a note relies on
  and what follows from definitions is proved in Lean (below), stated as generally as it
  holds (any module, any commutative ring), with its reading of Oziewicz's text said in
  words. Computer algebra (SymPy, FriCAS, Maple, Sage) is for quick checks before a proof,
  exploration, examples, side conditions and large expansions; say which system. Mark
  anything numerical as numerical. A derivation or review by Claude is a proposal until
  one of these checks confirms it.
- **Maple 2022 is available** on the owner's server: in a chat started from the Claude
  desktop app, through the `run_maple` tool (skill `research:maple`). Use it where it
  suits a check better than SymPy, or for an independent check (its DifferentialGeometry
  package was compared with the scripts in `supplement/cartan_calculus_in_sympy.md`
  §13.4). Keep a Maple script in `src/` as `*.mpl`, print a summary line it can be judged
  by (`CHECKS n`, `FAILURES []`), and record the Maple version and date of the run with
  the result. CI cannot run Maple.
- **SageMath 10.10 is available** on the same server, through the `run_sage` tool (skill
  `research:sage`), under the same rules: a script in `src/` as `*.sage`, a
  `CHECKS n` / `FAILURES []` summary, and the Sage version and date of the run
  recorded with the result (example: the
  Clifford cross-check of `supplement/cartan_calculus_in_sympy.md` §13.5). Note that
  `CliffordAlgebra(Q)` sets `v^2 = Q(v)`, so its anticommutator is `Q.matrix()`, twice
  `Q.Gram_matrix()`. CI cannot run Sage.
- **Lean 4.36.0 with Mathlib v4.36.0** is available on the same server, through the
  `run_lean` and `lean_build` tools (skill `research:lean`). Proofs live in the `lean/`
  project (pins in `lean-toolchain`, `lakefile.toml`, `lake-manifest.json`; never run
  `lake update`). A theorem is a recorded result only when `lean_build` of the pushed commit
  returns `ok` and `lean/Axioms.lean` shows at most `propext`, `Classical.choice` and
  `Quot.sound`; cite the commit, versions, date and build log, and say in words what the
  Lean statement says. CI cannot build Lean.
- Drop version suffixes from filenames. Code is for verification and graphics only.
