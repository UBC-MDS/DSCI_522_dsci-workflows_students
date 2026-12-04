# Quarto reports and script pipelines: review questions, tier 3 — Apply

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** You clone the `2026-12-03-quarto-pipelines` template and run `uv run quarto render report.qmd`. It stops with `ModuleNotFoundError: No module named 'yaml'` and "Jupyter is not available in this Python installation." What is wrong, and what fixes it?
    - **A:** Nothing in the folder sets it up as a `uv` project, so the Python that Quarto finds has none of the packages the report needs, Jupyter included. To fix it, run `uv init --bare`, list the report's dependencies (including `jupyter`) in `pyproject.toml`, run `uv sync`, and then render again. *(00:05:24)*

- **Q:** In the same fresh clone, you drop `uv` and run plain `quarto render report.qmd`. Predict the result.
    - **A:** It fails with the same `No module named 'yaml'` / "Jupyter is not available" error. Without `uv run`, Quarto uses whatever Python is installed on your machine by default, and that Python may not have what the report needs. *(00:06:30)*

- **Q:** Your group project is R-based rather than Python-based. What command do you typically use to render the report, compared with the Python demo?
    - **A:** Plain `quarto render report.qmd` is typically enough for an R-based project. A Python project managed by `uv` needs `uv run quarto render report.qmd`, so the render uses the project's environment. *(00:05:02)*

- **Q:** You run `uv init --bare` and then immediately run `uv sync`, before editing `pyproject.toml`. Predict what `uv sync` does.
    - **A:** It creates the `.venv` folder but installs nothing: the log shows only "Resolved 1 package". Running `uv sync` alone isn't enough, because the dependencies still have to be listed in `pyproject.toml`. *(00:08:04)*

- **Q:** Starting from a fresh clone of the template, put in order the steps that get `report.html` and `report.pdf` built.
    - **A:** First run `uv init --bare` to create `pyproject.toml`. Next, add the dependencies to `pyproject.toml` (in the demo: `click`, `jupyter`, `matplotlib`, `palmerpenguins`, `pandas`, `pointblank`, `scikit-learn`). Then run `uv sync`, which resolves the packages, writes `uv.lock` and installs from it. Finally, run `uv run quarto render report.qmd`. *(00:09:35)*

- **Q:** Your report contains only Python chunks, and none of them imports Jupyter. You remove `jupyter` from `pyproject.toml` to slim down the environment. Predict what happens when you render.
    - **A:** The render fails again with the "Jupyter is not available" error. Quarto runs every language other than R through Jupyter. Jupyter sends the code to the language, captures the output and returns it to Quarto, so `jupyter` must stay in the dependencies. *(00:10:11)*

- **Q:** Your report uses `palmerpenguins`, which already pulls in `pandas`. Should you still list `pandas` in `pyproject.toml`?
    - **A:** Either choice works. `pandas` is already part of what `palmerpenguins` installs, so you don't strictly need it, but listing it explicitly is totally okay. *(00:08:16)*

- **Q:** A teammate needs to know the exact version of a package that none of you listed in `pyproject.toml`, such as `pyzmq`. Which file do they check?
    - **A:** They check `uv.lock`. `pyproject.toml` lists only your direct dependencies, while the lock file records every dependency down the entire chain, and `uv sync` installs from it. *(00:09:46)*

## 2. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Q:** The front matter of `report.qmd` lists `html` and `typst` under `format:`. Predict what `uv run quarto render report.qmd` produces.
    - **A:** It renders the document twice and produces both `report.html` and `report.pdf`, the PDF compiled through Typst. You never named a format on the command line, so Quarto builds every format listed under `format:`. *(00:10:44)*

- **Q:** You want only the HTML version of `report.qmd` for one quick check, without editing the YAML. What do you add to the render command?
    - **A:** Add `--to html`. The flag overrides the `format:` section of the front matter. Keeping the default formats in the YAML lets your usual command stay simple. *(00:11:40)*

- **Q:** Your rendered PDF has no table of contents, but the HTML does. What do you change in the front matter?
    - **A:** Add `toc: true` under the `typst` format, as well as under `html`. Each output format has its own options, so you set the table of contents separately for every format you render. *(00:12:10)*

- **Q:** Your company wants its colours, logo and fonts applied to every Quarto report you write. Which file do you add?
    - **A:** Add a `_brand.yml` file. You specify the colours, logos and fonts there, and Quarto applies most or all of them to your document. *(00:13:01)*

