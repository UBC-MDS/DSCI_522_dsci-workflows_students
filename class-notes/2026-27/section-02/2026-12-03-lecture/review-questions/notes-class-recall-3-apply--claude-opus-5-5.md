# Quarto reports and a script pipeline: review questions, tier 3 — Apply

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Making the report run: a `uv` project

*00:04:46–00:10:50*

- **Q:** You clone `2026-12-03-quarto-pipelines` and run `uv run quarto render report.qmd`. It stops with `ModuleNotFoundError: No module named 'yaml'` and "Jupyter is not available in this Python installation." In order, what do you run and edit to make the render work?
    - **A:** First run `uv init --bare` to create a `pyproject.toml`. Next, list the report's packages, including `jupyter`, as dependencies in it. Then run `uv sync` to resolve, lock and install them, and run `uv run quarto render report.qmd` again. The folder was never set up as a `uv` project, so nothing the report needs was installed. *(00:07:02)*

- **Q:** You get the "Jupyter is not available" error from `uv run quarto render report.qmd`, so you drop `uv` and run plain `quarto render report.qmd`. Predict the result.
    - **A:** It fails with the same error. Without `uv`, Quarto uses whatever Python your machine has by default, and depending on how Python was installed, that Python may not have what the report needs. *(00:06:30)*

- **Q:** You run `uv init --bare` and then `uv sync` straight away. The output says "Resolved 1 package", and the render still fails. What did you skip?
    - **A:** You never listed the dependencies in `pyproject.toml`. That first `uv sync` only creates the `.venv` folder; there is nothing to install yet. Add the packages to `pyproject.toml` and run `uv sync` again. *(00:08:04)*

- **Q:** You are writing the dependency list for a Python Quarto report that uses `palmerpenguins`, `pandas`, `matplotlib` and `scikit-learn`. Which package must you add even though the report never imports it, and why?
    - **A:** Add `jupyter`. Quarto runs every language other than R through Jupyter: Jupyter sends the code to Python, captures the output and returns it to Quarto. Without Jupyter the Python chunks cannot run. *(00:10:11)*

- **Q:** A teammate needs exactly the same versions as you of every package, including the packages your dependencies pull in. Which file gives them that: `pyproject.toml` or the lock file?
    - **A:** The lock file, `uv.lock`, which `uv sync` creates. It records every dependency down the entire chain, not only the direct dependencies. `pyproject.toml` lists only direct dependencies, and by default with `>=` constraints. *(00:09:46)*

- **Q:** You are working on an R-based Quarto project rather than a Python one managed by `uv`. What do you change about the render command?
    - **A:** You can typically use `quarto render` on its own. The `uv run` prefix is needed only because the Python project's environment is managed by `uv`. *(00:05:02)*

## 2. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Q:** The front matter of `report.qmd` lists `html` and `typst` under `format:`. Predict what `uv run quarto render report.qmd` produces.
    - **A:** It renders the document twice and produces both `report.html` and `report.pdf`, the PDF being compiled through Typst. Both are produced because both formats are listed in the YAML. *(00:11:40)*

- **Q:** You need only the HTML version of `report.qmd` this time, but you don't want to edit its YAML. What do you add to the render command?
    - **A:** Add `--to html`. The `--to` flag overrides the `format:` section of the front matter. Keeping the default formats in the YAML lets the everyday command stay simple. *(00:11:40)*

- **Q:** The HTML version of your report has a table of contents, but the PDF doesn't. What do you change?
    - **A:** Add `toc: true` under the `typst` (PDF) format as well as under `html`. Each output format has its own options, so setting it for one format doesn't force it into the other. *(00:12:10)*

- **Q:** Your report has to follow your company's colours, logos and fonts. Which file do you add?
    - **A:** Add a `_brand.yml` file. It specifies colours, logos and fonts, and Quarto applies most or all of them to the document. *(00:13:01)*

## 3. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** You label a header `# Data {#sec_data}` and refer to it as `@sec_data`. Predict what happens, and fix it.
    - **A:** The cross-reference won't work, because the prefix must use a dash. Rename the label to `{#sec-data}` and refer to it as `@sec-data`. Quarto is strict here: an underscore simply won't work. *(00:14:11)*

