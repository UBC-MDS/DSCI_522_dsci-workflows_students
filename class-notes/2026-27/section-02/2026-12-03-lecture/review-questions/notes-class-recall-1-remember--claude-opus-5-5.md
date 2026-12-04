# Quarto reports and script pipelines: review questions, tier 1 — Remember

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Starting from a template repository

*00:00:03–00:04:46*

- **Q:** Where was the link to the class's starting repository posted?
    - **A:** In Slack. *(00:00:10)*

- **Q:** What is the name of the demo repository that was cloned in class?
    - **A:** `2026-12-03-quarto-pipelines`, under the instructor's account, cloned with `git clone git@github.com:chendaniely/2026-12-03-quarto-pipelines.git`. *(00:04:07)*

- **Q:** Which button in a GitHub repository's settings turns it into a template?
    - **A:** The **use as template** button. *(00:03:14)*

- **Q:** State the two reasons given for making the starting repository a template rather than a fork.
    - **A:** You can't really fork your own repositories, but you can use your own templates. A fork is typically for working on a collaborative software project, and this isn't a software project. *(00:03:31)*

- **Q:** What was the Quarto report in the template repository meant to stand in for?
    - **A:** It is a placeholder for the work in your group project or your individual assignments. *(00:04:33)*

## 2. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** What command renders `report.qmd` in a Python project managed by `uv`?
    - **A:** `uv run quarto render report.qmd`. *(00:04:55)*

- **Q:** What command is typically enough to render the report in an R-based project?
    - **A:** `quarto render` on its own, without `uv run`. *(00:05:02)*

- **Q:** What did the first `uv run quarto render report.qmd` print in the fresh clone?
    - **A:** `ModuleNotFoundError: No module named 'yaml'`, then "Jupyter is not available in this Python installation." *(00:05:24)*

- **Q:** List the Python environment tools besides `uv` that were named as ones you might use at a future workplace.
    - **A:** Conda, Pyenv (which the instructor used all of last year) and Pixi. *(00:05:57)*

- **Q:** Which command turned the folder into a `uv` project, and which file did it create?
    - **A:** `uv init --bare`, which created `pyproject.toml`. *(00:07:02)*

- **Q:** What did the first `uv sync` do, before any dependencies were listed?
    - **A:** It created the `.venv` virtual environment folder but installed nothing ("Resolved 1 package"). *(00:07:28)*

- **Q:** Where does the environment live locally, and is that where it lives in the Docker container?
    - **A:** Locally it is in the `.venv` folder. In the Docker container it is not; the environment is built in a different folder through environment variables. *(00:07:46)*

- **Q:** List the dependencies added to the demo's `pyproject.toml`.
    - **A:** `click`, `jupyter`, `matplotlib`, `palmerpenguins`, `pandas`, `pointblank` and `scikit-learn`. *(00:08:16)*

- **Q:** Which listed dependency is not strictly needed, and why?
    - **A:** `pandas`, because it already comes in with `palmerpenguins`. Listing it anyway is totally okay. *(00:08:16)*

- **Q:** Which package was named as an alternative to scikit-learn for fitting the demo's model?
    - **A:** The statsmodels package. *(00:08:52)*

- **Q:** What version constraint does `uv` put on dependencies by default, and in which course will you use this more formally?
    - **A:** Greater than or equal (`>=`), which has ramifications. You will use it more formally in DSCI 524, the packaging course. *(00:09:08)*

- **Q:** What three things does `uv sync` do once dependencies are listed in `pyproject.toml`?
    - **A:** It finds the packages, creates the lock file (`uv.lock`), and installs the packages from the lock file. *(00:09:35)*

- **Q:** What does the lock file contain that `pyproject.toml` does not?
    - **A:** Every dependency down the entire chain, not just the direct dependencies. *(00:09:46)*

- **Q:** Through what does Quarto execute every language other than R?
    - **A:** Through Jupyter, which sends the code to the language, captures the output and returns it to Quarto. *(00:10:11)*

## 3. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Q:** Which two output files did a single `uv run quarto render report.qmd` produce?
    - **A:** `report.html` and a PDF, `report.pdf`. The document was rendered twice. *(00:10:44)*