## 3. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** You label a header `# Data {#sec_data}` and refer to it in the text as `@sec_data`. The reference doesn't work. What do you fix?
    - **A:** Change the underscore to a dash: `{#sec-data}` on the header and `@sec-data` in the text. This is the part of Quarto where you must watch dashes and underscores: it has to be `sec-`, and an underscore simply won't work. *(00:14:11)*

- **Q:** You label a plot `figure-fit` because it reads more clearly than `fig-fit`. Predict what happens when you cross-reference it.
    - **A:** Quarto won't recognise it as a figure. The prefixes are strict: `sec` for sections, `fig` for figures and `tbl` for tables, and Quarto won't work out that `figure` means a figure. *(00:16:56)*

- **Q:** Your report says "see Section 3" in several places, typed by hand. You now insert a new section before it. How should you have written those references so nothing needs editing?
    - **A:** Give the section an explicit label such as `{#sec-methods}` and write `@sec-methods` wherever you refer to it. Quarto then numbers the sections for you and updates every reference when sections move. Renumbering by hand, even with find-and-replace, risks clobbering other references that already use the new number. *(00:14:54)*

- **Q:** You rely on the automatic label Quarto takes from the header text "Data cleaning" instead of writing your own. What goes wrong, and what do you do instead?
    - **A:** You can sometimes get away with an automatic label taken from the header text, but a space in the header breaks it. Write an explicit label in curly braces, such as `{#sec-cleaning}`. *(00:15:15)*

- **Q:** You want to send a colleague a link that opens your HTML report scrolled straight to its Results section. What makes that possible?
    - **A:** The section label, `# Results {#sec-results}`. In HTML it becomes an anchor: an extra piece of metadata in the URL, so the link opens the page and scrolls down to that section. *(00:15:40)*

## 4. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** You need to cite a new paper in `report.qmd`. Put in order the steps that get it from Google Scholar into the rendered citation.
    - **A:** Look the paper up on Google Scholar, click the citation button, choose BibTeX, and copy the entry into `references.bib`, filling in any missing metadata. Then cite it in the text with `@` followed by the entry's key, the first word inside its braces. The front matter must also contain `bibliography: references.bib`. *(00:19:03)*

- **Q:** In `references.bib` you rename the key `mckinney2010` to `pandas2010`, but the report still says `[@mckinney2010]`. Predict the result, and fix it.
    - **A:** The citation no longer resolves, because the key and the `@` reference have to link up. Change the text to `[@pandas2010]`, or keep the original key in the `.bib` file. *(00:19:36)*

- **Q:** Your report ends with an appendix, and the reference list should come before it, not after. What do you add to `report.qmd`?
    - **A:** Add a references section where you want the list, as the demo does with `# References {.unnumbered}` followed by a `::: {#refs}` div, and put the appendix after it. Without it, some output types simply add the references at the very bottom. *(00:20:25)*

- **Q:** A journal wants bracketed citation numbers instead of the author–year form ("McKinney, 2010") your report renders now. What do you change?
    - **A:** Change the citation style Quarto uses, not the text. Because every citation comes from the BibTeX file through Quarto's citation handling, switching to another format (MLA, Chicago and so on) needs no manual edits to the report's sentences. *(00:22:19)*

## 5. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** Your table chunk already has `#| tbl-cap: ...`, but writing `@tbl-species` in the text doesn't produce a reference. What is missing?
    - **A:** The chunk needs a label option: `#| label: tbl-species`. Once the chunk carries that label, `@tbl-species` in the text renders as a numbered table reference. *(00:22:53)*

- **Q:** You write "The species counts are shown @tbl-species." and expect "(Table 1)" in the output. Predict what renders, and fix it.
    - **A:** It renders as just "Table 1", because a reference inserts only the raw text. Write the parentheses yourself, as in `(@tbl-species)`. Leave them off when the reference is part of the sentence, as in "in Table 1". *(00:23:53)*

- **Q:** You give the regression plot chunk the label `tbl-fit` instead of `fig-fit`. Predict how a reference to it reads.
    - **A:** Quarto treats it as a table, so the reference reads "Table …" instead of "Figure …". The prefix tells Quarto whether the item is a table or a figure, and that decides what the reference text looks like. *(00:23:44)*

- **Q:** Your report for another course has equations you want to refer to as "equation 3". How do you label them?
    - **A:** Label them with the `eq-` prefix and refer to them with `@`, the same way as sections, tables and figures. *(00:24:28)*

## 6. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** Your report says "344 penguins remain", typed by hand. A new version of the data arrives. What goes wrong, and how do you rewrite the sentence?
    - **A:** The hard-coded 344 goes out of date when the data changes. Use inline code instead, such as `` `{python} len(penguins)` ``. Python runs it during the render and inserts the result into the sentence. *(00:25:38)*

