# Quarto Reports and Breaking a Report into a Script Pipeline

Date: 2026-12-03

Instructor: Daniel Chen

Demo repository: [2026-12-03-quarto-pipelines](https://github.com/chendaniely/2026-12-03-quarto-pipelines)

## Summary

The session began with a template repository that holds a single Quarto report, `report.qmd`, together with a `references.bib` file. Students copied the template, cloned it and tried to render the report. The render failed because the project had no Python environment. The instructor turned the folder into a `uv` project with `uv init --bare`, listed the dependencies in `pyproject.toml` and ran `uv sync`. After that, `uv run quarto render report.qmd` produced both an HTML and a PDF report. Along the way he explained that Quarto runs every language except R through Jupyter.

The first half then walked through the Quarto features the report uses. The YAML front matter sets the output formats and the table of contents, and a `--to` flag on the command line overrides it. Sections, tables and figures get labels with the strict prefixes `sec-`, `tbl-` and `fig-`, and the text refers to them with `@`. Citations come from BibTeX keys in `references.bib`, and a `{#refs}` div places the reference list. Inline code puts computed numbers into sentences so they are never hard-coded. Child documents are pulled in with `{{{< include >}}}`, which literally copies and pastes the file into the main document. A `_quarto.yml` file makes the folder a Quarto project, so every command runs from one agreed working directory: the project root.

After the break, the class started the pipeline topic. The loading code moved out of the report into `get_data.py`, and the cleaning code moved into `clean_data.py`. Both scripts are command-line tools built with `click`, each with `--input` and `--output` options, and each script's output becomes the next script's input. The report now only reads `clean.csv`. The instructor framed this as building a computational graph, or DAG. When one step changes, only the steps downstream of it need to run again. Independent steps can run in parallel, and data validation checks can sit at each step. The cost is that the report no longer builds with one command, so the run order has to be documented. That problem leads into next class's material on pipelines, which was not reached.

## Key takeaways

- A Python Quarto project needs its dependencies declared in `pyproject.toml` (including `jupyter`) and installed with `uv sync` before `uv run quarto render report.qmd` will work.
- Cross-reference labels must start with exactly `sec-`, `tbl-` or `fig-`, with a dash rather than an underscore, and are referred to in the text as `@label`.
- Never hard-code a computed number in the report text; use inline code such as `` `{python} len(penguins)` `` so the number updates when the data does.
- `{{{< include file.qmd >}}}` copies and pastes a child document into the parent, so paths inside it are relative to the main report and a child should not have its own YAML header.
- Agree with your team to run every command from the project root, and mark the project with a `_quarto.yml` file.
- Refactor the report's code into scripts that take an input and save an output, so the report only loads small precomputed results and renders quickly.
- Chained scripts form a computational graph (a DAG): fix one step and you rerun only what is downstream of it, and you must document the order the steps run in.

## Knowledge Points

### 1. Starting from a template repository

*00:00:03–00:04:46*

- **The starting task**: a link in Slack points to a repository pre-populated with a Quarto file, a placeholder for your actual report. Students copy it into their own account, clone it, and try to render it. "A lot of things missing, but that's part of the point."
- **Template repositories**: a repository becomes a template through **Use as template** in its GitHub settings. A template lets you create and pre-populate a folder structure for new projects.
- **Template vs. fork**:
  - You can't really fork your own repositories, but you can use your own templates.
  - A fork is typically for working on a collaborative software project. A template is for starting a new, non-software project like an analysis.
- **What's in it**: `report.qmd` and `references.bib`, and very little else. The report stands in for whatever you write in the group project or the individual assignments.

### 2. Making the report run: turning the folder into a `uv` project ([45.2 Introduction to Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#introduction-to-quarto))

*00:04:46–00:10:50*

- **The render command**: for a Python project managed by `uv`, the command is `uv run quarto render report.qmd`. For R-based projects, `quarto render` alone is typically enough.
- **Why it failed**: nothing in the folder set it up as a `uv` project, so the Python that Quarto found had no Jupyter. Running plain `quarto render` fails the same way. Depending on how Python is installed on your machine, the default Python may not have what the report needs.
- **Know your toolset**: MDS uses `uv` for Python, but your future workplace might use Conda, Pyenv or Pixi. These are all ways to manage a Python installation and its environment, and `uv` is not the only answer.
- **Setting it up**:
  - `uv init --bare` creates a `pyproject.toml`.
  - A first `uv sync` creates the `.venv` folder but installs nothing, because no dependencies have been listed yet.
  - Add the report's packages to `pyproject.toml`. In the demo these were `click`, `jupyter`, `matplotlib`, `palmerpenguins`, `pandas`, `pointblank` and `scikit-learn`. `pandas` is technically pulled in by `palmerpenguins`, but listing it is fine. Your validation and modelling packages may differ; for example, `statsmodels` would have worked for this model too.
  - A second `uv sync` resolves the packages, writes `uv.lock` and installs from it.
- **Version constraints**: by default the dependencies get `>=` constraints, and that choice has consequences. You will use this more formally in DSCI 524, the packaging course.
- **Lock file vs. `pyproject.toml`**: `pyproject.toml` lists your direct dependencies. The lock file pins every dependency down the entire chain.
- **`.venv` and Docker**: locally, the environment lives in `.venv`. In the Docker container the environment is built in a different folder through environment variables; the course notes explain why.
- **Jupyter is the engine**: Quarto executes every language other than R through Jupyter. Jupyter sends the code to the language, captures the output and returns it to Quarto. That is why `jupyter` must be installed.

### 3. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Two formats from one command**: the render produced both `report.html` and `report.pdf`, rendering the document twice. That is because the front matter lists two formats under `format:`: `html` and `typst`.
- **`--to` overrides the YAML**: commands in some students' READMEs pass `--to html`, `--to typst` or `--to pdf`, which is fine. The flag overrides the `format:` section. Setting default formats in the YAML keeps the command itself simpler.
- **Per-format options**: each format has its own options. The demo sets `toc: true` under both `html` and `typst`, which forces a table of contents into the PDF as well.
- **`_brand.yml`**: a related Quarto feature. This special file specifies colours, logos and fonts, and Quarto applies most or all of them to your document. It is a quick way to follow personal or company brand guidelines.

### 4. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Section labels**: each header in the demo carries a label in curly braces, such as `# Introduction {#sec-intro}`.
- **Why label sections**: Quarto numbers the sections for you, so text like "in Section 4.6.3" stays correct when you insert a new section earlier. Renumbering by hand, even with find-and-replace, would also clobber the existing 4.6.4 references.
- **Anchors**: in HTML, a label becomes an anchor. That is the extra piece in a URL that lets a link jump straight to a section of a page.
- **Referring to a label**: every cross-reference begins with `@` followed by the label, for example `@sec-data`.
- **Strict prefixes**: sections use `sec-`, figures use `fig-`, tables use `tbl-`.
- **Spaces in auto labels**: you can sometimes get away with an automatic label taken from the header text, but a space in the header breaks it. An explicit label is safer.

> [!WARNING]
>
> The prefix must be written exactly: `sec-` with a dash, not `sec_` with an underscore, and `fig`/`tbl`/`sec` rather than words like `figure`. Quarto will not work it out. An underscore simply won't work.

### 5. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **`references.bib`**: the reference file holds BibTeX entries. The demo cites the Palmer Penguins data, pandas, scikit-learn and matplotlib. At a minimum, cite your data set's source. You don't have to cite every package you use.
- **BibTeX entries**:
  - An entry begins with its type, such as `@article`; other types exist too.
  - The first word inside the braces is the citation **key** (e.g. `gorman2014`). You may change it, and you may fill in missing metadata.
  - To get an entry, look the work up on Google Scholar, click the citation button, choose BibTeX and copy the result.
- **Wiring it up**:
  - Add `bibliography: references.bib` to the front matter.
  - Cite with `@key` in the text; the key and the `@` reference must match.
  - Place the list explicitly with a references section at the bottom (in the demo, `# References {.unnumbered}` followed by a `::: {#refs}` div). Without it, some output types just add the references at the very end. Placing it yourself matters when an appendix should follow the references.
- **Why manage citations this way**: different venues want different citation styles, such as author–year ("McKinney, 2010") or bracketed numbers. Quarto can switch styles (MLA, Chicago and so on) without you editing any text, because everything comes from the BibTeX file.
- **In the HTML output**: the rendered HTML shows a side table of contents, linked citations, and hover previews.

### 6. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Labels on code chunks**: for a table or figure produced by code, you probably already have a caption. Add a `label` option to the chunk: `#| label: tbl-species` with `#| tbl-cap: ...`, or `#| label: fig-fit` with `#| fig-cap: ...`. Figures are covered in [45.7 Figures](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#figures).
- **Why the prefix matters here too**: Quarto uses `tbl` or `fig` to decide whether the reference reads "Table 1" or "Figure 1".
- **A reference is just raw text**: `@tbl-species` inserts only "Table 1". If you want parentheses, write them yourself, as the demo does with `(@tbl-species)`. Inside a sentence ("as in Table 1") you leave them off.
- **Navigation**: in HTML and many other formats, references are clickable links, and Quarto HTML shows a preview on hover.
- **Equations**: equations can be labelled too, with `eq-`. All of this supports technical writing, which is what Quarto is: a technical publishing platform.

### 7. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **The problem**: if you calculate the number of penguins and type 344 into the text, the report goes out of date when the data updates. The instructor admits he sometimes hard-codes numbers in practice, but this class shows you all the ways.
- **Syntax**: a single backtick marks code in Markdown. Starting it with a language in curly braces runs it inline, as in `` `{python} len(penguins)` ``. This works for R, Python and Observable JS. It is a big difference from plain Jupyter notebooks.
- **Formatting the value**: you don't want seven decimal places of an AUC in a sentence. Format the value inline, for example with a Python f-string or, as the demo does, `` `{python} round(r2, 2)` ``. In the demo, the count rendered as 333 (after `dropna()`), and that 333 comes from code that actually ran.
- **Precompute what you reference**: the report still runs top to bottom. To quote an R² in an abstract at the top, the value must already be computed and loaded before that point.
- **The course's extreme version**: save every number you need (for example with `pickle`) and start the report with a series of loads. That is deliberately extreme; in practice you know the rule and when you're breaking it.
- **Keep inline compute light**: small calculations such as `len(penguins)` are fine inline. Never put heavy computation in the report, such as full cross-validation or loading a million-row data set when a summary table will do.
- **The typo test**: you should not have to rerun a three-hour analysis just to fix a misspelled word in the report.

> [!WARNING]
>
> Putting real computation back into the report "completely negates" the point of refactoring it out. The report should load small precomputed results, so rendering stays fast.

### 8. Child documents with `include` ([45.13 Strategies for collaborative writing with Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#strategies-for-collaborative-writing-with-quarto))

*00:31:10–00:39:45*

- **Why split a report**:
  - With several authors, the constant fight is merge conflicts and separating one person's work from another's.
  - A 10,000-line file is scary to flip through, even if it is all text.
  - Smaller files help collaboration and version control, and help you focus on one section without editing unrelated text.
- **How**: the introduction text moved into its own file, `intro.qmd`. You can number such files if you like. Rendering at that point showed the introduction gone from the report. The parent then pulls it back in with the include shortcode: `{{{< include intro.qmd >}}}`.
- **Shortcodes**: `{{{< ... >}}}` are commands Quarto runs. `include` comes built in, other shortcodes embed things like YouTube videos, and you can write your own.
- **Include is copy-paste**: Quarto finds the file, pastes its text in place, and then renders. It does not go to the child, run its code, and bring back the output. The rendered report looks exactly the same as before.
- **Other uses**:
  - Making a repository's README identical to the front page of a Quarto website.
  - Writing a conference workshop schedule once and including it in every slide deck and page, so it only ever needs editing in one place.

> [!WARNING]
>
> Because include is copy-paste, relative paths inside a child document resolve from the main document, not from the child's folder. In a complicated folder structure, a child that loads data may not render on its own. Also leave the YAML header out of child documents: it gets pasted into the middle of the parent, and your mileage will vary in what Quarto does with it. The instructor admits he has not always been consistent about this, so don't copy his older examples.

### 9. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **The motivation**: the next step is refactoring code out of the report. In the group project the `.qmd` files may live in a `reports` folder, and once code leaves the report, file locations start to matter.
- **`cd` into the folder**: running `uv run quarto render` from inside `reports` works while everything is self-contained in one report. Once scripts are split across folders, you don't want to `cd` into every folder and back out.
- **The rule**: the team must document clearly where every command is run. Typically, every command runs from the root of the project.
- **IDE buttons guess**: the RStudio render button and similar buttons guess the working directory. Jupyter changes the working directory to the notebook's folder, so moving the file breaks its paths. One fix is to execute notebooks from the command line, which forces one working directory. The terminal is the common denominator that everything can run in.
- **`_quarto.yml`**:
  - When Quarto sees this file where you run commands, it treats that folder as the project root for finding files. This is how the course textbook's lecture files in subfolders can find each other.
  - The demo's file contains `project:` with `type: default`, which renders a single document. An empty `_quarto.yml` probably suffices for the project. This is why DSCI 521 had you create one.
- **Milestone 4 bonus**: an optional bonus exercise in milestone 4 turns the project into a website rather than a single document.
- **Why it matters for scripts**: your refactored scripts will save and load files. Everyone needs the same working directory so the code runs consistently and the files land in consistent places.

> [!WARNING]
>
> The render and preview buttons in RStudio and other IDEs can stop working in projects with folder structures. They may also work only in the IDE while the same render fails from the command line. Run from the terminal, from the project root.

### 10. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **The usual parts of a report**: getting data, cleaning it, visualising it, fitting a model, and reporting results. The demo model is technically wrong, with no train–test split, to keep the code short. For plots, the instructor mentioned `plotnine`, the Python version of ggplot2, which he would personally use.
- **First script**: the loading code moved into `get_data.py`, and its chunk was deleted from the report.
- **Making it a command-line tool with `click`** (from last class):
  - `import click`, a `main()` function, and the `if __name__ == "__main__": main()` guard.
  - Decorate `main` with `@click.command()` and `@click.option("--output", required=True, help="where penguins gets saved")`.
  - `main(output)` must accept the parameter. The instructor flagged forgetting this as the mistake he made last class.
  - The body is `penguins = load_penguins()` then `penguins.to_csv(output, index=False)`. Without `index=False`, pandas writes an extra index column into the CSV.
  - Chaining the two calls into one line would also be fine.
- **The report breaks**: rendering now fails with `NameError: name 'penguins' is not defined`. That makes sense, because the code that created `penguins` was taken out.
- **Running it**: `uv run get_data.py --output penguin.csv` writes `penguin.csv`.
- **What a pipeline is**: a sequence of things run in an order you choose. It is like running the document top to bottom, but you control what runs and when.

### 11. Chaining scripts: `clean_data.py`, inputs to outputs

*00:59:15–01:05:43*

- **Second script**: `clean_data.py` imports `click` and `pandas`. `main(input, output)` reads the input with `pd.read_csv(input)`, drops missing values, and writes the output with `index=False`.
- **Two options**: one decorator per option, `@click.option("--input")` and `@click.option("--output")`. Getting this wrong took a few tries live (see *What went wrong live*).
- **Run it after `get_data.py`**: `uv run clean_data.py --input penguin.csv --output clean.csv` reads the previous step's output and creates `clean.csv`.
- **The idea**: one script does its thing and saves a file, and the next script reads it as input. You are literally chaining inputs and outputs.
- **Shapes of steps**:
  - One input can produce many outputs, such as five figures, saved as separate files or into an output directory.
  - Some steps only consume. For example, an EDA script reads the clean data and writes exploratory output you want to keep.
  - Saving exploration code is worth it, because those results come up in meetings.
- **It's fine to start coarse**: all of a complicated cleaning process can live in one script, as long as you know its input (probably the raw data) and its output (probably one clean data set).
- **Parallel branches**: you can have several clean data sets, such as one with all columns for EDA and one for the model. That creates a parallel fork in your compute. Changing the cleaning script regenerates whatever later steps need.

### 12. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Execution order in the filename**: as files multiply, the folder becomes unruly. Prefixes such as `01_get_data.py` and `02_clean_data.py` make the order obvious. Folders also help, as covered in DSCI 521.
- **The README must still document the order**: this course requires the run order in your README, and the numbers help as well.
- **Tab completion**: with numbered files, typing `uv run 01` and pressing Tab fills in the rest. That saves typing, and the instructor noted that almost no one uses Tab.
- **Dragging files from Finder**: dragging a file into the terminal to get its full path works and is fine. It makes sense for `cd` into deep folders. For running a script right in front of you, typing a prefix and pressing Tab is easier, and you won't always have a GUI.

### 13. The report reads only what it needs

*01:08:43–01:12:25*

- **New first chunk**: the report now begins with a hidden chunk (`#| include: false`) that runs `penguins = pd.read_csv("clean.csv")`. It is named `penguins`, but the data comes from the clean CSV.
- **Load summaries, not raw data**: typically you load a small precomputed summary table. Something as simple as `value_counts()` can stay in the report. If it grows more complicated, move it to a script and load the result.
- **Benefits of separate scripts**:
  - When you need to fix something, it's obvious where the code lives.
  - You can work interactively in a REPL on that one script without disturbing the Quarto document.
  - Teammates can work in different files without merge conflicts.
- **The run order is now a chain**: get the data, then clean it, then render the report.
- **The deliverable hasn't changed**: the final report should be the same as in week one. Same text, same results, with the code moved out because it is more modular.
- **Side reports**: once clean data exists on its own, you can build other outputs from it. The instructor has written a separate missing-data report as another `.qmd` alongside the main one.

### 14. Intermediate files, formats and data folders

*01:12:25–01:16:05*

- **Not only CSVs**: this class uses CSV for inputs and outputs. In practice, and especially in Capstone, large files might use Parquet. Pickle files suit pandas columns holding things like dictionaries.
- **Models**: a modelling script's input is the data, and its output is a pickle or joblib object of the fitted model. The report loads the object and calls, for example, `model.score(...)` for R².
- **Computational graph**: when you fix the model, you rerun only what is downstream of it, not the cleaning upstream. If each step takes an hour, don't spend two hours of compute to fix one thing.
- **A habit worth forming**: any code you don't want to wait for, even thirty seconds while iterating rapidly, should move elsewhere and save its result. You are building your own cache.
- **Beyond flat files**: you could write to database tables instead. Purely intermediate results that no one else needs may not belong in the database, but the final clean data might.
- **Folder structure**: the data folder has original and final subfolders, and sometimes an intermediate one. The instructor sometimes uses `01_original`, `02_working`, `03_final`; the names don't matter. Intermediate files can be deleted and regenerated at will.

### 15. More commands to run, but each piece does one thing

*01:16:05–01:18:16*

- **Rendering is no longer one command**: rendering used to be a single `uv run quarto render report.qmd`, or the same thing through `docker compose`. Now you must first run every script that produces what the report needs.
- **Document all of it**: the trade-off is more commands, in exchange for much smaller, byte-sized pieces to fix or edit.
- **Same principle as functions**: a function should do one task, which DSCI 524 will cover more.
- **Git's own refactor**: the old `git checkout` switched branches, reset files and more, which confused people. It was split into `git switch` for branches and `git restore` for files, each with a clear job.

### 16. Validation at each step, parallel runs, and DAGs

*01:18:16–01:21:01*

- **Data validation belongs at each step**: this week's validation work need not all run at the end. Right after loading, check the row count (around 344) and the expected columns. After cleaning, check that no missing values remain.
- **Parallelism**: because steps are separate files, you can run them at the same time in another terminal, such as validation checks while the model fits. Workflow tools automate this, and that is where the course goes next week.
- **DAGs everywhere**: a computational graph, or directed acyclic graph (DAG), is like Git history. Git's branches are parallel work, and here the branches are parallel compute.
- **Closing reminder**: the one tricky part not shown is folders and subfolders. Everyone must run all code from the repository root rather than `cd`-ing around, or each person ends up with a different command.
- **Lab**: half the class had lab later the same day, Thursday, 2026-12-03.

## Not reached in class

- [47.1 Data analysis pipelines: the shell-script exercise](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#set-up-instructions)
- [47.2 Discussion](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#discussion)
- [48 Data analysis pipelines with GNU Make](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html)
- [48.1 GNU Make as a data analysis pipeline tool](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#gnu-make-as-a-data-analysis-pipeline-tool)
- [48.2 Makefile structure](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#makefile-structure)
- [48.3 Structure if you have multiple targets from a scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#structure-if-you-have-multiple-targets-from-a-scripts)
- [48.4 Finish off the Makefile!](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#finish-off-the-makefile)
- [48.5 PHONY targets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#phony-targets)
- [48.6 Improving the Makefile](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#improving-the-makefile)
- [48.7 Pattern matching and variables in a Makefile](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#pattern-matching-and-variables-in-a-makefile)

## Commands from class

### Cloning the template copy

```bash
cd ~/git
git clone git@github.com:chendaniely/2026-12-03-quarto-pipelines.git
cd 2026-12-03-quarto-pipelines
positron .                               # open the project in the editor
```

### First render attempt (fails)

```bash
uv run quarto render report.qmd          # fails: no Jupyter in this Python
quarto render report.qmd                 # same failure without uv
```

### Setting up the `uv` environment and rendering

```bash
uv init --bare                           # creates pyproject.toml
uv sync                                  # creates .venv, but installs nothing yet
# add the dependencies to pyproject.toml (click, jupyter, matplotlib,
# palmerpenguins, pandas, pointblank, scikit-learn)
uv sync                                  # resolves 130 packages, writes uv.lock, installs
uv run quarto render report.qmd          # renders report.html and report.pdf (via typst)
```

The render was repeated several times during the first half, after edits to the YAML options and after moving the introduction into `intro.qmd`.

### Running the pipeline, from the project root

```bash
uv run get_data.py --output penguin.csv
uv run clean_data.py --input penguin.csv --output clean.csv
uv run quarto render report.qmd
```

Each step reads the previous step's output. The report now loads only `clean.csv`.

### Committing the class code

```bash
git status
nano .gitignore                          # ignore Quarto's generated files
git status                               # report_files/ no longer listed
git add .
git commit -m "code from class"
git push origin main
```

The lines added to `.gitignore` were:

```
**_files/*
report_files/

/.quarto/
**/*.quarto_ipynb
```

### What went wrong live

- **Report wouldn't render in a fresh clone**: both `uv run quarto render report.qmd` and plain `quarto render report.qmd` stopped with:

  ```
  ModuleNotFoundError: No module named 'yaml'
  Jupyter is not available in this Python installation.
  ```

  Fixed by `uv init --bare`, listing the dependencies (including `jupyter`) in `pyproject.toml`, and running `uv sync`.
- **`uv sync` installed nothing at first**: the first run only created `.venv` ("Resolved 1 package"), because `pyproject.toml` had no dependencies yet. After the dependencies were added, the second `uv sync` installed 127 packages.
- **Report failed after the loading code was removed**:

  ```
  ----> 2 penguins = penguins.dropna()
  NameError: name 'penguins' is not defined
  ```

  Running `get_data.py` alone didn't help, because the report still never loaded any data. Fixed by moving the cleaning into `clean_data.py` and starting the report with a chunk that reads `clean.csv`.
- **`clean_data.py` options declared wrongly**: the first run failed with `TypeError: main() missing 1 required positional argument: 'output'`, so `--output` was never registered as an option. An attempt with `@click.options(...)` then failed with:

  ```
  AttributeError: options. Did you mean: 'option'?
  ```

  Fixed by declaring each option with its own decorator, `@click.option("--input")` and `@click.option("--output")`. "Each option is its own thing."

## Assignments

- [ ] This week's project milestone: refactor your report's code into scripts that read inputs and save outputs, and write your data validation checks. See the milestone page in the [student repository](https://github.com/UBC-MDS/DSCI_522_dsci-workflows_students).
- [ ] Optional: the milestone 4 bonus exercise that turns the project into a Quarto website instead of a single document.

---

- prompt: prompt-notes.md @ 420acc6
- prompt-hash: 7e4c2b128a1b
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md
- generated: 2026-12-04
