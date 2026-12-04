# Quarto reports and script pipelines: review questions, tier 1 — Remember

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Starting from a template repository

*00:00:03–00:04:46*

- **Q:** Where did the instructor post the link to the class's starting repository?
    - **A:** In Slack. *(00:00:10)*

- **Q:** What file was the starting repository pre-populated with, as a placeholder for your actual report?
    - **A:** A Quarto file, `report.qmd`. *(00:00:18)*

- **Q:** State the task students were given with the starting repository.
    - **A:** Copy the template into their own account, clone it to their computer, and try to run the report. *(00:00:34)*

- **Q:** Name the GitHub feature the instructor used to make the class repository a template.
    - **A:** The "use as template" button in the repository's settings. *(00:03:14)*

- **Q:** State the two differences the instructor gave between a template and a fork.
    - **A:** You can't really fork your own repositories, but you can use your own templates. A fork is typically for working on a collaborative software project, and this repository isn't a software project. *(00:03:31)*

- **Q:** What was the name of the demo repository cloned in class?
    - **A:** `2026-12-03-quarto-pipelines`, cloned with `git clone git@github.com:chendaniely/2026-12-03-quarto-pipelines.git`. *(00:04:07)*

## 2. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** What command did the class use to render the report in this Python project?
    - **A:** `uv run quarto render report.qmd`. *(00:04:55)*

- **Q:** What command did the instructor say is typically enough on its own for R-based projects?
    - **A:** `quarto render`, without `uv run`. *(00:05:02)*

- **Q:** What error did the first `uv run quarto render report.qmd` print in the fresh clone?
    - **A:** `ModuleNotFoundError: No module named 'yaml'`, followed by "Jupyter is not available in this Python installation." *(00:05:24)*

- **Q:** Besides `uv`, name the three Python environment tools the instructor said you might meet at work.
    - **A:** Conda, Pyenv and Pixi. *(00:05:57)*

- **Q:** What command turned the folder into a `uv` project, and what file did it create?
    - **A:** `uv init --bare`, which created `pyproject.toml`. *(00:07:02)*

- **Q:** What folder did the first `uv sync` create, before any dependencies were listed?
    - **A:** The `.venv` virtual environment folder. It printed "Resolved 1 package". *(00:07:28)*

- **Q:** List the dependencies the demo put in `pyproject.toml`.
    - **A:** `click`, `jupyter`, `matplotlib`, `palmerpenguins`, `pandas`, `pointblank` and `scikit-learn`. *(00:08:16)*

- **Q:** Name the modelling package the instructor said would have worked in place of scikit-learn for this model.
    - **A:** `statsmodels`. *(00:08:52)*

- **Q:** What version constraint does `uv` use by default for dependencies, and in which course will you use this more formally?
    - **A:** Greater-than-or-equal (`>=`), which has ramifications. You will use it more formally in DSCI 524, the packaging course. *(00:09:08)*

- **Q:** State the three things the second `uv sync` did.
    - **A:** It found the packages, created the lock file (`uv.lock`), and installed the packages from the lock file. *(00:09:35)*

- **Q:** How does the lock file differ from the dependency list in `pyproject.toml`?
    - **A:** The lock file holds not just the direct dependencies but every dependency down the entire chain. *(00:09:46)*

- **Q:** Through what does Quarto execute code in every language other than R?
    - **A:** Through Jupyter. Jupyter sends the code to the language, captures the output and returns it to Quarto. *(00:10:11)*

## 3. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Q:** What output files did one `uv run quarto render report.qmd` produce?
    - **A:** `report.html` and `report.pdf`. The document was rendered twice, once for each format. *(00:10:44)*

- **Q:** Which two formats does the demo `report.qmd` list under `format:` in its front matter?
    - **A:** `html` and `typst`. *(00:11:33)*

- **Q:** What command-line flag overrides the `format:` section of the front matter?
    - **A:** `--to`, for example `--to html` or `--to pdf`. *(00:11:40)*

- **Q:** What option did the instructor set under each format to add a table of contents?
    - **A:** `toc: true`. Setting it under `typst` forces a table of contents into the PDF as well. *(00:12:10)*