- **Q:** `report.qmd` drops rows with missing values and then says `` `{python} len(penguins)` `` penguins remain. Predict the number that appears in the rendered report.
    - **A:** 333. The number comes from code that actually ran on the cleaned data, not from the raw data set's 344 rows. *(00:27:15)*

- **Q:** Your sentence about model fit prints the R² with many decimal places. How do you show two decimal places?
    - **A:** Format the value inline, for example `` `{python} round(r2, 2)` `` as in the demo, or with a Python f-string. You don't want the full seven-decimal value in a sentence. *(00:27:03)*

- **Q:** You add an executive summary at the top of `report.qmd` that quotes the R², but `r2` is only computed in a later Methods chunk. Predict what happens, and fix it.
    - **A:** The inline code fails, because the report still runs top to bottom and `r2` doesn't exist yet at that point. Precompute the value somewhere else, save it, and load it at the start of the report before you use it. *(00:28:32)*

- **Q:** Fixing a misspelled word in your report takes hours, because the report loads a million-row data set and runs cross-validation in its chunks. What do you change?
    - **A:** Move the heavy computation into scripts that save small results, such as a summary table, and have the report only load those. Putting full compute in the report negates the point of refactoring it out, and you shouldn't rerun a three-hour analysis just to fix a typo. *(00:30:45)*

## 7. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** Two teammates keep getting merge conflicts because both edit different sections of one long `report.qmd`. How can you restructure the report?
    - **A:** Split the sections into separate child documents, such as `intro.qmd`, and include them in the main report. Each person then works in their own file. That reduces conflicts and keeps you from editing unrelated text. *(00:32:24)*

- **Q:** You cut the introduction text out of `report.qmd`, paste it into `intro.qmd`, and render. Predict the result, and complete the change.
    - **A:** The introduction is gone from the rendered report, because nothing refers to `intro.qmd` yet. Under the Introduction header, add `{{{< include intro.qmd >}}}`, and the rendered report looks the same as before. *(00:33:18)*

- **Q:** A child document in another folder loads a data file with a path relative to its own folder. Predict what happens when the main report includes it.
    - **A:** The path breaks. An include copies the child's text into the main document and then renders, so relative paths resolve from the main report, not from the child's folder. It doesn't go to the child, run its code and bring the output back. *(00:35:36)*

- **Q:** You give `intro.qmd` its own YAML header with `format: html`, so you can preview it on its own. What risk does that create when `report.qmd` includes it?
    - **A:** The header gets pasted into the middle of the main document, and your mileage will vary in what Quarto does with it. Leave the YAML header out of child documents. *(00:36:39)*

- **Q:** A workshop schedule appears in several slide decks and on a website's front page, and you keep forgetting to update one of them. What do you do?
    - **A:** Put the schedule in its own `.qmd` or Markdown file and include it everywhere it appears. You then edit it in one place, and every page and slide deck updates. The same trick makes a README identical to a website's front page. *(00:38:54)*

## 8. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** One teammate runs `cd reports` and then renders. Another renders from the repository root. Now that scripts save and load files, their paths keep disagreeing. What do you agree on?
    - **A:** Agree on one place where every command runs, typically the root of the project, and document it. Running from inside `reports` only worked while everything was self-contained in one report, and you don't want to `cd` into every folder and back out. *(00:42:41)*

- **Q:** The Render button in your IDE builds the report, but the same render fails from the terminal. What do you do?
    - **A:** Make the terminal command work, run from the project root, and use that. IDE buttons guess the working directory and can stop working in projects with folder structures. The terminal is the common denominator that everything can run in. *(00:45:21)*

- **Q:** You move a Jupyter notebook into a new subfolder, and its file paths break. How do you avoid this?
    - **A:** Execute the notebook from the command line instead of in JupyterLab. Jupyter changes the working directory to the notebook's folder; running it from the terminal forces one working directory, so the paths don't need to change. *(00:43:17)*

- **Q:** Your `.qmd` files live in subfolders, and you want Quarto to treat the folder you run commands from as the starting point for finding files. What do you add?
    - **A:** Add a `_quarto.yml` file there. The demo's file contains `project:` with `type: default`, and an empty file would probably also do. When Quarto sees this file where you run commands, it treats that folder as the project root. *(00:46:19)*

## 9. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** You move the loading code from `report.qmd` into `get_data.py`, delete that chunk, and render the report. Predict the result.
    - **A:** The render fails with `NameError: name 'penguins' is not defined` in the cleaning chunk. The code that created `penguins` was taken out, and the report still tries to use it. *(00:57:38)*

