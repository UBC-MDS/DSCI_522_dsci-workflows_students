# Quarto Report Features, and Refactoring a Report into a Script Pipeline

Date: 2026-12-03

Instructor: Daniel Chen

## Summary

The session started from a template repository, [`chendaniely/2026-12-03-quarto-pipelines`](https://github.com/chendaniely/2026-12-03-quarto-pipelines), which holds a placeholder Quarto report (`report.qmd`) about Palmer penguins and a `references.bib`. Students copied the template into their own accounts, cloned it, and tried to render the report. It failed because the project had no Python environment. Quarto runs Python code through Jupyter, and nothing in the repository installed Jupyter. Daniel turned the folder into a `uv` project, listed the report's dependencies in `pyproject.toml`, ran `uv sync`, and the report then rendered to both HTML and PDF.

The first half of the class walked through the Quarto features in that report, from [chapter 45 of the textbook](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html):

- output formats and the table of contents in the YAML front matter
- cross-references using `sec-`, `fig-` and `tbl-` labels
- citations from a BibTeX file
- inline code, so numbers in sentences come from computation rather than being typed in
- child documents through Quarto's `include` shortcode
- the `_quarto.yml` file, which makes a folder a Quarto project with one consistent working directory

The point Daniel kept returning to was where commands are run from. Everyone on a team should run everything from the root of the project.

After the break, the class began [chapter 47's data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines). The report's data-loading and data-cleaning code moved into two `click` command-line scripts, `get_data.py` and `clean_data.py`. Each script reads an input file and writes an output file, and the report now only reads the final `clean.csv`.

As a result, rendering is no longer a single command. It is a chain of commands that must run in order. Daniel framed this chain as a computational graph, or DAG: when one step changes, only the steps downstream of it need to rerun. Next week's workflow tools will automate running that graph.

## Knowledge Points

### 1. Starting from a template repository

- **Template repository**: Daniel created the starting repository using the *use as template* setting on GitHub. Students then copied it into their own accounts and cloned it.
  - A template exists to pre-populate a folder structure for a new project.
  - **A template is not a fork.** You cannot fork your own repositories. A fork is meant for working on a collaborative software project, and an analysis like this is not a software project.
- **The starting repository** was almost empty: a placeholder `report.qmd` and a `references.bib`. Treat the report as a stand-in for your own group project or individual assignment report.

### 2. Making the report run: setting up a `uv` project

- **Rendering a Python report**: the command is `uv run quarto render report.qmd`.
  - An R-only project would typically need just `quarto render`.
  - A Python project needs the right Python environment, so the command is prefixed with `uv run`.
- **Why the first render failed**: the project was not set up for `uv` at all.
  - Plain `quarto render` also failed, because the default Python on the machine did not have what the report needs.
  - Be mindful of which tool set a project uses. MDS uses `uv` for Python. Other workplaces may use Conda, pyenv, or the newer Pixi. `uv` is not the only answer.
- **Why Quarto needs Jupyter**: every engine other than R is executed through Jupyter. Jupyter sends the code to the language, captures the output, and returns it to Quarto. The render log shows this as `Starting python3 kernel...` and `Executing 'report.quarto_ipynb'`.
- **`uv init --bare`**: creates a minimal `pyproject.toml` and turns the folder into a `uv` project.
- **`uv sync` with no dependencies listed** only creates the `.venv` folder. It installs nothing useful.
  - Locally, the environment lives in `.venv`.
  - In the Docker setup from earlier lectures, environment variables put the environment somewhere else inside the container. The notes from that lecture explain why.
- **Declaring the dependencies**: Daniel listed every package the report imports in the `dependencies` of [`pyproject.toml`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/pyproject.toml) and shared the list in Slack.

  ```toml
  dependencies = [
      "click>=8.5.1",
      "jupyter>=1.1.1",
      "matplotlib>=3.11.2",
      "palmerpenguins>=0.1.6",
      "pandas>=3.1.2",
      "pointblank>=1.3.0",
      "scikit-learn>=1.9.1",
  ]
  ```

  - Your own list depends on which data validation package and which modelling library your group uses. `statsmodels` would also have worked for this example.
  - `pandas` is not strictly needed here, because `palmerpenguins` already depends on it.
  - **Pay attention to the version specifiers.** By default they use `>=`, which has ramifications. Version specifiers are covered more formally in DSCI 524 (packaging).
- **`uv sync` with dependencies listed**: finds the packages, creates the lock file, then installs from the lock file.
  - **Lock file (`uv.lock`)**: records every dependency down the entire chain, not just the direct ones you listed. In class, 7 direct dependencies resolved to 130 packages.

### 3. YAML front matter and output formats

See textbook [45.3](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#anatomy-of-a-quarto-document) and [45.5](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter).

- **`format:` with more than one output**: the report lists both `html` and `typst`. That is why a single `quarto render` produced both `report.html` and `report.pdf`. The log shows two passes: HTML first, then Typst compiled to PDF.
- **`--to` overrides `format:`**: passing `--to html` (or `--to typst`, `--to pdf`) on the command line replaces the `format:` section for that run.
  - Setting default outputs in the YAML keeps the render command simpler.
- **Per-format options**: each format has its own options. `toc: true` under each format adds a table of contents. In the PDF, it forces a table of contents page.
- **brand.yml**: a related project uses a special file, `_brand.yml`.
  - In it you specify colours, logos and fonts.
  - Quarto applies most or all of them to your document.
  - This is a quick way to follow brand guidelines, either your own or your company's.

### 4. Cross-references

See textbook [45.4](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents), [45.7](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#figures) and [45.8](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables).

- **Section labels**: you label a section with an ID in curly braces after the header, for example `# Data {#sec-data}`.
  - **Warning:** the prefix must be `sec-` with a dash. `sec_` with an underscore will not work.
  - Labels are what give you automatic numbering such as "section 4.6.3". If you insert a new section earlier in the document, every reference renumbers itself.
  - Fixing numbers by hand, even with find-and-replace, risks breaking the existing "4.6.4" references as well.
  - Quarto may manage without an explicit label using the header text, but **a header containing a space breaks that**. An explicit label is safer.
- **Anchors**: in HTML output, a section label becomes an anchor link. It is extra metadata in the URL that scrolls the page straight to that section.
- **Referring to a label**: you always write `@` followed by the label, for example `@sec-data`, `@tbl-species` or `@fig-fit`.
- **The prefixes are strict**:
  - `sec-` for sections
  - `fig-` for figures
  - `tbl-` for tables
  - `eq-` for equations (Daniel believed this is the prefix)

  **Do not write `figure-`**, because Quarto will not work out what you meant. The prefix is how Quarto knows to print "Table 1" or "Figure 1".
- **Tables and figures produced by code**: add a label option to the code chunk next to its caption.

  ```python
  #| label: tbl-species
  #| tbl-cap: "Number of penguins of each species, after dropping rows with missing values."
  ```

- **A reference inserts only the raw text**, such as "Table 1".
  - If you want parentheses, write them yourself, as in `(@tbl-species)`.
  - Inside a sentence, as in "in Table 1", you do not need them.
- **In HTML output**, references are clickable links, and hovering over one shows a preview.
- **Why this matters**: cross-referencing underlies most technical writing, and Quarto is a technical publishing platform.

### 5. Citations and the bibliography

See textbook [45.6](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies) and the demo [`references.bib`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/references.bib).

- **What to cite**: at the very least, cite the data set. The demo cites the Palmer penguins data, pandas, matplotlib and scikit-learn as examples. You do not have to cite every package you use.
- **BibTeX entry**: this is how LaTeX stores bibliography entries.
  - The entry starts with a type, such as `@article` (most common), `@manual` or `@inproceedings`.
  - **The first word inside the braces is the citation key**, for example `gorman2014`. You can rename it.
  - You can also fill in any missing metadata.
- **Getting entries**: search for the paper on Google Scholar, click the cite link, choose BibTeX, and copy what it gives you.
- **Citing in text**: use `@key`, the same `@` syntax as cross-references. The key in the text must match the key in the `.bib` file. For example: `[@gorman2014; @horst2020]`.
- **YAML**: `bibliography: references.bib` tells Quarto where to look up references.
- **Placing the reference list**: add a references section where you want the list to appear.

  ```markdown
  # References {.unnumbered}

  ::: {#refs}
  :::
  ```

  - Depending on the output type, Quarto may otherwise just put the references at the bottom.
  - Placing them explicitly matters when an appendix or other material follows the main paper.
- **Why use a citation manager**: different venues want different citation styles, such as "Horst et al., 2020", a bracketed number, MLA or Chicago.
  - With citations handled through Quarto and your BibTeX file, you switch the style in one setting.
  - You never edit the citation text by hand.

### 6. Inline code

See textbook [45.9](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code).

- **The problem with hard-coded numbers**: if you calculate the number of penguins and type it into a sentence, your report goes out of date when the data updates.
- **Inline code**: a single backtick marks code in Markdown. Adding a language engine in braces runs the code and puts the result directly into the sentence.

  ```markdown
  `{python} len(penguins)` penguins remain (@tbl-species).
  ```

  - In the rendered demo this printed 333, computed rather than typed.
  - It works in R, Python and Observable JS. This is something plain Jupyter notebooks do not do.
- **Formatting the value**: you can format it inline, for example to report an AUC or R² to two decimal places rather than seven.
  - In Python, Daniel suggested an f-string.
  - The demo uses `` `{python} round(r2, 2)` ``.
- **The value must already exist**: the report still runs top to bottom. If an abstract at the top mentions R², that value has to be precomputed somewhere and loaded before it is used.
- **The extreme version this course takes**: save every number you need, for example with pickle, so the report starts with a series of loads.
  - In practice you will break this rule sometimes. Know which rule you are breaking and how.
  - Small calculations such as `len(penguins)` are fine inline.
- **Warning: do not put heavy compute in the report.** A full cross-validation inside the report undoes the reason you moved the computation out. Likewise, the report rarely needs a million-row data set. Have a script save a summary table and load that instead.
  - Daniel's test: you should not have to rerun a three-hour analysis just to fix a typo in the report.

### 7. Child documents with `include`

See textbook [45.13.1](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents) and the demo [`report.qmd` and `intro.qmd`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/intro.qmd).

- **Why split a report**:
  - Smaller files reduce merge conflicts when several people write different sections.
  - They make it clear who works on what.
  - A 10,000-line document is daunting to scroll through, even if it is all text.
  - You can focus on one section, and you avoid editing parts that do not matter.
- **Child documents are called "includes" in Quarto**: in class, the introduction text moved into [`intro.qmd`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/intro.qmd), and the report pulls it back in.

  ```markdown
  # Introduction {#sec-intro}

  {{{< include intro.qmd >}}}
  ```

  - Daniel rendered once after removing the text, and the introduction was gone.
  - After adding the `include`, the rendered report was unchanged from the original, with the text living in a separate file.
- **Shortcodes**: the `{{{< >}}}` syntax runs a Quarto shortcode, a command Quarto executes during rendering.
  - `include` is one shortcode that ships with Quarto.
  - Others exist, such as one that embeds a YouTube video from its ID.
  - You can write your own.
- **Warning: an include is a literal copy and paste.**
  - Quarto finds the file, pastes its contents in place, and then renders the main document. It does not go to the child file, execute its code there, and bring the output back.
  - Relative paths in a child document are resolved from the main document's location, not from the child's own folder.
  - If the files are in different folders, you cannot simply render the child on its own.
  - Daniel's dissertation (three papers, each with its own introduction, in separate folders) ran into exactly this.
- **Do not give a child document its own YAML header.** It would be pasted into the middle of the parent, with unpredictable results.
  - Daniel admitted he is not consistent about this himself, so don't copy his older examples.
  - Prefixing child file names with numbers is optional.
- **Includes for repeated text**: put any text that must appear in several places in one file and include it everywhere.
  - Example: a README that matches the front page of a Quarto website.
  - Example: a workshop schedule shown on the site and at the start of every slide deck. You edit it once and every page updates.

### 8. Working directory and `_quarto.yml`

See textbook [45.12](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories) and the demo [`_quarto.yml`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/_quarto.yml).

- **Be explicit about where commands run.**
  - Using `cd reports` and then rendering works while the report is self-contained.
  - It breaks down once code moves into scripts across several folders. Nobody should have to `cd` into each folder and back out again.
  - Document where commands are run from. **Typically, every command is run from the root of the project.**
- **IDEs guess the working directory**: RStudio's render and preview buttons, and Jupyter, which switches to the file's own folder, make this guess for you.
  - When a file moves or the folder structure grows, the guess goes wrong.
  - Buttons may work only inside the IDE and fail from the command line.
  - The terminal is the lowest common denominator that everything can run from. That makes the working directory concept essential.
  - The same applies to notebooks: execute them from the command line to fix the working directory.
- **`_quarto.yml`**: when this file exists, Quarto treats its location as the root and working directory for commands run there. It is Quarto's way of saying "I am a project".
  - This is why DSCI 521 asked you to create an empty `_quarto.yml`.
  - The textbook's lecture notes live in subfolders but can still find each other for the same reason.
  - The demo's version is:

    ```yaml
    project:
      type: default
    ```

    This setting just renders a single document. An empty file probably works for this project too.
- **Milestone 4 bonus**: an optional bonus exercise turns the project into a website rather than a single document.
- **Why it matters for the pipeline**: your scripts will save and load files. Everyone needs the same working directory so commands run the same way and files land in the same places.

### 9. Refactoring report code into command-line scripts

See textbook [47.1](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines).

- **The shape of most reports**: get data, clean it, visualise it, fit a model, report results.
  - The demo's model is technically wrong because it has no train/test split. This was deliberate, to keep the code short.
  - Daniel would personally use plotnine, the Python version of ggplot2.
- **`get_data.py`**: the loading code moved out of the report into a `click` script. [`get_data.py`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/get_data.py):

  ```python
  import click
  # load the data
  from palmerpenguins import load_penguins


  @click.command()
  @click.option("--output", required=True, help="where penguins gets saved")
  def main(output):
      penguins = load_penguins()
      penguins.to_csv(output, index=False)


  if __name__ == "__main__":
      main()
  ```

  - `if __name__ == "__main__": main()` runs the function when the file is executed as a script.
  - **Common mistake (Daniel made it last class):** each option must also be a parameter of `main`. Here that means `def main(output)`.
  - `index=False` stops pandas from writing an extra index column into the CSV.
  - The two lines inside `main` could be chained into one. Either is fine.
- **Removing code breaks the report.** After the loading chunk was deleted, the render failed with `NameError: name 'penguins' is not defined`.
  - Running `get_data.py` alone does not fix this. The report must also read the file the scripts produce.
- **`clean_data.py`**: the same pattern, with an input and an output. [`clean_data.py`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/clean_data.py):

  ```python
  @click.command()
  @click.option("--input")
  @click.option("--output")
  def main(input, output):
      df = pd.read_csv(input)
      penguins = df.dropna()
      penguins.to_csv(output, index=False)
  ```

  - **Each option is its own `@click.option` decorator.** See "What went wrong live" below for what happens otherwise.
- **The report now loads only what it needs**: a hidden chunk at the top of the report reads the cleaned file.

  ```python
  #| include: false

  import pandas as pd
  penguins = pd.read_csv("clean.csv")
  ```

  - `value_counts()` is simple enough to stay in the report.
  - If a step grows more complicated, refactor it into a small script and load its result.
- **The deliverable does not change**: it is still the same report text and results as in week one, but the code is modular.
  - Each piece is easier to find, fix and test interactively in a REPL.
  - Teammates can work on separate files without merge conflicts.
- **Scripts can be input-only or have many outputs**:
  - A script can write several figures, either to a directory or to individual file names.
  - An EDA script might read the clean data and write exploration output that the report never uses. Saving that exploration code is still valuable, because it often comes up in meetings.
  - You can have more than one cleaned data set, for example one for EDA and one for the model.
- **Formats of intermediate files**:
  - The demo uses CSV.
  - In practice, and especially in Capstone, you might use Parquet for big files, or pickle when a column holds something like dictionaries.
  - A fitted scikit-learn model is saved as a pickle or `joblib` object. The report loads it and calls something like `model.score()` to get R².
  - Database tables also work in place of files.
- **Data folders**: separate the original data from intermediate and final data. Daniel uses names like `01_original`, `02_working` and `03_final`, but the names don't matter.
  - Intermediate files exist only to save time later. You can delete and recreate them freely.
- **Number your scripts**: prefixes like `01_get_data`, `02_clean_data` make the execution order obvious.
  - **You are still required to document the run order in your README.**
  - Numbers also make tab completion fast. Type `uv run 01` and press Tab instead of typing the whole file name.
  - Dragging a file in from Finder works, but it is usually slower than typing and pressing Tab.

### 10. Pipelines as computational graphs

- **A pipeline**: a sequence of commands run in a chosen order. Each script's output file becomes the next script's input. Running the report becomes a chain: get data, then clean data, then render.
  - **Update your documentation.** The run instructions are no longer a single `uv run quarto render report.qmd`, or its `docker compose` equivalent.
- **Computational graph / DAG**: the scripts form a directed acyclic graph.
  - When one piece changes, only the steps downstream of it need to rerun. Fixing the model does not require re-cleaning the data.
  - Habit to build: if any step makes you wait, even 30 seconds while you iterate, move that compute elsewhere and load a cached result.
  - Independent steps can run in parallel. For example, run data validation in another terminal while the model fits.
  - Workflow tools that automate this are next week's topic.
  - Git history is also a DAG, so the idea appears everywhere in computing.
- **Small pieces, like small functions**: each function or script should do one task.
  - Git's own refactor is an example: the overloaded `git checkout` was split into `git switch` (branches) and `git restore` (files).
  - DSCI 524 covers this further.
- **Data validation at each step**: validation checks can live with the step they check.
  - After loading, check the row count (344) and the expected columns.
  - After cleaning, check that no missing values remain.

## Commands from class

All commands were run from the root of the cloned repository.

### Cloning the template copy and opening it

```bash
cd ~/git
git clone git@github.com:chendaniely/2026-12-03-quarto-pipelines.git   # students cloned their own copy of the template
cd 2026-12-03-quarto-pipelines
positron .                                                             # open the project in the Positron editor
```

### Trying to render the report (fails)

```bash
uv run quarto render report.qmd     # fails: no Jupyter in this Python
quarto render report.qmd            # also fails without uv
```

### Turning the folder into a `uv` project

```bash
uv init --bare                      # creates a minimal pyproject.toml
uv sync                             # no dependencies yet: only creates .venv
# ...add the report's packages to `dependencies` in pyproject.toml...
uv sync                             # resolves 130 packages, writes uv.lock, installs
uv run quarto render report.qmd     # now renders report.html and report.pdf
```

### Re-rendering while editing the report

```bash
uv run quarto render report.qmd     # rerun after each change: toc, removing the intro, adding the include
```

### Running the pipeline from the root

```bash
uv run get_data.py --output penguin.csv                          # step 1: raw data to penguin.csv
uv run clean_data.py --input penguin.csv --output clean.csv      # step 2: drop missing values
uv run quarto render report.qmd                                  # step 3: report reads clean.csv
```

The order matters. Each command needs the file written by the one before it.

### Committing the demo (after the lecture)

```bash
git status
nano .gitignore                     # ignore Quarto's generated files
git status                          # report_files/ no longer listed as untracked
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

- **Report would not render: Jupyter missing.** Both `uv run quarto render report.qmd` and plain `quarto render report.qmd` failed with:

  ```
  ModuleNotFoundError: No module named 'yaml'
  Jupyter is not available in this Python installation.
  Install with python3 -m pip install jupyter
  ```

  **Fix:** make the folder a `uv` project with `uv init --bare`, list the dependencies (including `jupyter`) in `pyproject.toml`, run `uv sync`, then render with `uv run`.

- **First `uv sync` installed nothing.** It printed `Resolved 1 package` and only created `.venv`, because `pyproject.toml` listed no dependencies yet.
  **Fix:** add the dependencies, then run `uv sync` again. It then installed 127 packages.

- **Report broke after the loading code was removed.** The render stopped on the cleaning chunk:

  ```
  ----> 2 penguins = penguins.dropna()

  NameError: name 'penguins' is not defined
  ```

  Running `uv run get_data.py --output penguin.csv` and rendering again gave the same error. The script wrote a file, but the report never read it.
  **Fix:** move the cleaning into `clean_data.py`, and add a hidden chunk at the top of the report that runs `pd.read_csv("clean.csv")`.

- **`clean_data.py` crashed: `--output` not registered.** The first version of the decorators did not register `--output`, so `click` called `main` without it:

  ```
  TypeError: main() missing 1 required positional argument: 'output'
  ```

- **`click.options` does not exist.** The next attempt failed with:

  ```
  AttributeError: options. Did you mean: 'option'?
  ```

  **Fix:** write one `@click.option(...)` decorator per option: `@click.option("--input")` and `@click.option("--output")`. After that, `uv run clean_data.py --input penguin.csv --output clean.csv` ran cleanly and the full pipeline rendered.

## Assignments

These were mentioned in class without due dates. Check the [student repository](https://github.com/UBC-MDS/DSCI_522_dsci-workflows_students) for exact milestone names and deadlines.

- [ ] This week's project milestone: refactor the report's code into command-line scripts that each read an input and save an output. The report should load only what it needs.
- [ ] This week's project milestone: write the data validation code. Consider placing each check at the pipeline step it validates.
- [ ] Document in your README the order the scripts run in, and that all commands run from the project root.
- [ ] Coming up, probably next week: numbers quoted in the report text must come from code, using inline code, rather than being hard-coded.
- [ ] Optional: the Milestone 4 bonus exercise, turning the project into a Quarto website.

---

- prompt: prompt-notes-original.md @ 979670b
- prompt-hash: f78026c179ce
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md
- generated: 2026-12-04