- **Q:** Name the special Quarto file for brand guidelines, and list what it can specify.
    - **A:** `_brand.yml`. It specifies colours, logos and fonts, and Quarto applies most or all of them to your document. *(00:13:01)*

## 4. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** How is a section label written on a header in `report.qmd`?
    - **A:** In curly brackets after the header, with a hash and `sec-`, for example `# Introduction {#sec-intro}`. *(00:13:47)*

- **Q:** What mistake with section labels did the instructor warn about?
    - **A:** The label must be `sec-` with a dash. It cannot be `sec_` with an underscore, because an underscore won't work. *(00:14:11)*

- **Q:** What does Quarto handle for you once sections are labelled?
    - **A:** It numbers the sections (such as 4.6.3) automatically, so you never renumber references by hand. *(00:14:23)*

- **Q:** What breaks an automatic label taken from the header text?
    - **A:** A space in the header. *(00:15:15)*

- **Q:** What are section labels called on the web side once a report is rendered to HTML?
    - **A:** Anchors, or anchor links. They let a URL jump directly to that section. *(00:15:40)*

- **Q:** What character does every cross-reference begin with?
    - **A:** `@`, followed by the label. *(00:16:21)*

- **Q:** List the label prefixes for sections, figures and tables.
    - **A:** `sec` for sections, `fig` for figures and `tbl` for tables. *(00:16:48)*

- **Q:** What did the instructor say happens if you write a prefix such as `figure` instead of `fig`?
    - **A:** It won't work. The prefixes are strict, and Quarto will not figure it out. *(00:16:56)*

## 5. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** At the very least, what source did the instructor say you should cite?
    - **A:** The data set. *(00:17:59)*

- **Q:** List the works cited in the demo's `references.bib`.
    - **A:** The Palmer Penguins data set, pandas, matplotlib and scikit-learn. *(00:17:59)*

- **Q:** Must you cite every package you use?
    - **A:** No. The demo's package citations are only examples. *(00:18:38)*

- **Q:** What format are the entries in `references.bib` written in?
    - **A:** BibTeX, the format LaTeX uses for bibliography entries. *(00:18:49)*

- **Q:** What does a BibTeX entry always begin with, and what two examples were given?
    - **A:** Its type, probably `article` and sometimes `web`. *(00:18:56)*

- **Q:** Where did the instructor say to get a BibTeX entry for a paper?
    - **A:** From Google Scholar: click on the citation, ask for BibTeX, and copy what it gives you. *(00:19:03)*

- **Q:** What is the first word inside a BibTeX entry, and how do you use it in the report?
    - **A:** It is the citation key. You cite it in the text with `@` followed by the key. *(00:19:30)*

- **Q:** What key must go in the report's front matter for citations to work?
    - **A:** `bibliography:`, which points to the references file (`references.bib`). *(00:19:36)*

- **Q:** What did the instructor add at the very bottom of the report to control where references appear?
    - **A:** A references section, `# References {.unnumbered}` followed by a `::: {#refs}` div. Without it, some output types just add the references at the bottom. *(00:20:00)*

- **Q:** Name two citation formats the instructor said Quarto can switch to without editing your text.
    - **A:** MLA and Chicago. *(00:22:19)*

- **Q:** How did the pandas citation appear in the rendered HTML?
    - **A:** As "McKinney, 2010". *(00:22:39)*

## 6. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** What must you add to a code chunk that already has a caption so its table or figure can be cross-referenced?
    - **A:** The `label` option. *(00:22:53)*

- **Q:** What labels do the table chunk and the figure chunk carry in `report.qmd`?
    - **A:** `tbl-species` for the table and `fig-fit` for the figure. *(00:23:14)*

- **Q:** What text does a cross-reference such as `@tbl-species` insert into the rendered report?
    - **A:** Only the raw text "Table" plus its number, such as "Table 1". *(00:23:33)*

- **Q:** How do you get parentheses around a table or figure reference?
    - **A:** You write the parentheses yourself, because the reference gives only the raw text. *(00:23:53)*

- **Q:** What happens when you hover over a cross-reference in Quarto HTML?
    - **A:** It shows a preview. *(00:24:19)*

- **Q:** What prefix did the instructor give for labelling equations?
    - **A:** `eq-`. *(00:24:28)*

