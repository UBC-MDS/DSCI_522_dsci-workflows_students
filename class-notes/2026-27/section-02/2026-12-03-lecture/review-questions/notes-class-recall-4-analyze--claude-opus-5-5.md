# Quarto reports and script pipelines: review questions, tier 4 — Analyze

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Starting from a template repository

*00:00:03–00:04:46*

- **Q:** Distinguish the template repository the class copied (`2026-12-03-quarto-pipelines`) from a fork on three points: how the template was made, whose repositories each works with, and what kind of project each is for.
    - **A:** The repository became a template through the **use as template** button in its GitHub settings, and copying it creates a new project with its folder structure already filled in. You can use your own templates, but you can't really fork your own repositories. A fork is typically for working together on a collaborative software project. An analysis like this one isn't a software project, which is why GitHub added the template mechanism alongside forks. *(00:03:31)*

## 2. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** Trace the fresh clone of `2026-12-03-quarto-pipelines` from the failed `uv run quarto render report.qmd` to the successful one. What did `uv init --bare`, the first `uv sync`, the edit to `pyproject.toml` and the second `uv sync` each contribute, and why wasn't the first `uv sync` enough?
    - **A:** The first render failed with "Jupyter is not available in this Python installation", because nothing set the folder up as a `uv` project. `uv init --bare` created `pyproject.toml`. The first `uv sync` only created the `.venv` folder ("Resolved 1 package"), because no dependencies were listed yet. After the report's packages were added to `pyproject.toml` (`click`, `jupyter`, `matplotlib`, `palmerpenguins`, `pandas`, `pointblank`, `scikit-learn`), the second `uv sync` resolved 130 packages, wrote `uv.lock` and installed from it. The lock file pins every dependency down the whole chain, not just the seven direct ones, and after this sync the render worked. *(00:09:35)*

- **Q:** Break down what happens when `uv run quarto render report.qmd` executes a Python chunk in `report.qmd`. Which tool does which job, and how does that explain why `jupyter` had to be in the dependencies?
    - **A:** `uv run` runs Quarto with the project's environment. Quarto then starts a kernel; the log shows "Starting python3 kernel...". For every language other than R, Quarto executes code through Jupyter. Jupyter submits the code to the language, captures the output and passes it back to Quarto. Without `jupyter` in the environment, there is nothing to run the chunks, which is exactly the error the first render hit. *(00:10:11)*

## 3. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Q:** Examine the log of a successful `uv run quarto render report.qmd`. Why did the cells run twice, which YAML lines in `report.qmd` caused each output file, and how would a `--to` flag on the command change this?
    - **A:** The log runs all five cells, then a pandoc block with `to: html` that writes `report.html`. It then runs the cells again, followed by a block with `to: typst-citations`, and compiles `report.typ` to `report.pdf`. This happens because the front matter's `format:` lists both `html` and `typst`. The `toc: true` set under each format shows up in both pandoc blocks, so the PDF gets a table of contents too. Passing `--to html` (or `--to pdf`) overrides the `format:` section, so setting defaults in the YAML keeps the command itself simple. *(00:11:40)*

## 4. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** Break down a section cross-reference in `report.qmd`, from the header `# Data {#sec-data}` to the text `@sec-data`. What does the label do, what does the reference do, what does Quarto generate in the numbered document and in the HTML, and where does the chain break?
    - **A:** The `{#sec-data}` label names the section, and `@` followed by the label refers to it anywhere in the document. Quarto fills in the section number, so inserting a new section earlier doesn't mean renumbering by hand. Renumbering with find-and-replace would also wreck the existing references to the next number. In HTML the label becomes an anchor in the URL, so a link scrolls straight to that section. The chain breaks if the prefix isn't exactly `sec-`: `sec_` with an underscore won't work, and Quarto won't figure out a word like "figure" either. *(00:14:23)*

## 5. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** Follow the pandas citation in `report.qmd` from `references.bib` to the rendered "McKinney, 2010". What does each piece do: the BibTeX entry, the `bibliography:` line, the `@mckinney2010` in the text, and the references section at the end? Which piece would you leave alone to switch to another citation style?
    - **A:** The BibTeX entry in `references.bib` holds the metadata, and its first word (`mckinney2010`) is the key. `bibliography: references.bib` in the front matter tells Quarto where to look. The `@mckinney2010` in the text must match that key, and Quarto renders it in the citation style, here "McKinney, 2010". The `# References {.unnumbered}` header with `::: {#refs}` places the list where you want it, which matters when an appendix follows; otherwise some output types just add the list at the bottom. Because every citation comes from the BibTeX file, switching to MLA or Chicago needs no edits to the text. *(00:19:36)*