- **Q:** After that failure, you run `uv run get_data.py --output penguin.csv` and render again. Predict the result, and say what is still missing.
    - **A:** It fails with the same `NameError`. The script wrote `penguin.csv`, but the report never loads any data. The report still needs a step that reads the data in, which in the demo became a cleaning script and a first chunk that reads `clean.csv`. *(00:59:15)*

- **Q:** Your `get_data.py` has `@click.option("--output", ...)`, but you define the function as `def main():`. What do you fix?
    - **A:** `main` must take the parameter: `def main(output):`. Click passes each option to the function as an argument, so the signature has to match the options. Forgetting this is an easy mistake to make. *(00:57:04)*

- **Q:** You save the penguins with `penguins.to_csv(output)`, and the CSV contains an unexpected extra column. What do you change?
    - **A:** Write `penguins.to_csv(output, index=False)`. Without `index=False`, pandas writes the row index as an extra column in the CSV. *(00:56:10)*

- **Q:** Using `get_data.py`, which defines a required `--output` option, write the command that saves the raw penguins to `penguin.csv` from the project root.
    - **A:** `uv run get_data.py --output penguin.csv`. It runs the script in the project's environment and passes the output path as an option, and `penguin.csv` appears in the folder. *(00:58:43)*

## 10. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** You run `uv run clean_data.py --input penguin.csv --output clean.csv` and get `TypeError: main() missing 1 required positional argument: 'output'`, even though `main(input, output)` takes both. What do you check?
    - **A:** Check how the options are declared. `--output` was never registered as an option, so Click never passed it to `main`. Declare each option with its own decorator: `@click.option("--input")` and `@click.option("--output")`. "Each option is its own thing." *(01:04:55)*

- **Q:** You write `@click.options("--input")` above `main` in `clean_data.py`. Predict the error, and fix it.
    - **A:** It fails with `AttributeError: options. Did you mean: 'option'?`, because Click has no `options`. Use `@click.option(...)`, singular, once for each option. *(01:04:49)*

- **Q:** Neither `penguin.csv` nor `clean.csv` exists yet. Put in order the commands that produce `clean.csv`.
    - **A:** Run `uv run get_data.py --output penguin.csv`, then `uv run clean_data.py --input penguin.csv --output clean.csv`. The cleaning script reads the file the first script saved, because a pipeline chains one step's output into the next step's input. *(01:03:30)*

- **Q:** Your EDA needs every column, but your model needs a cleaned subset. How do you structure the cleaning step?
    - **A:** Have the cleaning step save two clean data sets, one for EDA and one for the model's preprocessing. That creates a parallel fork in your compute. When you need different variables later, you change the cleaning script and it regenerates what the later steps need. *(01:05:43)*

- **Q:** One of your scripts produces five figures. How can you lay out its output?
    - **A:** Either give it individual output file names or have it write into an output directory; both are fine. A step can have one input and many outputs, and some steps, such as an EDA script, only consume their input. *(01:02:49)*

## 11. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Q:** A new teammate opens your repository and can't tell whether `clean_data.py` or `get_data.py` runs first. How do you make the order obvious?
    - **A:** Prefix the scripts with their position, such as `01_get_data.py` and `02_clean_data.py`, and keep documenting the run order in the README, which the course requires. The numbers make the execution order clear at a glance. *(01:06:54)*

- **Q:** Your scripts are numbered, and you're tired of typing `uv run 01_get_data.py` in full. What is the faster way?
    - **A:** Type `uv run 01` and press Tab, and the shell completes the rest of the file name. If you'll never go above ten scripts, even `1` plus Tab works. *(01:07:08)*

- **Q:** You usually type `uv run python` and then drag the script in from Finder to get its full path. When does that habit fail you, and what do you use instead?
    - **A:** It fails when you have no GUI to drag from. For a script right in front of you, typing a prefix and pressing Tab is easier anyway. Dragging makes the most sense for `cd` into a deeply nested folder. *(01:08:27)*

## 12. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** The loading and cleaning code now lives in `get_data.py` and `clean_data.py`. What do you add at the top of `report.qmd` so the remaining chunks still find `penguins`?
    - **A:** Add a hidden chunk (`#| include: false`) that runs `import pandas as pd` and `penguins = pd.read_csv("clean.csv")`. The variable is still called `penguins`, but its data comes from the precomputed clean CSV, so the report loads only what it needs. *(01:11:04)*

- **Q:** Put in order everything you must run for the refactored `report.qmd` to render.
    - **A:** Run `uv run get_data.py --output penguin.csv`, then `uv run clean_data.py --input penguin.csv --output clean.csv`, then `uv run quarto render report.qmd`. Each step needs the file the previous step saved: get the data first, then clean it, and only then can the report render. *(01:11:24)*