- **Q:** What did the instructor call Quarto?
    - **A:** A technical publishing platform. *(00:24:47)*

## 7. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** What did the instructor say happens if you hard-code a count like 344 into the report?
    - **A:** When the data updates, the report is out of date. *(00:25:38)*

- **Q:** In which languages did the instructor say you can write inline code?
    - **A:** R, Python and Observable JS, plus others if you set them up. *(00:26:00)*

- **Q:** What does a single backtick mean in Markdown?
    - **A:** That the text is code. *(00:26:15)*

- **Q:** What do you put at the start of a backtick span to run it as inline code?
    - **A:** A language in curly braces, as in `` `{python} len(penguins)` ``. *(00:26:20)*

- **Q:** In Python, what did the instructor say to use to format an inline value, for example to two decimal places?
    - **A:** An f-string. *(00:27:03)*

- **Q:** What number did the inline penguin count render as in the report?
    - **A:** 333, and it came from code that actually ran. *(00:27:15)*

- **Q:** What Python tool did the instructor name for the course's "extreme" approach of saving every number the report needs?
    - **A:** `pickle`. The report then begins with a series of pickle loads. *(00:29:13)*

- **Q:** What did the instructor warn happens if you put heavy computation, such as full cross-validation, into the report?
    - **A:** You have completely negated the point of doing all the compute outside the report. *(00:30:19)*

- **Q:** What example did the instructor give of rerunning far too much just to fix the report?
    - **A:** Rerunning a three-hour analysis just to fix a misspelled word. *(00:30:45)*

## 8. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** What size of file did the instructor say is scary to flip through, even if it is all text?
    - **A:** A 10,000-line file. *(00:31:55)*

- **Q:** Into what file did the instructor move the report's introduction text?
    - **A:** `intro.qmd`. *(00:32:48)*

- **Q:** What happened when the report was rendered right after the introduction was moved out?
    - **A:** The introduction text was gone from the report. *(00:33:07)*

- **Q:** What is a child document called in Quarto?
    - **A:** An include. *(00:33:29)*

- **Q:** Reproduce the line `report.qmd` uses to pull in the introduction.
    - **A:** `{{{< include intro.qmd >}}}`, written with double curly braces and angle brackets. *(00:33:37)*

- **Q:** Besides `include`, what example shortcode did the instructor mention?
    - **A:** A YouTube shortcode: give it the video's ID or URL, and it writes the HTML to embed the video. *(00:33:53)*

- **Q:** What does `include` actually do with the child file?
    - **A:** It copies the file's text and pastes it into the main document, then renders. It does not run the child's code separately. *(00:36:06)*

- **Q:** What did the instructor warn about relative paths inside a child document?
    - **A:** The working directory comes from the main report, not from the child's folder. In a complicated folder structure, paths in the child may not work as you expect. *(00:34:51)*

- **Q:** What did the instructor say not to put at the top of a child document?
    - **A:** A YAML header. It gets pasted into the parent, and your mileage will vary in what Quarto does with it. *(00:36:25)*

- **Q:** Name the two other uses of includes the instructor gave.
    - **A:** Making a README identical to a Quarto website's front page, and writing a conference workshop schedule once and including it in every slide deck and page. *(00:38:10)*

## 9. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** In which folder are the group project's QMD files?
    - **A:** In a `reports` folder. *(00:41:33)*

- **Q:** From where did the instructor say all commands are typically run?
    - **A:** From the root of the project. *(00:42:41)*

- **Q:** What does Jupyter do to the working directory every time you run code in a notebook?
    - **A:** It changes the working directory to where the notebook file is. *(00:43:05)*

- **Q:** What workaround did the instructor give for Jupyter changing the working directory?
    - **A:** Execute the notebook from the command line instead of in JupyterLab. *(00:43:17)*

- **Q:** What file makes Quarto treat a folder as a project and its starting point for finding files?
    - **A:** `_quarto.yml`. *(00:44:15)*

- **Q:** What did the instructor warn about the render and preview buttons in RStudio and other IDEs?
    - **A:** In more complicated projects with folder structures they just stop working, or work only in the IDE while the same render fails from the command line. *(00:45:21)*

