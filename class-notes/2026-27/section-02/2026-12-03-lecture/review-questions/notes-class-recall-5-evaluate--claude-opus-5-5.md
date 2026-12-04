# Quarto reports and script pipelines: review questions, tier 5 — Evaluate

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Starting from a template repository

*00:00:03–00:04:46*

- **Q:** A classmate wants to start their own data analysis project from `2026-12-03-quarto-pipelines` by forking it instead of using GitHub's **Use as template**. Judge whether forking is the right mechanism here.
    - **A:** No, a template is the better fit. You can't really fork your own repositories, but you can use your own templates. A fork is typically for working on a collaborative software project. A template exists to create and pre-populate a folder structure for a new project, and an analysis like this isn't a software project. *(00:03:31)*

## 2. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** A teammate's fresh clone has no `pyproject.toml`, and they propose skipping `uv` and just running `quarto render report.qmd` with whatever Python is on their laptop. Assess this plan.
    - **A:** It is unreliable. Depending on how Python was installed on a computer, the Python that renders by default might not have everything the report needs. In class, plain `quarto render report.qmd` failed exactly like the `uv run` attempt: "Jupyter is not available in this Python installation". The fix was to set the folder up as a `uv` project and declare its dependencies. *(00:06:30)*

- **Q:** A teammate argues that `uv` is the only correct way to manage a Python environment, so knowing Conda, Pyenv or Pixi is pointless. Critique this claim.
    - **A:** The claim is wrong. MDS has switched everything to `uv`, but your future workplace might use Conda, Pyenv or Pixi. These are all different ways to manage a Python installation and its environment, so `uv` is not the only answer. The point is to be mindful of the toolset your environment uses. *(00:05:44)*

- **Q:** After `uv init --bare`, a teammate runs `uv sync` once, sees a `.venv` folder appear, and declares the environment ready to render the report. Judge whether that is enough.
    - **A:** It is not enough. A first `uv sync` creates the virtual environment folder, but you still have to specify the dependencies in the dependency file. In class that first run resolved just 1 package. Only after the packages were added to `pyproject.toml` did a second `uv sync` create the lock file and install from it. *(00:08:04)*

## 3. Output formats and options in the YAML front matter

*00:10:50–00:13:43*

- **Q:** A group README tells users to run `quarto render report.qmd --to html`, while `report.qmd` already lists `html` and `typst` under `format:`. Is that README command acceptable, and what would you recommend?
    - **A:** It is acceptable, because the `--to` flag simply overrides the `format:` section. Still, setting the default output formats in the YAML is the recommended way to keep the command itself simpler. With the defaults in the YAML, one plain render produces both formats. *(00:11:40)*

## 4. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** A pull request labels the introduction header `# Introduction {#sec_intro}` and refers to it in the text as `@sec_intro`. Would you approve it?
    - **A:** No. The prefix must be `sec-` with a dash. Quarto is strict here: an underscore won't work. *(00:14:11)*

- **Q:** A teammate prefers to type section numbers such as "Section 4.6.3" into the text by hand, and plans to fix them with find-and-replace when a new section is inserted. Critique this plan.
    - **A:** It is a poor plan. With labels and `@` references, Quarto handles the numbering for you, so nothing needs manual updating when a section is inserted earlier. Find-and-replace from 4.6.3 to 4.6.4 would also mess up the existing 4.6.4 references. *(00:15:00)*

- **Q:** A teammate relies on Quarto's automatic labels taken from the header text instead of writing explicit `{#sec-...}` labels, including on a header like "Data Cleaning". Judge this choice.
    - **A:** It is risky. You can sometimes get away with an automatic label from the exact header text, but a space in the header breaks it. An explicit label is the way to put a section label in reliably. *(00:15:15)*

## 5. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** A teammate types citations directly into the text as "(McKinney, 2010)" instead of using `@mckinney2010` with `references.bib`. Assess this approach.
    - **A:** It is worse than using the citation manager. Different places you submit reports to may want different citation formats, such as author–year or a bracketed number. When everything comes from the BibTeX file, Quarto can switch to MLA, Chicago or another style without you manually updating any text. *(00:21:24)*

- **Q:** A group plans to leave out the `::: {#refs}` references section and let Quarto place the references wherever it defaults to, even though their report ends with an appendix. Recommend for or against.
    - **A:** Recommend against. Depending on the output type, Quarto may just put the references at the very bottom. Adding an explicit references section lets you control where they go, which matters when an appendix or other follow-up material belongs after the references. *(00:20:25)*

- **Q:** A teammate insists the `references.bib` must hold an entry for every package in `pyproject.toml` before the report can be submitted. Judge this requirement.
    - **A:** It goes beyond what class asked for. At the very least, cite the source of the data set. You don't have to reference every single package you work with; the pandas, matplotlib and scikit-learn entries in the demo are only examples. *(00:17:59)*

