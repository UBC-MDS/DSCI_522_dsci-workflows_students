# Quarto reports and a script pipeline: review questions, tier 4 — Analyze

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** Examine the output of the first `uv run quarto render report.qmd` in the freshly cloned `2026-12-03-quarto-pipelines` folder, and of plain `quarto render report.qmd` right after it. Which lines point to the cause, and why did dropping `uv run` change nothing?
    - **A:** Both commands stopped at "Starting python3 kernel..." with `ModuleNotFoundError: No module named 'yaml'`, then "Jupyter is not available in this Python installation". Those two lines are the ones that matter, because they show that the Python Quarto found could not run Jupyter. The traceback paths inside Quarto's own install are just where the failure surfaced. Dropping `uv run` changed nothing because the folder wasn't set up as a `uv` project yet, so neither command had an environment with the report's packages. Without `uv`, Quarto falls back on whatever Python is installed by default, and that Python might not have what the report needs. *(00:05:24)*

- **Q:** Break down the steps that took the clone from a failed render to a working one (`uv init --bare`, `uv sync`, editing `pyproject.toml`, `uv sync` again, then `uv run quarto render report.qmd`). For each step, what file or folder it produced, and why did the first `uv sync` not fix anything?
    - **A:** `uv init --bare` created `pyproject.toml` and nothing else. The first `uv sync` created the `.venv` folder but reported only "Resolved 1 package", because no dependencies were listed yet. Adding `click`, `jupyter`, `matplotlib`, `palmerpenguins`, `pandas`, `pointblank` and `scikit-learn` to `pyproject.toml` declared the direct dependencies. The second `uv sync` then resolved 130 packages, wrote the lock file (every dependency down the entire chain, not just the direct ones) and installed 127 packages from it. Only then could `uv run quarto render report.qmd` start the kernel and render. *(00:09:35)*

- **Q:** Break down what happens between typing `uv run quarto render report.qmd` and getting the rendered output. Which tool handles which part, and why must `jupyter` be one of the project's dependencies?
    - **A:** `uv run` runs the command inside the project's environment, where the report's packages are installed. Quarto reads `report.qmd`, and for every language other than R it hands the code to Jupyter; the log shows this as "Starting python3 kernel...". Jupyter submits each cell to Python, which the log lists as `Cell 1/5`, `Cell 2/5` and so on. Jupyter then captures each cell's output and passes it back to Quarto, which assembles the document. If `jupyter` isn't in the environment, this hand-off is the link that breaks, which is exactly the first error of the session. *(00:10:11)*

## 2. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Q:** Relate the terminal output of a successful `uv run quarto render report.qmd` to the `format:` section of `report.qmd`. Which parts of the log come from which YAML lines, and what would a `--to` flag change?
    - **A:** The YAML lists two formats, `html` and `typst`, each with `toc: true`. That is why the log runs "Executing 'report.quarto_ipynb'" twice. The first pass goes `to: html` with `output-file: report.html`. The second goes `to: typst-citations`, writes `report.typ`, and then compiles `report.typ` to `report.pdf`. Both passes show `toc: true`, because the table of contents was set under each format separately, which is how it was forced into the PDF too. A `--to` flag on the command line overrides this `format:` section, so setting the defaults in YAML is what keeps the command itself simple. *(00:11:40)*

## 3. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** Break down a section cross-reference in `report.qmd`, from the label `# Data {#sec-data}` to the reference `@sec-data` in the Methods text. What does each piece do in the rendered output, and which part breaks if it's mistyped?
    - **A:** The `{#sec-data}` on the header creates the label. Quarto numbers the section itself, so inserting a section earlier renumbers every reference automatically, which find-and-replace by hand would get wrong. In HTML the label also becomes an anchor in the URL, so a link can scroll straight to that section. `@sec-data` in the text is replaced by the section's number. The prefix is the strict part: it must be `sec-` with a dash. With `sec_` or a word like `figure`, Quarto will not work it out and the reference won't work. *(00:14:11)*