- **Q:** Your report cites "Section 4.6.3" in several places, and you need to insert a new section before it. How do you avoid renumbering every reference by hand?
    - **A:** Give each header an explicit label such as `{#sec-...}` and write `@` plus that label in the text. Quarto numbers the sections and fills in the reference text for you. Renumbering by hand, even with find-and-replace, would also clobber the existing 4.6.4 references. *(00:14:23)*

- **Q:** You label a figure `figure-fit` and a table `table-species`, and the references don't resolve. What do you change?
    - **A:** Use the exact prefixes: `fig-` for figures, `tbl-` for tables and `sec-` for sections, for example `fig-fit` and `tbl-species`. Quarto will not work out a longer word like "figure". *(00:16:48)*

- **Q:** You rely on Quarto's automatic label taken from the header text, and the reference breaks for a header with a space in it. What do you do?
    - **A:** Add an explicit label in curly braces, such as `{#sec-intro}`. An automatic label may work for a single word, but a space in the header text breaks it. *(00:15:15)*

- **Q:** You want a link that opens the HTML report and scrolls straight to its Results section. What gives you that link?
    - **A:** Use the section label, for example `{#sec-results}`. In HTML a label becomes an anchor, an extra piece of the URL that makes the page scroll to that section. *(00:15:40)*

## 4. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** You want to cite a new paper in `report.qmd`. In order, what do you do?
    - **A:**
        1. Look the paper up on Google Scholar, click the citation button and copy the BibTeX entry into `references.bib`, filling in any missing metadata.
        2. Make sure the front matter has `bibliography: references.bib`.
        3. Cite the paper in the text with `@` followed by the entry's key, the first word inside the braces.

      *(00:19:03)*

- **Q:** You change the key of the pandas entry in `references.bib` from `mckinney2010` to `pandas`, but the text still says `[@mckinney2010]`. Predict the result, and fix it.
    - **A:** The citation no longer links up, because the key in the `.bib` file and the `@` reference in the text must match. Update the text to `@pandas`, or keep the original key. *(00:19:36)*

- **Q:** Your report must end with the references, followed by an appendix. How do you control where the reference list appears?
    - **A:** Add your own references section where you want it. In `report.qmd` this is `# References {.unnumbered}` followed by a `::: {#refs}` div, with the appendix after it. Otherwise, some output types just add the references at the very bottom. *(00:20:07)*

- **Q:** You submit the same report to a venue that wants a different citation style, such as numbered brackets instead of "McKinney, 2010". What do you edit?
    - **A:** Change the citation style setting (MLA, Chicago and so on), not the text of the report. Every citation is generated from the BibTeX file, so Quarto reformats all of them for you. *(00:22:19)*

## 5. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** The plotting chunk in `report.qmd` already has a `#| fig-cap:` caption. What do you add so the text can say `@fig-fit`?
    - **A:** Add `#| label: fig-fit` to the chunk. With the label, Quarto numbers the figure and resolves `@fig-fit` to "Figure 1" and so on. A table chunk works the same way with a `tbl-` label. *(00:23:14)*

- **Q:** You write "the counts by species are in @tbl-species" and expect "(Table 1)" in parentheses. Predict what renders.
    - **A:** It renders as just "Table 1", without parentheses. A reference inserts only the raw text, so if you want parentheses you type them yourself, as in `(@tbl-species)`. *(00:23:53)*

- **Q:** You give a code-produced table the label `species` with no prefix. Why does `@species` fail to read "Table 1"?
    - **A:** Quarto uses the `tbl` or `fig` prefix to decide whether the reference reads "Table" or "Figure". Without it, Quarto cannot tell what the object is. Rename the label to `tbl-species`. *(00:23:44)*

- **Q:** You want to write "in Equation 3" in your report. How do you set that reference up?
    - **A:** Label the equation with an `eq-` prefix and refer to it with `@` and the label. The same label-and-`@` pattern used for sections, tables and figures applies. *(00:24:28)*

## 6. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** You typed "344 penguins" into your report text, and then the data set is updated. What goes wrong, and what do you write instead?
    - **A:** The report goes out of date, because the number is hard-coded. Write inline code such as `` `{python} len(penguins)` `` instead. The value is computed every time the report renders; in the demo it rendered as 333, after `dropna()`. *(00:25:38)*