- **Q:** Which two formats are listed under `format:` in the demo report's front matter?
    - **A:** `html` and `typst`. *(00:11:33)*

- **Q:** Which command-line flag overrides the `format:` section of the YAML front matter?
    - **A:** The `--to` flag, as in `--to html` or `--to pdf`. *(00:11:40)*

- **Q:** Which YAML option, set under each format, adds a table of contents?
    - **A:** `toc: true`. Setting it under `typst` forces a table of contents into the PDF too. *(00:12:10)*

- **Q:** What is the special `_brand.yml` file used for?
    - **A:** It specifies colours, logos and fonts, and Quarto applies most or all of them to your document, for personal or company brand guidelines. *(00:13:04)*

## 4. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** How is a section label written in the demo's `report.qmd`?
    - **A:** In curly brackets after the header, with a hash and the `sec-` prefix, for example `# Introduction {#sec-intro}`. *(00:13:47)*

- **Q:** What mistake with the section prefix was flagged, and what happens if you make it?
    - **A:** Writing `sec_` with an underscore instead of `sec-` with a dash. It won't work: you have to be really mindful of dashes and underscores. *(00:14:11)*

- **Q:** What breaks an automatic section label taken from the header text?
    - **A:** A space in the header text. *(00:15:15)*

- **Q:** What are section labels called on the web, once rendered to HTML?
    - **A:** Anchors, or anchor links. They add metadata to the URL so a link can scroll straight to that section. *(00:15:40)*

- **Q:** What character does every cross-reference begin with?
    - **A:** The `@` symbol, followed by the label. *(00:16:21)*

- **Q:** Name the required label prefixes for sections, figures and tables.
    - **A:** `sec` for sections, `fig` for figures and `tbl` for tables. *(00:16:48)*

- **Q:** What happens if you prefix a figure label with the full word `figure` instead of `fig`?
    - **A:** It won't work. The prefixes are very strict, and Quarto will not figure it out. *(00:16:56)*

## 5. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** At a minimum, what source should a report document?
    - **A:** The data set. In the demo, that is the Palmer Penguins data set. *(00:17:59)*

- **Q:** List the works the demo's `references.bib` cites.
    - **A:** The Palmer Penguins data set, pandas, matplotlib and scikit-learn. You don't have to cite every package you use. *(00:17:59)*

- **Q:** What kind of entry does `references.bib` hold?
    - **A:** BibTeX entries, the way LaTeX handles bibliography entries. *(00:18:49)*

- **Q:** What does a BibTeX entry begin with, and what are typical values?
    - **A:** A type, probably `article`, and sometimes web. *(00:18:56)*

- **Q:** Where were you told to get BibTeX entries?
    - **A:** From Google Scholar: look up the work, click the citation, ask for BibTeX and copy the result. *(00:19:03)*

- **Q:** What is the first word inside a BibTeX entry, and how do you use it in the report?
    - **A:** It is the key for that citation, and you refer to it with `@` followed by the key. The two have to match. *(00:19:30)*

- **Q:** What YAML key tells Quarto where the references file is?
    - **A:** `bibliography`, as in `bibliography: references.bib`. *(00:19:36)*

- **Q:** What do you add at the very bottom of the report to control where the reference list goes?
    - **A:** A references section. In the demo, that is `# References {.unnumbered}` followed by a `::: {#refs}` div. *(00:20:07)*

- **Q:** Name the citation formats mentioned as ones Quarto can switch to without editing your text.
    - **A:** MLA and Chicago, among others. Everything comes from your BibTeX file. *(00:22:19)*

- **Q:** How did the pandas citation appear in the rendered HTML?
    - **A:** As "McKinney, 2010". *(00:22:39)*

## 6. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** What do you add to a code chunk that already has a table caption, so that the table can be cross-referenced?
    - **A:** The `label` option. *(00:22:53)*

- **Q:** What labels do the table and figure chunks in the demo's `report.qmd` carry?
    - **A:** `tbl-species` for the table and `fig-fit` for the figure. The render log shows them as cell names. *(00:23:14)*

- **Q:** What text does a table cross-reference such as `@tbl-species` insert?
    - **A:** Only the raw text, such as "Table 1". If you want parentheses, you write them yourself. *(00:23:53)*