## 6. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** A pull request labels the plotting chunk `#| label: figure-fit` and refers to it as `@figure-fit`, arguing that "figure" is clearer than "fig". Would you approve it?
    - **A:** No. The prefixes are strict: it has to be `fig`, `tbl` or `sec`, and Quarto won't figure out a word like "figure". Quarto needs the prefix to know whether the item is a table or a figure, because that decides whether the reference reads "Table 1" or "Figure 1". *(00:23:44)*

## 7. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** A teammate runs the code once, sees 344 penguins, and types "344 penguins" into the report's text. Judge this.
    - **A:** It is not acceptable in this course. The whole point is what happens when the data updates: with 344 hard-coded, the report is now out of date. Use inline code such as `` `{python} len(penguins)` `` so the number comes from code that actually ran. *(00:25:38)*

- **Q:** A teammate puts a full cross-validation run inside the report's code chunks so the inline AUC is always fresh. Critique this.
    - **A:** It defeats the purpose of refactoring. Putting full cross-validated compute in the report completely negates the fact that you are doing the compute outside it. The refactoring exists so that rendering is fast. Small calculations like `len(penguins)` are fine inline, but heavy compute is not. *(00:30:19)*

- **Q:** A report's abstract, at the very top, contains `` `{python} round(r2, 2)` ``, but `r2` is computed in the Methods section further down. Assess whether this report will work.
    - **A:** It won't work as written. The report still runs top to bottom, so you can't just use the variable before the code that creates it. The value has to be precomputed somewhere and loaded at the start of the report. *(00:28:32)*

- **Q:** A teammate pickles every number the report uses, including `len(penguins)`, which nothing else in the code needs. Judge this.
    - **A:** It is overkill. Saving numbers out with pickle is a deliberately extreme version of the rule. Small calculations like `len(penguins)` can stay in the report, used sparingly, as long as you know the rule you're breaking and how you're breaking it. *(00:29:51)*

- **Q:** A report has to rerun a three-hour analysis every time it renders. A teammate says that's fine because "we rarely render." Assess this.
    - **A:** It is not fine. You don't want to run a three-hour analysis just so the report fixes a misspelled word, because that really hinders your ability to move quickly. The report should load small precomputed results, so rendering stays cheap. *(00:30:45)*

## 8. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** A group of four plans to write their entire report in one `report.qmd` and coordinate edits over Slack. Recommend for or against splitting it with `{{{< include >}}}` instead.
    - **A:** Recommend splitting. With several authors, the constant fight is merge conflicts and separating one person's work from another's. Child documents help collaboration and version control, and they help each person focus on one section without editing unrelated text. *(00:31:45)*

- **Q:** A teammate gives `intro.qmd` its own YAML header with `format: html` before it is included in `report.qmd`. Would you approve it?
    - **A:** No. An include is really just copy and paste, so the YAML header gets pasted into the middle of the parent. Your mileage will vary in what Quarto does with it. Leave the YAML header out of child documents. *(00:36:25)*

- **Q:** A child document in a subfolder loads data with a path relative to its own folder, and its author plans to render it both on its own and through the main report. Assess this plan.
    - **A:** It will break. The include copies the child's text into the main document and then renders, so the working directory comes from the main report, not from the child's folder. You lose the flexibility of rendering wherever you like. *(00:35:29)*

- **Q:** A workshop schedule appears in five slide decks and on the home page, and someone proposes pasting the table into each file separately. Critique this.
    - **A:** It is the weaker option. Put the schedule in its own file and include it everywhere it is needed. Then you only edit it in one place, and every slide and page updates. *(00:38:54)*

## 9. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** After code moves out of the report, one teammate's README tells users to `cd reports` before rendering, while another runs everything from the repository root. Judge which convention the team should adopt.
    - **A:** Run everything from the project root, and document it. `cd`-ing into `reports` only works while everything is self-contained in one report. Once files are split across folders, you don't want to `cd` into each folder and back out, and everyone ends up with a different command. *(00:42:41)*

- **Q:** A teammate says the group should rely on the IDE's render or preview button because it is convenient. Assess this.
    - **A:** It is not a reliable standard. Those buttons guess the working directory. In more complicated projects with folder structures, they stop working, or they work in the IDE while the same render fails from the command line. The terminal is the common denominator everything can run in. *(00:45:21)*

- **Q:** A teammate deletes `_quarto.yml` because "we only render one document, so it does nothing." Judge this change.
    - **A:** Reject it. `_quarto.yml` is Quarto's way of saying "I am a project". It tells Quarto to treat the folder where you run commands as the root, instead of switching the working directory to the file. Your refactored scripts will save and load files, so everyone needs that same working directory. *(00:44:54)*

## 10. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** A pull request's `get_data.py` ends with `penguins.to_csv(output)` without `index=False`. Would you approve it?
    - **A:** Not as is. Without `index=False`, pandas writes a weird extra column into the CSV. It is something you just have to put in when saving with pandas. *(00:56:10)*