- **Q:** You want to quote the model's R² in a sentence, but `r2` has seven decimal places. How do you show two?
    - **A:** Format the value inline, for example `` `{python} round(r2, 2)` ``, or use a Python f-string. Python runs the inline code and inserts the formatted result into the sentence. *(00:27:03)*

- **Q:** You want an executive summary at the top of the report that quotes the R². The model is fitted further down. Predict the problem, and fix it.
    - **A:** It fails, because the report runs top to bottom and `r2` doesn't exist yet at the top. Precompute the value somewhere else, save it (for example with `pickle`) and load it near the start of the report. *(00:28:32)*

- **Q:** You are tempted to run cross-validation inside an inline expression or a report chunk. What do you do instead, and why?
    - **A:** Run the heavy computation in a separate script and have the report load only the saved result. Putting real computation back into the report "completely negates" the point of moving it out, which is fast rendering. Keep inline code to small calculations such as `len(penguins)`. *(00:30:19)*

- **Q:** You fix a misspelled word in the report, and re-rendering takes three hours. What does that tell you to change?
    - **A:** The analysis is running inside the report. Move that compute into scripts that save their results, so the report only loads them and a typo fix renders quickly. *(00:30:45)*

## 7. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** You cut the introduction text out of `report.qmd` and paste it into `intro.qmd`, then render. Predict the result, and complete the change.
    - **A:** The introduction is missing from the rendered report, because nothing refers to `intro.qmd` yet. Add `{{{< include intro.qmd >}}}` under `# Introduction {#sec-intro}` in `report.qmd`. The rendered report then looks exactly as it did before. *(00:33:18)*

- **Q:** A child document in its own subfolder loads a data set with a path relative to that subfolder. The main report in another folder includes it, and the load fails. Why, and what do you change?
    - **A:** `include` copies and pastes the child's text into the parent before rendering, so the working directory is the main report's. Write the child's paths relative to the main document. The child does not run on its own and send its output back. *(00:35:29)*

- **Q:** You give `intro.qmd` its own YAML header with `format: html`, then include it in `report.qmd`. What should you expect, and what do you do?
    - **A:** The header is pasted into the middle of the parent, and your mileage will vary in what Quarto does with it. Leave the YAML header out of child documents. *(00:36:25)*

- **Q:** Your group keeps getting merge conflicts because everyone edits the same long `report.qmd`. How do you restructure it?
    - **A:** Split the sections into separate files, such as `intro.qmd`, and include each one into the main report. Each person then edits a different file. This reduces merge conflicts and keeps you focused on the section you are working on. *(00:31:45)*

- **Q:** A workshop schedule appears in several slide decks and on the introduction page, and you keep updating it in several places. What do you do?
    - **A:** Put the schedule in its own QMD or Markdown file and include it everywhere it appears. You then edit it in one place, and every page and slide deck updates on the next render. *(00:38:54)*

- **Q:** You want your repository's README to read exactly the same as the front page of your Quarto website. How do you keep the two in sync?
    - **A:** Keep the text in the README file and include it in the website's front-page Quarto document. Because `include` pastes the text in, the two pages are always identical. *(00:38:22)*

## 8. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** Your report is in a `reports` folder. One teammate runs `cd reports` and renders from there, while another renders from the root. Now scripts are moving into other folders. What do you agree on?
    - **A:** Document where every command runs, which is typically the root of the project, and have everyone use it. `cd`-ing into a folder only works while the report is self-contained. Once files are split across folders, people end up with different commands and broken paths. *(00:42:41)*

- **Q:** The render button in your IDE produces the report, but the same render fails from the terminal. Which do you trust, and what do you fix?
    - **A:** Trust the terminal and fix the project so it renders from the command line, at the project root. IDE buttons guess the working directory, and in projects with folder structures they can stop working or work only inside the IDE. The terminal is the common denominator that everything can run in. *(00:45:21)*

- **Q:** You move a Jupyter notebook into a new subfolder, and its file paths break. What is one way to avoid this?
    - **A:** Execute the notebook from the command line instead of in JupyterLab, so the working directory stays in one place. Jupyter changes the working directory to the notebook's folder whenever it runs code, which is why moving the file breaks its paths. *(00:43:17)*

- **Q:** You want Quarto to treat your repository's root as the starting point for every command and file path. Which file do you add, and what is the minimum it needs?
    - **A:** Add a `_quarto.yml` at the root. The demo's file contains `project:` with `type: default`, and an empty file probably suffices for this project. When Quarto sees the file where you run commands, it treats that folder as the project root. *(00:46:19)*