## 4. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** Separate the four pieces that turn `[@mckinney2010]` in `report.qmd` into "McKinney, 2010" plus a reference-list entry: what lives in `references.bib`, in the YAML, in the text, and at the bottom of the report? How do they connect?
    - **A:** `references.bib` holds the BibTeX entry, whose first word inside the braces, `mckinney2010`, is the key. `bibliography: references.bib` in the YAML tells Quarto where to look up keys. The `@mckinney2010` in the text must match that key exactly, and it renders as the in-text citation. The `# References {.unnumbered}` header with the `::: {#refs}` div sets where the list goes. Without it, some output types just put the list at the very end, which is a problem when an appendix should follow the references. Because every citation is generated from the BibTeX file, switching to MLA, Chicago or numbered brackets changes all of them without editing any text. *(00:22:19)*

## 5. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** Break down the `tbl-species` chunk and the sentence that cites it with `(@tbl-species)`. What does the `label`, the `tbl-cap`, the `tbl` prefix and the hand-typed parentheses each contribute to what the reader sees?
    - **A:** `#| label: tbl-species` registers the chunk's output so Quarto can number it; the render log even names the cell `'tbl-species'`. `#| tbl-cap:` supplies the caption. The `tbl` prefix tells Quarto it's a table, so the reference reads "Table 1" rather than "Figure 1"; `fig-fit` works the same way for the figure. The reference inserts only that raw text, so the parentheses in `(@tbl-species)` are typed by the author. Inside a sentence ("in Table 1") you leave them out. *(00:23:33)*

## 6. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** Examine the sentence "`{python} len(penguins)` penguins remain" in `report.qmd`. Which earlier chunks decide the number it shows, why does it show 333 rather than 344, and what would break if 344 were typed in by hand?
    - **A:** The loading chunk creates `penguins`, the cleaning chunk replaces it with `penguins.dropna()`, and only then does the inline code run, because the report executes top to bottom. So the sentence reports the post-cleaning count, 333, from code that actually ran. Typing 344 by hand would freeze the number before cleaning was applied, and the report would also go out of date as soon as the data updated. By the same top-to-bottom logic, a value quoted near the top, such as an R² in an abstract, must already be computed and loaded before that point. *(00:27:15)*

- **Q:** Separate the computation that may stay inside `report.qmd` from the computation that belongs in scripts. What test did the instructor give for telling them apart, and what happens to the refactoring if you get it wrong?
    - **A:** Small calculations such as `len(penguins)` or a formatted `round(r2, 2)` can stay inline. Heavy work belongs in scripts that save their results for the report to load: a full cross-validation, or loading a million-row data set when a summary table would do. The test is fixing a typo such as a misspelled "missing": you should not have to rerun a three-hour analysis to correct one word. Putting real compute back into the report "completely negates" doing the compute outside, because rendering becomes slow again. *(00:30:19)*

## 7. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** Break down what Quarto does when it renders `report.qmd` containing `{{{< include intro.qmd >}}}`, and deduce from it the two warnings the instructor gave about child documents.
    - **A:** Quarto finds `intro.qmd`, copies its text into the parent at the shortcode, and only then renders the parent. It does not go to the child, run its code, and bring back the output. Because of that, any relative path inside the child resolves from the main document, not from the child's folder. In a complicated folder structure, a child that loads data may therefore not render on its own. And a YAML header left in the child gets pasted into the middle of the parent, where "your mileage will vary" in what Quarto does with it. *(00:35:36)*

- **Q:** Distinguish the three states of the demo report's introduction: inline in `report.qmd`, moved to `intro.qmd` with nothing in its place, and pulled back with `include`. What did each render show, and what does the third state gain over the first?
    - **A:** At first the introduction text sat directly in `report.qmd` and rendered normally. Once the text was moved into `intro.qmd` and nothing pointed to it, the render showed the introduction gone. After `{{{< include intro.qmd >}}}` was added, the rendered report looked exactly as it did before, because include is copy-paste. The gain is in the source, not the output. Each section can live in its own file, which cuts merge conflicts between authors, makes a long document less daunting, and lets text such as a README or a workshop schedule be written once and shown in several places. *(00:37:10)*