- **Q:** What does Quarto HTML show when you hover over a cross-reference?
    - **A:** A preview of the item being referenced. *(00:24:19)*

- **Q:** What prefix labels an equation?
    - **A:** `eq-`. *(00:24:28)*

- **Q:** What kind of platform did the instructor call Quarto?
    - **A:** A technical publishing platform. *(00:24:47)*

## 7. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** What hard-coded penguin count was used to show how a report goes out of date?
    - **A:** 344. If the data updates, the hard-coded number makes the report out of date. *(00:25:38)*

- **Q:** In which languages can you write inline code in Quarto?
    - **A:** R, Python and Observable JS, plus others if you set them up. *(00:26:00)*

- **Q:** What is the syntax for running Python inline in a sentence?
    - **A:** A single backtick with the language in curly braces first, for example `` `{python} len(penguins)` ``. *(00:26:20)*

- **Q:** Which Python feature was named for formatting an inline value, such as an AUC to two decimal places?
    - **A:** An f-string. *(00:27:03)*

- **Q:** What penguin count appeared in the rendered demo report?
    - **A:** 333, and it comes from code that was actually run. *(00:27:15)*

- **Q:** In the course's "extreme" approach, which tool saves out each variable the report needs?
    - **A:** `pickle`. The report then begins with a series of pickle loads. *(00:29:13)*

- **Q:** What was flagged as completely negating the point of refactoring code out of the report?
    - **A:** Putting heavy computation, such as full cross-validation, back into the report. That completely negates doing the compute outside. *(00:29:51)*

- **Q:** What example was given of work you should never have to redo just to fix a typo?
    - **A:** Rerunning a three-hour analysis to fix a misspelling of "missing" in the report. *(00:30:45)*

## 8. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** Name the two problems with one big report document that child documents address.
    - **A:** Merge conflicts and separating one person's work from another's, and the fear of flipping through something like a 10,000-line file. *(00:31:45)*

- **Q:** What file was the introduction text moved into?
    - **A:** `intro.qmd`. *(00:32:48)*

- **Q:** What happened when the report was rendered right after the introduction text was moved out?
    - **A:** The introduction text was gone from the report. *(00:33:18)*

- **Q:** What are child documents called in Quarto?
    - **A:** An include. *(00:33:29)*

- **Q:** Reproduce the line that pulls `intro.qmd` back into `report.qmd`.
    - **A:** `{{{< include intro.qmd >}}}`, written with double curly angle brackets. *(00:33:37)*

- **Q:** What are commands written in `{{{< ... >}}}` called, and what other example was given besides `include`?
    - **A:** Shortcodes. Another example embeds a YouTube video from its ID. *(00:33:53)*

- **Q:** State exactly what `include` does when the report renders.
    - **A:** It finds the file, copies and pastes it in place, and then renders. It does not go to the file, run its code and bring back the output. *(00:35:36)*

- **Q:** What warning was given about relative paths inside a child document?
    - **A:** Because include is copy-paste, the working directory comes from the main report, not from the child's folder. A child in a separate folder can't simply be rendered on its own. *(00:34:51)*

- **Q:** What should you leave out of a child document, and why?
    - **A:** A YAML header. It gets copy-pasted into the middle of the parent, and your mileage will vary in what Quarto does with it. *(00:36:25)*

- **Q:** Name the two other uses of includes the instructor described.
    - **A:** Making a README identical to a Quarto website's front page, and writing a conference workshop schedule once and including it in every slide deck and page. *(00:38:10)*

## 9. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** In which folder do the group projects' `.qmd` files live?
    - **A:** A `reports` folder. *(00:41:33)*

- **Q:** From where are all of a project's commands typically run?
    - **A:** From the root of the project. *(00:42:41)*

- **Q:** What does Jupyter do to the working directory each time you run code in a notebook?
    - **A:** It changes the working directory to wherever the file is. *(00:43:05)*

- **Q:** What workaround was given for Jupyter's working-directory behaviour?
    - **A:** Don't execute the notebook in JupyterLab; execute it from the command line. *(00:43:17)*

- **Q:** What file tells Quarto that a folder is a project and the root for files and commands?
    - **A:** `_quarto.yml`. *(00:44:15)*