## 9. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** You move the loading chunk from `report.qmd` into `get_data.py` and render the report straight away. Predict the result.
    - **A:** It fails with `NameError: name 'penguins' is not defined`, at the cleaning chunk `penguins = penguins.dropna()`. You took out the code that created `penguins`, so the report refers to a variable that no longer exists. *(00:57:38)*

- **Q:** You then run `uv run get_data.py --output penguin.csv` and render the report again. Does it work?
    - **A:** No, it fails with the same `NameError`. `penguin.csv` now exists, but the report never reads it, so `penguins` is still undefined. The report needs a chunk that loads the saved data. *(00:59:15)*

- **Q:** Complete `get_data.py` so that `uv run get_data.py --output penguin.csv` works. Which decorators and function signature do you need?
    - **A:** Decorate `main` with `@click.command()` and `@click.option("--output", required=True, help="where penguins gets saved")`. Define it as `main(output)`, and keep the `if __name__ == "__main__": main()` guard. Forgetting to give `main` the `output` parameter is a common mistake. *(00:57:04)*

- **Q:** You write the data with `penguins.to_csv(output)` and find an unexpected extra column in `penguin.csv`. What do you change?
    - **A:** Use `penguins.to_csv(output, index=False)`. Otherwise pandas writes its row index into the CSV as an extra column. *(00:56:10)*

## 10. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** You run `uv run clean_data.py --input penguin.csv --output clean.csv` and get `TypeError: main() missing 1 required positional argument: 'output'`. What does that tell you?
    - **A:** `main(input, output)` expects an `output` argument, but `click` never registered an `--output` option to supply it. The option decorators are wrong. Give each option its own `@click.option(...)` line. *(01:03:48)*

- **Q:** You try `@click.options(...)` and get `AttributeError: options. Did you mean: 'option'?`. What is the fix?
    - **A:** Use the singular decorator, once per option: `@click.option("--input")` and `@click.option("--output")`. "Each option is its own thing." *(01:04:55)*

- **Q:** Starting from a clean clone, in what order do you run the scripts to produce `clean.csv`?
    - **A:**
        1. `uv run get_data.py --output penguin.csv`
        2. `uv run clean_data.py --input penguin.csv --output clean.csv`

      The cleaning script reads the file the first script saved, so `get_data.py` must run first. *(01:03:30)*

- **Q:** You want to keep EDA code that reads the clean data and writes exploratory output, which no later step uses. How does it fit into the chain?
    - **A:** Make it its own script that takes the clean data set as input and saves its results. Not every step has to feed another; some only consume. It is still worth saving exploration code, because those results come up in meetings. *(01:03:02)*

- **Q:** Your EDA needs every column, but your model needs a narrower cleaned data set. How do you set up the cleaning?
    - **A:** Have the cleaning step write two clean data sets, one for EDA and one for the model's preprocessing. This creates a parallel fork in your compute. Changing the cleaning script regenerates whatever later steps need. *(01:05:43)*

## 11. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Q:** Your project folder now holds `clean_data.py`, `get_data.py` and more scripts, and the run order isn't obvious. How do you rename them?
    - **A:** Add order prefixes, such as `01_get_data.py` and `02_clean_data.py`. The execution order is then obvious from the filenames. *(01:06:31)*

- **Q:** After numbering the scripts, do you still need the run order in your README?
    - **A:** Yes. You still have to document the order in the README; the numbers help, but they don't replace it. *(01:06:54)*

- **Q:** You keep typing out `uv run 01_get_data.py` in full, or dragging the file in from Finder. What is faster?
    - **A:** Type `uv run 01` and press Tab, and the shell completes the filename. Dragging works, but it needs a GUI. For a script right in front of you, typing a prefix and pressing Tab is easier. *(01:07:08)*

## 12. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** The loading and cleaning code is now in scripts, and `report.qmd` still fails with `NameError` on `penguins`. What do you add to the report?
    - **A:** Add a chunk at the top that loads the precomputed data, such as `penguins = pd.read_csv("clean.csv")`. Mark it `#| include: false` so it doesn't appear in the output. The report then reads only what it needs from the pipeline. *(01:09:28)*