- **Q:** What did the instructor call the "least common denominator" that everything can run in?
    - **A:** Running commands in the terminal. *(00:45:55)*

- **Q:** What does the demo's `_quarto.yml` contain?
    - **A:** `project:` with `type: default`. The instructor said an empty `_quarto.yml` would probably work for this project too. *(00:46:19)*

- **Q:** What does the optional bonus exercise in milestone 4 ask you to do?
    - **A:** Turn the project into a website instead of a single document. *(00:46:39)*

## 10. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** What did the instructor say is technically wrong with the demo's model?
    - **A:** It has no train–test split. That was left out to reduce the code. *(00:53:47)*

- **Q:** What is the Python version of ggplot2 called?
    - **A:** `plotnine`. *(00:53:55)*

- **Q:** Into what script did the instructor move the report's data-loading code?
    - **A:** `get_data.py`. *(00:54:29)*

- **Q:** Which library from last class made `get_data.py` a command-line tool?
    - **A:** `click`. *(00:55:03)*

- **Q:** Reproduce the guard line that runs `main()` when the script is executed.
    - **A:** `if __name__ == "__main__":` followed by `main()`. *(00:55:16)*

- **Q:** What argument to `to_csv` did the instructor say you have to put in, and what happens without it?
    - **A:** `index=False`. Without it, pandas writes an extra, weird column into the CSV. *(00:56:10)*

- **Q:** Reproduce the `click` option declared in `get_data.py`.
    - **A:** `@click.option("--output", required=True, help="where penguins gets saved")`. *(00:56:56)*

- **Q:** What mistake from last class did the instructor warn about when wiring up a `click` option?
    - **A:** Forgetting to make `main` take the option's parameter, here `main(output)`. *(00:57:04)*

- **Q:** What error did rendering the report print after the loading code was removed?
    - **A:** `NameError: name 'penguins' is not defined`. *(00:57:38)*

- **Q:** What command ran `get_data.py`, and what file did it create?
    - **A:** `uv run get_data.py --output penguin.csv`, which created `penguin.csv`. *(00:58:20)*

- **Q:** How did the instructor define a pipeline?
    - **A:** A sequence of things that get run in whatever order you want. *(00:58:57)*

## 11. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** What second script did the instructor create, for the cleaning code?
    - **A:** `clean_data.py`. *(01:00:11)*

- **Q:** What pandas function does `clean_data.py` use to read its input?
    - **A:** `pd.read_csv(input)`. *(01:01:12)*

- **Q:** State how the instructor described the way a pipeline's scripts connect.
    - **A:** One script does its thing and saves something out, and the next step reads that as its input. You are literally chaining inputs and outputs together. *(01:02:20)*

- **Q:** Besides individual file names, what did the instructor say a step's output could be?
    - **A:** An output directory, for example for five figures. *(01:02:39)*

- **Q:** What example did the instructor give of a step that is input only?
    - **A:** An EDA step that reads the cleaned data set and spits out exploratory output. *(01:02:54)*

- **Q:** What command ran `clean_data.py`?
    - **A:** `uv run clean_data.py --input penguin.csv --output clean.csv`. *(01:03:30)*

- **Q:** What error did the attempt with `@click.options(...)` print?
    - **A:** `AttributeError: options. Did you mean: 'option'?` *(01:04:49)*

- **Q:** How were the two options finally declared in `clean_data.py`?
    - **A:** With one decorator each, `@click.option("--input")` and `@click.option("--output")`, because "each option is its own thing." *(01:04:55)*

- **Q:** What did the instructor say about keeping all of a complicated data cleaning in one script?
    - **A:** It's okay, as long as you know its input (probably the raw data set) and its output (probably one cleaned data set). *(01:05:01)*

## 12. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Q:** What naming scheme did the instructor suggest to make the scripts' execution order obvious?
    - **A:** Number prefixes, such as `01` get data and `02` clean data. *(01:06:27)*

- **Q:** Where must the run order be documented in this course?
    - **A:** In your README file. *(01:06:54)*

- **Q:** What key did the instructor say no one uses, which completes a file name after you type a prefix such as `uv run 01`?
    - **A:** The Tab key. *(01:07:08)*