- **Q:** What does the demo's `_quarto.yml` contain?
    - **A:** `project:` with `type: default`, for rendering a single document. *(00:46:19)*

- **Q:** What simpler `_quarto.yml` would probably do for this project?
    - **A:** An empty `_quarto.yml` file. *(00:46:32)*

- **Q:** What is the optional bonus exercise in milestone 4?
    - **A:** Turning everything into a website instead of a single document. *(00:46:39)*

- **Q:** What warning was given about the render and preview buttons in RStudio and other IDEs?
    - **A:** In more complicated projects with folder structures they just stop working, or they work only in the IDE while the same render fails from the command line. *(00:45:21)*

## 10. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** What was named as technically wrong with the demo's model?
    - **A:** There is no train–test split. It was left out to reduce code. *(00:53:47)*

- **Q:** What is the Python version of ggplot2 called?
    - **A:** plotnine. *(00:53:55)*

- **Q:** What script did the data-loading code move into?
    - **A:** `get_data.py`. *(00:54:29)*

- **Q:** Which library, from last class, turned `get_data.py` into a command-line tool?
    - **A:** `click`. *(00:55:03)*

- **Q:** Which two decorators sit on `main` in `get_data.py`?
    - **A:** `@click.command()` and `@click.option("--output", required=True, help="where penguins gets saved")`. *(00:56:37)*

- **Q:** What happens if you leave out `index=False` when writing a CSV with pandas?
    - **A:** You get an extra, weird index column in the CSV. *(00:56:10)*

- **Q:** What mistake from the previous class did the instructor warn about when writing `main`?
    - **A:** Forgetting to pass the option into the function: `main` must take the `output` parameter. *(00:57:04)*

- **Q:** What error did the report render show after the loading code was removed?
    - **A:** `NameError: name 'penguins' is not defined`. *(00:57:38)*

- **Q:** What command runs `get_data.py`, and what file does it create?
    - **A:** `uv run get_data.py --output penguin.csv`, which creates `penguin.csv`. *(00:58:20)*

- **Q:** How did the instructor define a pipeline?
    - **A:** A sequence of things that get run in whatever order you want. *(00:58:57)*

## 11. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** What second script was created, and what does it do?
    - **A:** `clean_data.py`. It reads its input with `pd.read_csv(input)`, drops missing values, and writes its output with `index=False`. *(01:00:11)*

- **Q:** What command runs `clean_data.py` in the demo?
    - **A:** `uv run clean_data.py --input penguin.csv --output clean.csv`. *(01:03:30)*

- **Q:** What error did the first run of `clean_data.py` print?
    - **A:** `TypeError: main() missing 1 required positional argument: 'output'`. *(01:03:48)*

- **Q:** What error did the attempt with `@click.options(...)` print?
    - **A:** `AttributeError: options. Did you mean: 'option'?` *(01:04:49)*

- **Q:** How are the `--input` and `--output` options declared in the fixed `clean_data.py`?
    - **A:** Each option gets its own decorator: `@click.option("--input")` and `@click.option("--output")`. "Each option is its own thing." *(01:04:55)*

- **Q:** What did the instructor say you are literally doing when scripts form a pipeline?
    - **A:** Chaining inputs and outputs together: one script saves something out and the next reads it as input. *(01:02:20)*

- **Q:** Name the two ways a step can save many outputs, such as five figures.
    - **A:** As individual file names, or into an output directory. *(01:02:39)*

- **Q:** What example was given of a step that only consumes input?
    - **A:** An EDA script that reads the cleaned data and spits out exploratory output. *(01:03:02)*

- **Q:** For a complicated data-cleaning process kept in one script, what are its likely input and output?
    - **A:** The input is probably the raw data set, and the output is probably one cleaned data set. *(01:05:35)*

## 12. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Q:** What naming scheme makes a pipeline's execution order obvious?
    - **A:** A number prefix, such as zero one get data and zero two clean data. *(01:06:31)*

- **Q:** Where does this course require you to document the order your scripts run in?
    - **A:** In your README file. *(01:06:54)*

- **Q:** What key completes a numbered file name after you type `uv run 01`?
    - **A:** The Tab key. The instructor noted almost no one uses it. *(01:07:08)*