- **Q:** A reviewer objects that `get_data.py` should not chain `load_penguins()` and `.to_csv(...)` into a single line. Is the objection justified?
    - **A:** No. Nothing stops you from chaining the two methods into one line, and that is totally okay. Splitting them into two lines is just how the demo happened to write it. *(00:56:20)*

## 11. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** A group's data cleaning is complicated, and one teammate insists it must be split into many small scripts before the milestone, while another keeps it all in `clean_data.py`. Judge which is acceptable for this course.
    - **A:** Keeping it in one script is acceptable. Have all of your data cleaning in one script, as long as you know its input (probably the raw data) and its output (probably one cleaned data set). *(01:05:35)*

- **Q:** A teammate wants to delete their exploratory analysis code once the final model is chosen, since the report doesn't use it. Recommend for or against.
    - **A:** Recommend keeping it, for example as an EDA script that reads the clean data. Data exploration is important, and its results often come up in meetings. *(00:59:43)*

## 12. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Q:** A group renames its scripts `01_get_data.py` and `02_clean_data.py` and drops the run order from the README because "the numbers make it obvious." Is that acceptable?
    - **A:** No. The numbers help, but this course asks you to document the execution order in your README, so the numbers add to that documentation rather than replace it. *(01:06:54)*

- **Q:** A teammate always runs scripts by typing `uv run python` and dragging the file in from Finder. Assess this habit.
    - **A:** It works and is fine, but it is not the best habit for running code. Dragging makes sense for `cd`-ing into deep folders. For a script right in front of you, typing a prefix and pressing Tab is easier, and you won't always have a GUI. *(01:08:27)*

## 13. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** A reviewer demands that `penguins["species"].value_counts()` be moved out of `report.qmd` into its own script. Is the demand justified?
    - **A:** Not necessarily. `value_counts()` is fairly simple, so it is probably fine to run in the report. If that code grows more complicated, then refactor it into a script and load the result. *(01:09:56)*

- **Q:** After refactoring into `get_data.py` and `clean_data.py`, a group's report has different text and results from its week-one version. Does it meet the milestone's standard?
    - **A:** No. The deliverable at the end of this week is the same deliverable as in week one: essentially the same text and results, with the code taken out because it is more modular. *(01:11:28)*

## 14. Intermediate files, formats and data folders

*01:12:25–01:16:05*

- **Q:** After tweaking the model, a teammate reruns the whole pipeline, including `get_data.py` and `clean_data.py`, "to be safe." Critique this.
    - **A:** It wastes compute. In the computational graph, you only rerun the code downstream of the change, not upstream. If you fix the model, you don't have to re-clean the data, and if each step takes an hour you shouldn't spend two hours to fix one thing. *(01:13:54)*

- **Q:** A cleaning step takes thirty seconds, and a teammate says that is too short to bother saving its output while they iterate on models. Judge this.
    - **A:** Disagree. Even thirty seconds is a big issue when you are trying to iterate rapidly, because it stops you from working and thinking as fast as you want. Move that compute elsewhere and load its saved result, in effect making your own cache. *(01:14:20)*

- **Q:** A teammate is nervous about deleting the contents of the intermediate `02_working` data folder. Assess whether that is a safe thing to do.
    - **A:** It is safe. Intermediate files are calculations the report uses to save time later on, and no one else uses them. You can throw them away and recreate them, and it doesn't matter. *(01:16:01)*

## 15. More commands to run, but each piece does one thing ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:16:05–01:18:16*

- **Q:** After splitting the analysis into scripts, a group's README still says only `uv run quarto render report.qmd`. Does that README meet the standard?
    - **A:** No. You can't just run that one command anymore, because other commands must first generate the data the report needs. All of those commands, and their order, must be documented. *(01:16:18)*

- **Q:** A teammate argues the refactor was a mistake because the project now needs more commands than before. Defend or reject the refactor.
    - **A:** Defend it. The trade-off is more commands in exchange for small, byte-sized pieces that are easy to fix or edit. It is the same principle as functions doing one task, and the same reason Git split `git checkout` into `git switch` and `git restore`. *(01:16:48)*

## 16. Validation at each step, parallel runs, and DAGs

*01:18:16–01:21:01*

- **Q:** A group plans to run all of its data validation checks once, at the very end of the pipeline. Recommend for or against.
    - **A:** Recommend against. You can put a data check at each step. Right after loading, check the row count and the expected columns. After cleaning, check that no missing values remain. Because the steps are separate files, these checks can even run in parallel with other steps, such as model fitting. *(01:18:37)*

---

- prompt: prompt-recall-5-evaluate.md @ 65eb21c
- prompt-hash: 6b82591e2f8e
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ 156a0e3ad335, links and section references removed, diagrams removed