## 8. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** Distinguish the ways of running a report the instructor described: `cd` into `reports` and render, clicking an IDE render button or running a Jupyter notebook interactively, and running from the terminal at the project root with a `_quarto.yml`. Where does each set the working directory, and which survives once code is split across folders?
    - **A:** `cd`-ing into `reports` works while everything is self-contained in one report. Once scripts live in other folders, though, you'd be `cd`-ing in and out of every folder. IDE buttons guess the working directory, and Jupyter switches it to the notebook's folder. So moving a file breaks its paths, and a render can work in the IDE yet fail from the command line. The terminal at the project root sets one agreed working directory. A `_quarto.yml` there (in the demo, `project:` with `type: default`) tells Quarto that folder is the project root for every file it looks for. That last approach is the one that survives, and it matters even more because the refactored scripts will save and load files that everyone needs in the same places. *(00:45:21)*

## 9. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** Break `get_data.py` into its parts (the `@click.command()` and `@click.option("--output", ...)` decorators, `def main(output)`, the body, and the `if __name__ == "__main__":` guard). What does each contribute when you run `uv run get_data.py --output penguin.csv`, and which link did the instructor warn is easy to forget?
    - **A:** The guard calls `main()` when the file is run as a script. `@click.command()` turns `main` into a command-line command. `@click.option("--output", required=True, help=...)` defines the `--output` flag, which must be given. `main` must accept an `output` parameter for the flag's value to arrive: forgetting that parameter was "the mistake I made last class". The body loads the penguins and writes them with `to_csv(output, index=False)`, where `index=False` stops pandas from adding a stray index column to the CSV. *(00:57:04)*

- **Q:** Examine the two renders of `report.qmd` after the loading chunk was deleted: one before and one after `uv run get_data.py --output penguin.csv`. Why is the error identical both times, and what was still missing?
    - **A:** Both runs failed on the cleaning cell, `penguins = penguins.dropna()`, with `NameError: name 'penguins' is not defined`. Running `get_data.py` wrote `penguin.csv` to disk, but nothing in the report read that file, so it still had no `penguins` variable. The pipeline had a first step but no link from that step's output to the report. That link came later, once cleaning moved into its own script and the report began by reading `clean.csv`. *(00:59:15)*

## 10. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** Follow the data from `get_data.py` to the rendered report: which file each command writes, which command reads it, and what that tells you about the order the three commands must run in.
    - **A:** `uv run get_data.py --output penguin.csv` writes the raw data to `penguin.csv`. `uv run clean_data.py --input penguin.csv --output clean.csv` reads that file, drops missing values, and writes `clean.csv`. `uv run quarto render report.qmd` reads `clean.csv` in its first chunk. Each step's output is the next step's input ("you are literally chaining inputs and outputs together"), so the order is fixed: get, then clean, then render. *(01:02:20)*

- **Q:** Examine the two failed runs of `uv run clean_data.py --input penguin.csv --output clean.csv` and the fix. What did each error message say about how the options were declared?
    - **A:** The first run failed with `TypeError: main() missing 1 required positional argument: 'output'`. `main` expected an `output` value that click never supplied, so `--output` hadn't been registered as its own option. The next attempt used `@click.options(...)` and failed with `AttributeError: options. Did you mean: 'option'?`, because click has no `options` decorator. The fix was one `@click.option` decorator per flag, `@click.option("--input")` and `@click.option("--output")`, after which the command ran and created `clean.csv`. "Each option is its own thing." *(01:04:55)*

- **Q:** Break down the shapes a pipeline step can take, as described in class (one input to one output, one input to many outputs, input only, and a fork into several clean data sets). Give the example used for each.
    - **A:** The cleaning script is one in, one out: probably the raw data in and one cleaned data set out, even if all the cleaning lives in that one script. A step can also have one input and many outputs, such as five figures saved as separate files or into an output directory. Some steps only take input, such as an EDA script that reads the clean data and spits out exploration you want to keep for meetings. And cleaning can produce several data sets, one with all columns for EDA and one for the model, which creates a parallel fork in the compute. *(01:05:43)*