- **Q:** A teammate clones the finished repository and runs only `uv run quarto render report.qmd`. Predict the result, and give them the full order.
    - **A:** The render fails, because `clean.csv` doesn't exist yet. Run `uv run get_data.py --output penguin.csv`, then `uv run clean_data.py --input penguin.csv --output clean.csv`, then `uv run quarto render report.qmd`. The data must be fetched and cleaned before the report can render. *(01:11:04)*

- **Q:** The `value_counts()` table chunk in the report keeps growing into a complicated summary. What do you do with it?
    - **A:** Move the calculation into a small script that saves the summary table, and have the report load that table. Simple code like `value_counts()` can stay in the report. Once it gets complicated, a separate script is easier to find, fix and test interactively. *(01:10:19)*

- **Q:** You also want a separate missing-data report alongside the main report. Where does it get its data?
    - **A:** Write it as another QMD file that reads the clean (or pre-clean) data set the pipeline already saved. Because the data exists on its own, any side report can use it without rerunning the main report. *(01:11:45)*

## 13. Intermediate files, formats and data folders ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:12:25–01:16:05*

- **Q:** You move model fitting into its own script. What does it save, and how does the report use the result?
    - **A:** The script reads the clean data set and saves the fitted model as a pickle or joblib object. The report loads that object and calls, for example, `model.score(...)` to get R². *(01:12:58)*

- **Q:** Cleaning and model fitting each take an hour, and you need to tweak only the model. In a pipeline of separate scripts, what do you rerun?
    - **A:** Rerun only the model step and whatever is downstream of it, not the cleaning step upstream. With everything inside the report, you would spend two hours of compute to fix one thing. *(01:13:54)*

- **Q:** Even a thirty-second data-cleaning step is slowing you down while you iterate on models. What do you do?
    - **A:** Move that compute into its own step, save its result, and load the saved file while you work on models. In effect you are building your own cache. Any wait like that stops you from working as fast as you want. *(01:14:47)*

- **Q:** Your pipeline writes intermediate files that only this report uses. Where do you keep them, and can you delete them?
    - **A:** Keep them in an intermediate folder between the original and final data folders, for example `02_working` between `01_original` and `03_final`. They are only time-saving calculations, so you can delete them and regenerate them whenever you like. *(01:15:43)*

## 14. More commands to run, but each piece does one thing ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:16:05–01:18:16*

- **Q:** Your README says to run the report with a single `docker compose` command that executes `uv run quarto render report.qmd` in the container. You have since moved the code into scripts. What must you update?
    - **A:** Document every command that produces what the report needs, in order, before the render command. That one command no longer works on its own, because the report depends on files the scripts generate. *(01:16:18)*

- **Q:** You want to switch to another branch. Which command do you reach for: `git checkout` or `git switch`?
    - **A:** Use `git switch`. The old `git checkout` did many jobs and confused people, so it was split into commands with one clear job each, and `git switch` is the one for branches. *(01:17:47)*

- **Q:** `git status` shows that `report.qmd` is modified, and you want to discard those changes. Which command fits?
    - **A:** Use `git restore report.qmd`. It is the command split out of `git checkout` for resetting files, and `git status` itself suggests `git restore <file>` for discarding changes. *(01:17:47)*

## 15. Validation at each step, parallel runs, and DAGs

*01:18:16–01:21:01*

- **Q:** You have written all your data validation checks to run at the end of the analysis. Where could the row-count and column checks go instead?
    - **A:** Put them right after the data is loaded: check that it has 344 rows and the expected columns. Validation can sit at each step of the pipeline instead of all at the end. *(01:18:37)*

- **Q:** What validation check fits right after `clean_data.py` produces `clean.csv`?
    - **A:** Check that no missing values remain. Each step's check matches what that step was supposed to do, so after cleaning, it confirms the cleaning worked. *(01:18:56)*

- **Q:** Your model script takes a long time to fit, and your validation checks are separate scripts. How can you run them at the same time?
    - **A:** Open another terminal and run the validation commands while the model fits. Because the steps are separate files, the independent nodes of the computational graph can run in parallel. Workflow tools can automate this. *(01:19:24)*

---

- prompt: prompt-recall-3-apply.md @ 65eb21c
- prompt-hash: 49276171f719
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ a10966662fe6, links and section references removed, diagrams removed