## 6. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** In `report.qmd`, the table chunk carries `#| label: tbl-species` and the text reads "...penguins remain (@tbl-species)". Separate what the author writes from what Quarto supplies, and say what role the `tbl` prefix plays.
    - **A:** The author writes the chunk options `#| label: tbl-species` and `#| tbl-cap:`, the `@tbl-species` reference, and the parentheses around it. Quarto supplies the number and the word, as in "Table 1". It uses the `tbl` or `fig` prefix to decide whether the text reads "Table" or "Figure". The reference inserts only that raw text, so parentheses appear only if you type them, and inside a sentence you leave them off. In the HTML output the reference is also clickable, with a preview on hover. *(00:23:53)*

## 7. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** Trace the number 333 in the rendered Data section back through `report.qmd`. Which code produces it, and why would it stay correct when a typed-in 344 would not?
    - **A:** `load_penguins()` loads the data, and the cleaning chunk's `penguins.dropna()` removes rows with missing values. The sentence then contains the inline expression `` `{python} len(penguins)` ``, which Python runs at render time, inserting its result (333). If you computed the count once and typed 344 into the text, the report would be out of date as soon as the data updated. The inline value is recomputed on every render. *(00:27:15)*

- **Q:** Distinguish what may be computed inside `report.qmd` from what must be computed elsewhere and loaded. Cover where the value is used in the document, how heavy the computation is, and what happens to render time. Keep the instructor's warning in your answer.
    - **A:** The report still runs top to bottom, so a value quoted near the top, such as an R² in the abstract, must already be computed somewhere and loaded before that point. Small calculations like `len(penguins)` can run inline. A full cross-validated computation or a million-row data set in the report "completely negates" the work of refactoring the computation out, so save the result (the course's extreme version pickles every number) and load it. The test: you should never rerun a three-hour analysis just to fix a typo in the report. *(00:29:51)*

## 8. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** Break down what Quarto does with `{{{< include intro.qmd >}}}` in `report.qmd`. From that, deduce what happens to relative paths inside a child document and to a YAML header left at its top.
    - **A:** `include` is a built-in shortcode: Quarto finds the file, copies its text, pastes it in place, and then renders the report. It does not go to the child, run its code and bring back the output. So the working directory is the main report's, and a child in another folder that loads data with relative paths can't be rendered both on its own and through the report. A YAML header in the child gets pasted into the middle of the parent, and your mileage will vary in what Quarto does with it. The rendered report looks the same as before; only the source is split. *(00:35:36)*

- **Q:** Relate the three uses of includes the instructor described: splitting a report's sections, making a README match a website's front page, and sharing a workshop schedule. What do they have in common, and what problem does each solve?
    - **A:** In all three, a body of text lives in one file and Quarto pastes it in wherever it's included. Splitting sections out helps with merge conflicts, separates one person's work from another's, and spares you a 10,000-line file. Including the README in the website keeps the README identical to the front page. Putting the schedule in its own file means it is edited in one place, and every slide deck and page updates. *(00:38:54)*

## 9. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** Distinguish three ways of rendering: `cd` into `reports` and running `uv run quarto render` there, clicking an IDE's render or preview button (or running a notebook in Jupyter), and running from the project root with a `_quarto.yml`. For each, how is the working directory decided, and when does it break?
    - **A:** Running from inside `reports` works while everything is self-contained in one report. Once code is split into scripts in different folders, you'd be `cd`-ing into each folder and back out. IDE buttons guess the working directory, and Jupyter switches it to the notebook's folder, so moving a file breaks its paths. In projects with folder structures, those buttons stop working or work only in the IDE, not from the command line. With `_quarto.yml`, Quarto treats the folder where you run commands as the project root, and the terminal is the common denominator everyone can use. That shared root matters because the refactored scripts save and load files. *(00:45:21)*

## 10. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** After `uv run get_data.py --output penguin.csv` succeeded, `uv run quarto render report.qmd` still failed with `NameError: name 'penguins' is not defined`. Trace the cause: what the script produced, what the report's first remaining cell expected, and what link was still missing.
    - **A:** Moving the loading code into `get_data.py` deleted the chunk that created the variable `penguins`. The report's first cell became `penguins = penguins.dropna()`, which needs a variable that no longer exists. `get_data.py` wrote `penguin.csv` to disk, but nothing in the report read a file, so the variable was still undefined. The missing link was supplied later: the cleaning moved into `clean_data.py`, and the report gained a first chunk, `penguins = pd.read_csv("clean.csv")`. *(00:59:15)*

- **Q:** Break `get_data.py` into its parts: `@click.command()`, `@click.option("--output", ...)`, `def main(output)`, the body, and the `if __name__ == "__main__":` guard. What does each contribute to making it a command-line step?
    - **A:** The guard runs `main()` when the file is executed. `@click.command()` turns `main` into a command. `@click.option("--output", required=True, help="where penguins gets saved")` defines the flag users pass. `main` must accept the `output` parameter; forgetting this was the mistake the instructor made the previous class. The body loads the penguins and calls `penguins.to_csv(output, index=False)`, writing to whatever path was passed; without `index=False`, pandas adds an extra column to the CSV. *(00:57:04)*

## 11. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** `uv run clean_data.py --input penguin.csv --output clean.csv` failed twice before it worked. Relate each error message to what was wrong in the decorators, and to the fix.
    - **A:** The first run ended in `TypeError: main() missing 1 required positional argument: 'output'`. `main` expected `output`, but click never passed it, so `--output` was not set up as its own option. The next attempt used `@click.options(...)` and failed with `AttributeError: options. Did you mean: 'option'?`, because that decorator doesn't exist. The fix was one decorator per option, `@click.option("--input")` and `@click.option("--output")`: "each option is its own thing." *(01:04:55)*

- **Q:** Break down how `get_data.py` and `clean_data.py` connect, then examine the other shapes a step can take. What does each step read and write, and what other forms did the instructor describe?
    - **A:** `get_data.py` writes `penguin.csv`, and `clean_data.py` reads that file as its `--input` and writes `clean.csv` as its `--output`: you are literally chaining inputs and outputs. A step can also have one input and many outputs, such as five figures saved as separate files or into an output directory. Some steps only take inputs, such as an EDA script that reads the cleaned data and produces exploration you want to keep. You can even write several cleaned data sets, one for EDA and one for the model, which forks the compute into parallel branches. *(01:02:20)*

## 12. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** Break down the final run from the repository root (`uv run get_data.py --output penguin.csv`, then `uv run clean_data.py --input penguin.csv --output clean.csv`, then `uv run quarto render report.qmd`). What does each command consume and produce, and what in `report.qmd` and its render log shows the report's share of the work shrank?
    - **A:** The first command writes the raw `penguin.csv`. The second reads it and writes `clean.csv`. The render reads only `clean.csv`, through a new first chunk that loads it as `penguins`, even though the data is really the cleaned file. The render log now reports `Cell 1/4` through `Cell 4/4` instead of five cells, because loading and cleaning left the report. Each command depends on the file the previous one made, yet the deliverable is the same report as in week one, just more modular. *(01:11:04)*

## 13. Intermediate files, formats and data folders ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:12:25–01:16:05*

- **Q:** Suppose the model step is its own script: it reads the cleaned data and saves a pickle or joblib model that the report loads to call `model.score`. Examine what reruns when you fix the model, set against the original single `report.qmd`.
    - **A:** In the computational graph, fixing the model means rerunning only the steps downstream of it, the model script and the report. You don't rerun upstream steps: "if I need to fix the model, I don't have to re-clean the data." In the original report, any tweak to the model reruns all the code. If each piece takes an hour, that wastes two hours of compute. Saving each step's output works as your own cache. *(01:13:54)*

- **Q:** Distinguish the data folders the instructor described (original, an intermediate or working folder, and final). Who uses each, can it be thrown away, and which might go to a database instead of a flat file?
    - **A:** The original data is the starting point, and the final, fully cleaned data is what the model uses; that final data is the kind you might update to a database. The intermediate folder holds calculations only this report needs, saved to save time later. No one else uses them, so they may not belong in a database. They can be deleted and recreated without it mattering. The names don't matter either: he sometimes uses `01_original`, `02_working` and `03_final`. *(01:15:43)*

## 14. More commands to run, but each piece does one thing ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:16:05–01:18:16*

- **Q:** Relate Git's split of `git checkout` into `git switch` and `git restore` to the split of `report.qmd` into scripts. What was gained in each case, and what does the report split cost you?
    - **A:** `git checkout` switched branches, reset files and more, which confused people. Splitting it gave each command one clear job: branches in one, restoring files in the other. Splitting the report likewise gives byte-sized pieces, each doing one task like a well-written function, so a fix or edit touches a small file. The cost is that the report no longer builds with one `uv run quarto render report.qmd` (or its `docker compose` equivalent). Every script that makes the report's inputs must run first, and that order must be documented. *(01:17:47)*

## 15. Validation at each step, parallel runs, and DAGs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:18:16–01:21:01*

- **Q:** Break down where data validation checks sit in the penguins pipeline, and point out what separate script files make possible while the model is fitting.
    - **A:** Validation doesn't all have to run at the end. Right after loading, you check that the data has the expected rows (344) and columns. After cleaning and processing, you check that no missing values are left. Because each step is a separate file, you can open another terminal and run the validation checks while the model fits. Tools that automate those parallel runs are where the course goes next week. *(01:18:56)*

- **Q:** Correlate the computational graph of an analysis with Git history: what plays the role of a node and of a branch in each, and what has to be true of how everyone runs the commands?
    - **A:** Both are directed acyclic graphs (DAGs). In Git, the graph is the history of the files, and branches are parallel work. In the analysis, each node is a computation step, which could in theory run in parallel, and the edges give the main execution order; branches are parallel compute. Folders and subfolders, the one tricky part not shown, are why the whole team must run all code from the root of the repository. If people `cd` around, everyone ends up with a different command. *(01:20:25)*

---

- prompt: prompt-recall-4-analyze.md @ 65eb21c
- prompt-hash: 7dde50dd5ebf
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ 156a0e3ad335, links and section references removed