## 11. The report reads only what it needs

*01:08:43–01:12:25*

- **Q:** Compare `report.qmd` before and after the refactor: which chunks left, where each one went, what replaced them, and how the render log reflects the change.
    - **A:** The loading chunk moved to `get_data.py`, and the cleaning chunk moved to `clean_data.py`. The introduction text moved to `intro.qmd`, pulled back with `include`. A new hidden chunk (`#| include: false`) at the top runs `penguins = pd.read_csv("clean.csv")`: it is still called `penguins`, but it holds the cleaned data. The `value_counts()` table, the model fit and the plot stayed, since they are simple enough to run in the report. The log went from `Cell 1/5` to `Cell 1/4` (two chunks out, one in), while the rendered report stayed the same deliverable as in week one. *(01:11:04)*

## 12. Intermediate files, formats and data folders

*01:12:25–01:16:05*

- **Q:** Separate the pipeline's steps by what they save. What format did the class use for the data steps, what did the instructor say a modelling step would save, and how does the report then use each one?
    - **A:** The data steps pass CSVs: `penguin.csv`, then `clean.csv`. In practice, especially in Capstone, a large file might be Parquet, or a pickle when pandas columns hold things like dictionaries. A modelling script would take the data set as input and save a pickle or joblib object of the fitted model. The report only reads these results: it loads the clean CSV for its tables and the model object to call something like `model.score` for R². All the fitting happens elsewhere. *(01:13:11)*

- **Q:** Deduce from the computational graph which steps rerun when you change the model, and when you change the cleaning. How does that compare with the report as originally written?
    - **A:** Only the steps downstream of a change need to rerun. Fixing the model reruns the model and the report, but not the upstream cleaning. Changing the cleaning reruns cleaning and everything after it. In the original all-in-one `report.qmd`, any tweak reran all of the code, so if each step took an hour you would waste two hours to fix one thing. Saved outputs act as your own cache, and intermediate ones (in a folder like `02_working`) can be deleted and recreated at will. *(01:13:54)*

## 13. More commands to run, but each piece does one thing

*01:16:05–01:18:16*

- **Q:** Relate the trade-off of splitting the penguin report into scripts to Git's split of `git checkout` into `git switch` and `git restore`. What is lost and what is gained in each case?
    - **A:** The report used to build with one command, `uv run quarto render report.qmd` (or the same thing through `docker compose`). Now every script that produces its inputs must run first, so there are more commands to document. What's gained is small pieces, each doing one job, that are easy to find, fix and edit. Git made the same move: `git checkout` both switched branches and reset files, which confused people. Splitting it gave one command for branches (`git switch`) and one for restoring files (`git restore`), each with a clear purpose. *(01:17:47)*

## 14. Validation at each step, parallel runs, and DAGs

*01:18:16–01:21:01*

- **Q:** Break the penguin pipeline into its steps and point out which data validation check belongs after each one, instead of running all the checks at the end.
    - **A:** Right after loading, which is `get_data.py`'s job, check that the data has the expected number of rows (344) and the expected columns. After cleaning in `clean_data.py`, check that no missing values remain. Each check sits next to the step whose output it tests, so a problem shows up at the step that caused it. Because the steps are separate files, these checks can even run in another terminal while the model is fitting. *(01:18:37)*

- **Q:** Relate the pipeline's computational graph to Git's history graph. What is a node and what is a branch in each, and what does the shared directed acyclic graph (DAG) structure make possible in the pipeline?
    - **A:** In the pipeline, each node is a step (a script and its output), and edges run from an output to the steps that read it. A fork, such as a separate EDA data set alongside the model's data, is a branch of parallel compute. In Git, the graph is the history of the files, and branches are parallel work. Both are directed acyclic graphs. In the pipeline that structure gives the execution order, and independent nodes can run in parallel, which workflow tools automate (the course's next topic). *(01:19:51)*

---

- prompt: prompt-recall-4-analyze.md @ 65eb21c
- prompt-hash: 7dde50dd5ebf
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ a10966662fe6, links and section references removed
