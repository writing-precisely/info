# info
Research on methods of unambiguous forms of information delivery

# Git Worktree Layout for Source and Published Site

The project uses two Git worktrees:

```text
myproject/
├── .repo/        # shared bare Git repository
├── .venv/        # Python environment (not versioned)
├── workspace/    # main branch: Sphinx sources
└── site/         # publishing branch: generated HTML
```

The purpose of this arrangement is to keep the project directory tidy while maintaining a strict separation between source files and generated publication files.

## Initial setup

Create the project directory:

```bash
mkdir myproject
cd myproject
```

Clone the GitHub repository as a bare repository:

```bash
git clone --bare git@github.com:USER/REPOSITORY.git .repo
```

Create the source worktree from `main`:

```bash
git --git-dir=.repo worktree add workspace main
```

Create an empty orphan `publishing` branch and its worktree:

```bash
git --git-dir=.repo worktree add --orphan -b publishing site
```

The resulting structure is:

```text
myproject/
├── .repo/
├── workspace/
└── site/
```

## Python environment

The site is built with [Sphinx](https://www.sphinx-doc.org/) and the
[Breeze](https://pypi.org/project/sphinx-breeze-theme/) theme. Their exact
versions are pinned in `workspace/requirements.txt` and tested with Python 3.14.

Create the environment in `myproject/`, beside the two worktrees, so that it is
never committed to either branch:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r workspace/requirements.txt
```

Activate it again with `source .venv/bin/activate` in every new shell before
building.

## Normal source workflow

Work inside `workspace/`:

```bash
cd workspace
```

Edit the Sphinx sources, then commit and push normally:

```bash
git add -A
git commit -m "Update articles"
git push
```

`workspace/` is checked out on the `main` branch.

## Building the site

The sources and the Sphinx configuration are kept apart inside `workspace/`:

```text
workspace/
├── conf/sphinx/        # Sphinx configuration (conf.py)
├── source/             # reStructuredText sources
└── requirements.txt    # pinned Python dependencies
```

With the environment active, build the HTML from `workspace/` straight into the
`site/` worktree:

```bash
sphinx-build -b html -c conf/sphinx source ../site
```

Sphinx rebuilds only the pages that changed. Add `-E` to rebuild every page:

```bash
sphinx-build -E -b html -c conf/sphinx source ../site
```

Sphinx adds and overwrites files in `site/` but never deletes them. When a
source page is removed, delete its HTML from `site/` too, so that the next
publication drops it.

Conceptually:

```text
workspace/                    site/
   main                     publishing
     │                          ▲
     │      sphinx-build        │
     └──────────────────────────┘
```

## Publishing

After generating the HTML:

```bash
cd ../site

git add -A
git commit -m "Publish site"
git push -u origin publishing
```

The `-u` option is required only on the first push. Subsequent publications can use:

```bash
git push
```

Configure GitHub Pages to publish from the root of the `publishing` branch.

## Important points

* `main` contains the Sphinx source material.
* `publishing` contains only generated website files.
* Do **not** merge `main` into `publishing`.
* The two branches have independent purposes and may have independent histories.
* `myproject/` itself is not a worktree. It is only a container for `.repo/`, `workspace/`, and `site/`.
* Commands using `--git-dir=.repo` are normally needed only when operating from `myproject/`.
* Inside `workspace/` or `site/`, ordinary Git commands work normally.
* Use `git add -A` when publishing so that deleted generated pages are also removed from the `publishing` branch.

## Day-to-day workflow

```text
1. cd myproject/workspace
2. Edit source material.
3. Commit and push changes to main.
4. Build Sphinx HTML into ../site.
5. cd ../site
6. Commit generated changes.
7. Push publishing.
```

In short:

```text
edit source
    ↓
commit main
    ↓
build
    ↓
commit publishing
    ↓
publish
```

# Open Issues

Issues found while developing the term lattice. Each entry stays here until an
update resolves it; then it moves to *Resolved* with the version that solved it.

## Convention 696 (Local Information Storage Model)

* **Definition of *contributes*.** The facet is used throughout but not yet
  defined. Open case: a term with no target (Token, Stable).
* **Method inputs.** A method cannot declare what it receives
  (e.g. `Attribute Instance: Add` called with a given value).
* **Replacing a value.** `Attribute Instance: Add` stops at an existing
  signature; no method replaces a value.
* **Words right of the colon in steps.** May the action part use only words
  found in the definitions, or any ordinary language
  (e.g. "many-to-many relation")?
* **Intro paragraph** predates the facet model.

## Practice 681 (Lab69)

* **Configuration settings.** Work out the list of settings the configuration
  file should hold and how to group them (planned next). The configuration
  file is now a Keel file (practice 277).
* **Name of the configuration file.** Practice 681 no longer names it. Its
  former name, `.lab69`, is also the extension of attribute files.
* **Error reporting** (separate investigation). An invalid instance is now only
  ignored. Findings so far:
  * report only instances that begin with a valid signature;
  * a report refers to the data catalog, the attribute and the signature;
  * no line numbers: they move with every change;
  * a report needs an error type, which needs its own catalog and a relation
    catalog;
  * duplicates of one report and removal after a fix are undefined.
  * suspected problem to report: several attribute instances with one
    signature in one attribute. All of them are invalid; a report would point
    to the conflict.
* **Methods.** Lab69 inherits generic methods from 696 and implements its own
  where a concrete value changes a step. Order: read (record set, record,
  attribute, value), create, update (configuration file, attribute, attribute
  instance, record), delete (data library, data catalog, record set, record,
  attribute, attribute value). A deletion that would break a relation is
  stopped.
  * Read drafted: 696 has Attribute, Value, Record and Record Set: Read.
    Methods show how terms interact; static details (encoding, lines,
    characters) belong in the definitions, so Lab69 inherits Attribute: Read.
  * Open: values are not checked against their data type on read; Lab69 has
    no method yet for finding a data catalog through the configuration files;
    what stopping on an invalid attribute means for the record being read.

## Keel term lattice (perspective 580, proposition 313, convention 325, convention 162, practice 277, practice 804)

* **Extension boundary.** `Extension Boundary (conv. 325)` was marked "draft"
  in the previous version and carries a REVIEW note.
* **Configuration setting names.** `Keel Configuration (pr. 277)` lists the
  kinds of settings but not their names; until a revision defines them, a
  producer and a consumer agree on the names themselves.
* **Comparing names.** Neither convention 325 nor practice 277 says whether two
  names that differ only in case, or in Unicode normalization, are the same
  name.
* **Examples section.** Practice 277 has an *Examples* section, which is not
  among the sections that practice 715 prescribes.

## Case studies

* A `date` attribute holding `20270132`: a valid attribute instance whose
  value its data type rejects.

## Resolved

* **Convention 696 — links to Conforming Practice** (proposition 543, 1.1).
  Propositions no longer define terms, so there is no `Conforming Practice`
  term to link; proposition 543 describes conforming practices in its
  statement, and 696 keeps the words in plain text.
* **Practice 277 — invalid lines** (0.1, unreleased). A reader leaves out a line
  that raises an error and reads on; it returns the parse status *parsed with
  errors* with the number and the content of every such line.
* **Practice 277 — default layer** (0.1, unreleased). A Keel file is read at
  layer 2 unless its producer and its consumer agree on layer 1.
* **Practice 277 — invisible differences** (0.1, unreleased). A line that holds
  only whitespace is a blank line, and the last line of a file may end without
  a line end.
* **Practice 277 — third-level separator** (0.1, unreleased). Dropped: the
  plain shape already spells every record of layers 1 and 2.

* **Practice 681 — readable name in two places** (0.4, unreleased). The
  configuration file of the data catalog always prevails.
* **Practice 681 — purpose** (0.4, unreleased). States what Lab69 stores, what
  it implements, its vocabulary, capacity and uses.
* **Convention 696 — deleting referenced data** (0.5, unreleased). A record
  whose signature a relation attribute holds, and a data catalog that is a data
  source, must not be deleted.
* **Practice 681 — existing Lab69 data** (0.3). Nothing worth keeping
  depends on `dqpb`; the practice follows the new vocabulary and carries no
  compatibility rules for older libraries.
* **Convention 696 — tokens read as numbers** (0.5, unreleased). The signature and
  attribute code vocabularies and data catalog names must contain no digits.
* **Practice 681 — token vocabulary** (0.3). One vocabulary for
  signatures, attribute codes and catalog names: `bcdfhjknpstv` (no digits, no
  vowels, no look-alikes). Capacity: 1,728 attribute codes, 20,736 catalog
  names, about 8.9×10¹² signatures.
* **Practice 681 — predefined catalog names** (0.3). All catalog names
  are random; `.lab69` (YAML) names the attribute and registry catalogs and is
  the only predefined data of a library. Since 0.4 (unreleased) the
  configuration file is a Keel file and names the attribute catalog; practice
  681 no longer defines a registry catalog.
* **Practice 681 — hidden characters** (0.3). Attributes must not begin
  with a byte order mark; an instance ending with a CR is invalid.
* **Practice 681 — duplicate signatures** (0.3). Every attribute instance
  that shares its signature with another in the same attribute is invalid; none
  is accepted.
* **Practice 681 — stray items** (0.3). Only directories named as data
  catalogs and files named as attributes are read; everything else is ignored.
* **Practice 681 — last line** (0.3). The last line of an attribute may
  end without a line feed.