- **Q:** What habit was described for getting a script's full path, and when does it make sense?
    - **A:** Dragging the file from the Finder window into the terminal after `uv run python`. It works, and it makes sense for `cd` into deep folders. *(01:07:50)*

## 13. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** Which file does the refactored `report.qmd` load its `penguins` data from?
    - **A:** `clean.csv`, read with `pd.read_csv("clean.csv")` in a hidden chunk at the top. It is named `penguins`, but the data comes from the clean CSV. *(01:11:04)*

- **Q:** Which summary was considered simple enough to stay as code in the report?
    - **A:** The species value counts (`value_counts`). *(01:09:56)*

- **Q:** List the order the pipeline must run in before the report renders properly.
    - **A:** Get the data, then clean the data, then render the report. *(01:11:04)*

- **Q:** How should this week's deliverable compare with the week one deliverable?
    - **A:** It should be the same: the same text and code, all running, with the code taken out because it is more modular. *(01:11:28)*

- **Q:** What separate report has the instructor built from clean data in the past?
    - **A:** A separate missing-data report, as another `.qmd` file. *(01:11:45)*

## 14. Intermediate files, formats and data folders

*01:12:25–01:16:05*

- **Q:** Besides CSV, which file formats were named for passing data between steps?
    - **A:** Parquet for very big files, and pickle files, for example when a pandas column holds dictionary values. *(01:12:41)*

- **Q:** What does a scikit-learn modelling step output?
    - **A:** A pickle or joblib object of the fitted model. *(01:12:58)*

- **Q:** What did the instructor say the class is essentially creating with chained scripts?
    - **A:** A computational graph. *(01:13:33)*

- **Q:** When you fix the model, which code do you need to rerun?
    - **A:** Only the code downstream of the model, not upstream. You don't have to re-clean the data. *(01:13:54)*

- **Q:** What alternative to flat CSV files was mentioned for intermediate results?
    - **A:** A database, such as temporary database tables or a transaction table. *(01:14:54)*

- **Q:** Name the data subfolders the instructor sometimes uses.
    - **A:** `01_original`, `02_working` and `03_final`. The names themselves don't matter. *(01:15:43)*

## 15. More commands to run, but each piece does one thing

*01:16:05–01:18:16*

- **Q:** Name the two ways the report used to be built with a single command.
    - **A:** `uv run quarto render report.qmd`, or the same command run through `docker compose` in the container. *(01:16:18)*

- **Q:** Which old Git command was given as an example of a tool that did too many things?
    - **A:** `git checkout`, which switched branches, reset files and more, and confused a lot of people. *(01:17:28)*

- **Q:** Which two commands replaced the old `git checkout`, and what does each handle?
    - **A:** `git switch` for working with branches, and `git restore` for resetting files. *(01:17:47)*

- **Q:** In which course will the idea that each function does one task be covered more?
    - **A:** DSCI 524. *(01:17:17)*

## 16. Validation at each step, parallel runs, and DAGs

*01:18:16–01:21:01*

- **Q:** What data validation check was suggested right after loading the penguins data?
    - **A:** Check the row count, 344, or the number of rows with the expected columns. *(01:18:37)*

- **Q:** What validation check was suggested after cleaning?
    - **A:** That no missing values are left in the data. *(01:18:56)*

- **Q:** How can you run pipeline steps in parallel without any extra tools?
    - **A:** Open another terminal and run those commands, for example the validation checks while the model fits. *(01:19:24)*

- **Q:** What does DAG stand for?
    - **A:** Directed acyclic graph. *(01:20:00)*

- **Q:** Which familiar tool was compared to a computational graph?
    - **A:** Git: its history and branches are like the graph, except here the branches are parallel compute rather than parallel work. *(01:19:51)*

- **Q:** What was the one tricky thing not shown in class, and what rule goes with it?
    - **A:** How this works with folders and subfolders. Everyone runs all code from the root of the repository rather than `cd`-ing around. *(01:20:25)*

---

- prompt: prompt-recall-1-remember.md @ 65eb21c
- prompt-hash: e448f8420cdb
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ 156a0e3ad335, links and section references removed, diagrams removed