- **Q:** The `value_counts()` summary in your report chunk keeps growing more complicated. What do you do with it?
    - **A:** Refactor it into a small script that saves the summary table, and have the report load the result. A simple `value_counts()` can stay inline, but in a script it's obvious where the code lives, you can test it interactively in a REPL, and teammates can work on it without merge conflicts in the report. *(01:10:19)*

- **Q:** You want a separate report about missing data, apart from the main report. Where does it get its data?
    - **A:** It reads the clean or pre-clean data set the scripts already saved, as its own `.qmd` file. Because the clean data now exists on its own, you can build side reports from it without touching the main report. *(01:11:45)*

## 13. Intermediate files, formats and data folders ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:12:25–01:16:05*

- **Q:** You move the regression fit out of `report.qmd` into its own script. What does the script save, and what does the report do with it?
    - **A:** The script reads the clean data and saves the fitted model as a pickle or joblib object. The report loads that model object and calls something like `model.score(...)` to report the R², without refitting. *(01:13:19)*

- **Q:** Your pipeline goes get data → clean data → fit model → report. You change the model. Which steps do you rerun?
    - **A:** Only the model step and everything downstream of it, which here means the report. You don't rerun the steps upstream: fixing the model doesn't require re-cleaning the data. If each step took an hour, rerunning everything would waste hours of compute. *(01:13:54)*

- **Q:** Your cleaning step takes thirty seconds, and you rerun it every time you tweak a model. What habit applies?
    - **A:** Move that compute into its own step and save its result, so the model step just loads it. You are effectively making your own cache. Even a thirty-second wait slows you down when you're trying to iterate rapidly. *(01:14:47)*

- **Q:** Your intermediate data is very large, or it has a pandas column holding dictionaries, so CSV is a poor fit. What can you write instead?
    - **A:** Use a format such as Parquet for a very big file, or pickle files when a column holds things like dictionaries. The pipeline works the same way, with each step writing an output file for the next step to read. *(01:12:54)*

- **Q:** Some of your files are intermediate results that only this report uses. Where do they go, and how carefully must you preserve them?
    - **A:** Put them in an intermediate folder in the data folder, between original and final; for example, `01_original`, `02_working` and `03_final`, and the names don't matter. They can be deleted and recreated at any time, because the scripts regenerate them. *(01:16:01)*

## 14. More commands to run, but each piece does one thing ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:16:05–01:18:16*

- **Q:** Your README still says the report is built with a single `docker compose` command that runs `uv run quarto render report.qmd`. You have just split the analysis into scripts. What must change?
    - **A:** The README must list every command that generates the files the report needs, in order, before the render command. That one command no longer works on its own. That is the trade-off: more commands, in exchange for small, byte-sized pieces that are easy to fix. *(01:16:18)*

- **Q:** You want to move to another branch. Which command, from Git's own split of `git checkout`, do you use?
    - **A:** Use `git switch`. The old `git checkout` switched branches, reset files and more, which confused people, so it was refactored into commands with one clear job each. `git switch` is the one for branches. *(01:17:47)*

- **Q:** `git status` lists `report.qmd` as modified, and you want to throw away your working changes to it. Which command do you use?
    - **A:** Use `git restore report.qmd`, as the hint in the `git status` output suggests. It is the command split out of `git checkout` for resetting files, while `git switch` handles branches. *(01:17:47)*

## 15. Validation at each step, parallel runs, and DAGs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:18:16–01:21:01*

- **Q:** All of your data validation checks currently run at the very end of the analysis. Spread them across the pipeline: which checks go after `get_data.py`, and which go after `clean_data.py`?
    - **A:** Right after loading, check the raw data's shape: the expected row count (344 for the penguins) and the expected columns. After cleaning, check that no missing values remain. You don't need to run all the checks at the end. *(01:18:56)*

- **Q:** You place a "no missing values" check on `penguin.csv`, straight after `get_data.py`. Predict the result.
    - **A:** It fails. The raw data still has missing values, which is why `dropna()` takes it from 344 rows to 333. That check belongs after the cleaning step, on `clean.csv`. *(01:18:56)*

- **Q:** Your model takes a long time to fit, and you also want to run your validation checks on `clean.csv`. How can you save time?
    - **A:** Open another terminal and run the validation checks while the model fits. Because the steps are separate files, independent ones can run in parallel. Workflow tools can automate that later. *(01:19:24)*

---

- prompt: prompt-recall-3-apply.md @ 65eb21c
- prompt-hash: 49276171f719
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ 156a0e3ad335, links and section references removed, diagrams removed