- **Q:** For which task did the instructor say dragging a file from the Finder window into the terminal makes sense?
    - **A:** For `cd`-ing into a directory when the folder structure is really complicated. *(01:07:56)*

## 13. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** What did the instructor say about keeping `value_counts()` in the report?
    - **A:** It is probably simple enough to run in the report. If it gets more complicated, refactor it into a script and load the result. *(01:09:56)*

- **Q:** What kind of computing did the instructor say a separate script lets you do without disturbing the Quarto document?
    - **A:** Interactive REPL computing. *(01:10:32)*

- **Q:** From what file does the report now read its `penguins` data?
    - **A:** `clean.csv`, through `penguins = pd.read_csv("clean.csv")`. *(01:11:04)*

- **Q:** List the order of steps the report now needs.
    - **A:** Get the data, then clean the data, then render the report. *(01:11:04)*

- **Q:** What did the instructor say about this week's deliverable compared with week one's?
    - **A:** It is the same deliverable, with essentially the same text and code. The code has just been taken out because it is more modular. *(01:11:28)*

- **Q:** What separate report has the instructor made in the past from clean data?
    - **A:** A missing-data report, as another QMD file. *(01:11:45)*

## 14. Intermediate files, formats and data folders ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:12:25–01:16:05*

- **Q:** Besides CSV, what file format did the instructor name for very big input and output files?
    - **A:** Parquet. *(01:12:25)*

- **Q:** What file type did the instructor mention for pandas data with a column of dictionary values?
    - **A:** Pickle files. *(01:12:54)*

- **Q:** What is the output of the modelling step with scikit-learn?
    - **A:** A pickle or joblib object of the model. *(01:12:58)*

- **Q:** What did the instructor say you are essentially creating by splitting the analysis into steps?
    - **A:** A computational graph. *(01:13:33)*

- **Q:** When you fix the model, which code did the instructor say needs to be rerun?
    - **A:** Only the code downstream. You don't rerun upstream code, so you don't re-clean the data. *(01:13:54)*

- **Q:** What did the instructor say you could swap the flat CSV files for?
    - **A:** Database objects, such as temporary database tables. *(01:14:54)*

- **Q:** Name the data subfolders the instructor sometimes uses.
    - **A:** `01` original, `02` working and `03` final. The names don't matter. *(01:15:43)*

## 15. More commands to run, but each piece does one thing

*01:16:05–01:18:16*

- **Q:** Name the two single commands that used to render the whole report.
    - **A:** `uv run quarto render report.qmd`, or the same command run through `docker compose`. *(01:16:18)*

- **Q:** What did the instructor say a function should do, and which course covers this more?
    - **A:** Just one task. DSCI 524 covers it more. *(01:17:17)*

- **Q:** Which Git command did the instructor say did too many things?
    - **A:** `git checkout`, which switched branches, reset files and more. *(01:17:28)*

- **Q:** Into which two commands was `git checkout` refactored?
    - **A:** `git switch` for branches and `git restore` for resetting files. *(01:17:47)*

## 16. Validation at each step, parallel runs, and DAGs

*01:18:16–01:21:01*

- **Q:** What first data validation check did the instructor suggest right after loading the penguins data?
    - **A:** Check the row count, 344 rows, and that it has the expected columns. *(01:18:37)*

- **Q:** What check did the instructor suggest after cleaning?
    - **A:** That no missing values are left. *(01:18:56)*

- **Q:** How did the instructor say you can run independent steps at the same time?
    - **A:** Open another terminal and run them in parallel, for example the validation checks while the model fits. *(01:19:24)*

- **Q:** To what tool's history did the instructor compare a computational graph?
    - **A:** Git's. Git's branches are parallel work, and here the branches are parallel compute. *(01:19:51)*

- **Q:** What does DAG stand for?
    - **A:** Directed acyclic graph. *(01:20:00)*

- **Q:** What tricky part did the instructor say was not shown in class, and what rule goes with it?
    - **A:** How the pipeline works with folders and subfolders. Everyone runs all code from the root of the repository, or each person ends up with a different command. *(01:20:25)*

---

- prompt: prompt-recall-1-remember.md @ 65eb21c
- prompt-hash: e448f8420cdb
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ a10966662fe6, links and section references removed, diagrams removed
