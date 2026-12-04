# Quarto reports and breaking a report into a script pipeline: review questions, tier 5 — Evaluate

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Starting from a template repository

*00:00:03–00:04:46*

- **Q:** A classmate wants to start a new data analysis project by forking the course's `2026-12-03-quarto-pipelines` repository rather than using it as a template. Judge whether forking is the right mechanism here.
    - **A:** No, a template is the better fit. A fork is typically for working on a collaborative software project, and an analysis isn't really a software project. A template exists to create and pre-populate a folder structure, and it works even for your own repositories, which you can't really fork. *(00:03:31)*

## 2. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** A teammate's README tells users to run plain `quarto render report.qmd` for the group's Python report, because "Quarto finds Python on its own." Assess this instruction.
    - **A:** It is not acceptable. In class, plain `quarto render report.qmd` failed with "Jupyter is not available in this Python installation". Depending on how Python is installed, the default Python might not have what the report needs. For a Python project managed with `uv`, the command must go through `uv run quarto render report.qmd`, after the dependencies are declared and synced. *(00:06:30)*

- **Q:** After running `uv init --bare` and then `uv sync`, a teammate sees "Creating virtual environment at: .venv" and declares the environment ready for rendering. Judge the claim.
    - **A:** The claim is wrong. That first `uv sync` resolved only 1 package and installed nothing, because `pyproject.toml` listed no dependencies yet. Running `uv sync` is not enough until the dependencies, including `jupyter`, are specified in the dependency file. *(00:08:04)*

- **Q:** A teammate argues that committing `pyproject.toml` is enough, because it already lists every package the report uses. Critique this argument, using what class said about the two files.
    - **A:** The argument is weak. `pyproject.toml` lists only the direct dependencies, by default with `>=` constraints, and the instructor warned that those constraints have ramifications. The lock file records every dependency down the entire chain, and `uv sync` installs from it. *(00:09:46)*

## 3. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Q:** A reviewer flags a README command, `quarto render report.qmd --to html`, as wrong because `report.qmd` already lists `html` and `typst` under `format:`. Decide whether the reviewer is right.
    - **A:** The reviewer is wrong; the instructor said passing `--to` is "totally okay". The flag simply overrides the `format:` section. Setting default formats in the YAML is a way to keep the command simpler, not a requirement. *(00:11:40)*

## 4. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** A pull request labels a header `# Data {#sec_data}` and refers to a plot as `@figure-fit`. Would you approve it?
    - **A:** No. The prefixes are strict: it must be `sec-` with a dash, and an underscore won't work. Figures must use `fig`, not words like `figure`, because Quarto is not going to figure that out. *(00:16:56)*

- **Q:** A teammate prefers typing "see Section 3.2" by hand instead of using section labels, promising to fix the numbers with find-and-replace if sections move. Critique this plan.
    - **A:** The plan is fragile. When a section is inserted earlier, every hand-typed number must change, and find-and-replace will also clobber existing references that already carry the new number. Labels let Quarto handle the numbering for you. *(00:15:00)*

- **Q:** A teammate skips explicit labels and relies on Quarto's automatic labels from header text, such as a header named "Exploratory Analysis". Assess this choice.
    - **A:** It is risky. You can sometimes get away with an automatic label taken from the header text, but a space in the header breaks it. An explicit label like `{#sec-...}` is the reliable way to label the section. *(00:15:15)*

## 5. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** To save time, a teammate types citations directly into the text as "(Horst et al., 2020)" instead of using `@horst2020` and `references.bib`. Judge this shortcut.
    - **A:** Reject it. Different places you submit to may require different citation formats, such as author–year or bracketed numbers. Citations managed through the BibTeX file can switch formats (MLA, Chicago and so on) without you manually updating any text. *(00:21:24)*

- **Q:** A pull request trims `references.bib` by deleting the Palmer Penguins entries but keeps the entries for pandas, scikit-learn and matplotlib. Would you approve it?
    - **A:** No. At the very least, the report must document the source of the data set. Package citations are optional: you don't have to reference every package you work with. *(00:17:59)*

- **Q:** A report has an appendix after its main text. A teammate removes the `::: {#refs}` div, saying the references will appear automatically anyway. Assess the change.
    - **A:** It is a poor change. Without the explicit section, some output types just put the references at the very bottom, which would land them after the appendix. Placing the references section yourself gives you control over where they go relative to follow-up material. *(00:20:25)*

## 6. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** A teammate gives a table chunk `#| label: species-counts` and argues the prefix is cosmetic, since the caption already says it is a table. Critique this argument.
    - **A:** The argument is wrong. Quarto has to know whether the item is a table or a figure, because that decides how the reference reads, as "Table 1" or "Figure 1". The label must start with `tbl-`, for example `tbl-species`. *(00:23:44)*

## 7. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** A report sentence reads "344 penguins remain", with the number typed in after checking it in a notebook. Would you approve this for the group project?
    - **A:** No. If the data updates and you get a new data set, the hard-coded number makes the report out of date. Use inline code such as `` `{python} len(penguins)` `` so the number comes from code that actually runs. *(00:25:38)*

- **Q:** A teammate writes `` `{python} r2` `` in the abstract at the top of the report, while `r2` is computed in the Methods chunk further down. Judge whether this will work.
    - **A:** It will not. The report still runs top to bottom, so you can't just use the variable before it exists. The value has to be precomputed somewhere and loaded before that point in the report. *(00:28:32)*

- **Q:** A teammate moves a full cross-validated model fit back into a chunk in `report.qmd` "so all the numbers are right there." Assess this.
    - **A:** Reject it. Heavy computation in the report completely negates the point of refactoring the compute out. Rendering should stay fast: you should not have to rerun a three-hour analysis just to fix a typo. *(00:30:19)*

- **Q:** A teammate insists that even `len(penguins)` must be saved with `pickle` by a script and loaded into the report. Is that required?
    - **A:** No. Pickling every number is the deliberately extreme version used in this class, and in practice you know the rule and how you're breaking it. Small calculations like `len(penguins)` are fine inline, used sparingly. *(00:29:51)*

## 8. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** Four teammates all write in one long `report.qmd`. One proposes splitting each section into its own `.qmd` and pulling them in with `{{{< include >}}}`. Recommend for or against.
    - **A:** Recommend it. With several authors, the constant fight is merge conflicts and separating one person's work from another's. Smaller files help collaboration and version control, and they help each person focus on their own section. *(00:32:24)*

- **Q:** A child document `intro.qmd` keeps its own YAML header with `format: html`. Would you approve it?
    - **A:** No. Include is literally copy and paste, so the YAML header gets pasted into the middle of the parent. Your mileage will vary in what Quarto does with it, so leave the header out of child documents. *(00:36:25)*

- **Q:** A child document stored in a subfolder loads data with a path relative to its own folder. Its author says it renders fine on its own. Judge whether it will work inside the main report.
    - **A:** It likely won't. The include copies the child's text into the main document before rendering, so the working directory is the main report's, not the child's folder. It does not go to the child, execute it there, and bring back the output. *(00:35:08)*

- **Q:** A workshop schedule is copied by hand into five slide decks and the site's front page. Assess this approach.
    - **A:** It is a poor approach. Put the schedule in its own file and include it everywhere instead. Then it only needs editing in one place, and every slide deck and page updates. *(00:38:54)*

## 9. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** Once the group project's code is split into scripts in several folders, a teammate's README says to `cd` into each folder, run its step, and `cd` back out. Critique the plan.
    - **A:** It doesn't hold up. Running from inside `reports` only worked while everything was self-contained in one report. The team must document clearly where commands run, and typically every command runs from the root of the project. *(00:42:41)*

- **Q:** A teammate says the project doesn't need terminal commands because the IDE's Render button works on their machine. Judge this.
    - **A:** It is not acceptable. IDE buttons guess the working directory. In projects with folder structures they stop working, or they work only in the IDE while the same render fails from the command line. The terminal is the common denominator, so run from there, from the project root. *(00:45:21)*

- **Q:** A pull request deletes `_quarto.yml` because it contains nothing but `project: type: default`. Would you approve it?
    - **A:** No. The file is Quarto's way of saying "I am now a project", so Quarto treats the folder where you run commands as the root for finding files. Your refactored scripts will save and load files, so everyone needs that same working directory. *(00:44:54)*

## 10. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** A pull request changes `get_data.py` to `penguins.to_csv(output)`, dropping `index=False` as "unnecessary." Would you approve it?
    - **A:** No. You have to put `index=False` in for pandas. Otherwise you get an extra, unwanted column in the CSV. *(00:56:10)*

- **Q:** A reviewer rejects `get_data.py` because it chains `load_penguins()` and `.to_csv(output, index=False)` into a single line. Is the rejection justified?
    - **A:** No. The instructor said nothing stops you from chaining the two methods together, and that is totally okay. Splitting them was a style choice in the demo, not a rule. *(00:56:20)*

## 11. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** A team's data cleaning is complicated, and one member insists it must be split across many small scripts before the milestone. Assess whether a single cleaning script is acceptable.
    - **A:** One script is acceptable. It's okay to have all of your data cleaning in one script, as long as you know its input (probably the raw data set) and its output (probably one cleaned data set). *(01:05:35)*

- **Q:** To keep the repository lean, a teammate proposes deleting exploratory EDA code that doesn't feed the final report. Judge the proposal.
    - **A:** Argue against it. The data exploration is important to keep, because those results come up in meetings. An input-only EDA script that reads the clean data is a legitimate step in the pipeline. *(00:59:43)*

## 12. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Q:** After renaming the scripts to `01_get_data.py` and `02_clean_data.py`, a teammate removes the run order from the README because "the numbers say it all." Would you approve it?
    - **A:** No. In this course you are required to document the execution order in your README. The numbers help in addition to that documentation; they don't replace it. *(01:06:54)*

- **Q:** A classmate runs scripts by typing `uv run python` and dragging the file in from Finder. Is that wrong?
    - **A:** It isn't wrong: it works and that's fine. But for a script right in front of you, typing a numbered prefix and pressing Tab is easier. You also won't always have a GUI to drag from. *(01:08:27)*

## 13. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** After the refactor, `report.qmd` still computes `penguins["species"].value_counts()` in a chunk instead of loading a precomputed table. Is this acceptable?
    - **A:** Yes, for now. `value_counts()` is fairly simple, so the instructor said it can probably stay in the report. If it gets more complicated, refactor it into a small script and load the result. *(01:09:56)*

- **Q:** During the refactor, a teammate also rewrites the report's text and changes which results it shows. Is that in the spirit of the milestone?
    - **A:** No. The deliverable should be the same as in week one, with essentially the same text and results. The code has only been taken out to make the project more modular. *(01:11:28)*

## 14. Intermediate files, formats and data folders ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:12:25–01:16:05*

- **Q:** After tweaking only the model script, a teammate reruns the whole pipeline from data download onward, "to be safe," with each step taking an hour. Critique this.
    - **A:** It wastes compute. In a computational graph you only rerun what is downstream of the change, not what is upstream, so fixing the model doesn't require re-cleaning the data. Why waste two hours of compute to fix one thing? *(01:14:11)*

- **Q:** A teammate is afraid to delete the files in the intermediate data folder in case something breaks. Assess that worry.
    - **A:** The worry is unfounded. Intermediate files are calculations saved to save time later, that only this report uses. They can be thrown away and recreated, and it doesn't matter. *(01:16:01)*

- **Q:** A teammate proposes writing every intermediate result to the shared database. Judge the proposal.
    - **A:** It is not the best plan. Intermediate files that no one else needs may not belong in the database. The fully cleaned data used for the model is the kind of output that might. *(01:15:13)*

## 15. More commands to run, but each piece does one thing ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:16:05–01:18:16*

- **Q:** After the refactor, the group's README still says the report is built with just `uv run quarto render report.qmd`. Would you approve it?
    - **A:** No. You can't run just that one command anymore, because the scripts that generate the data the report needs must run first. All of those commands must be documented. *(01:16:18)*

- **Q:** A teammate argues the refactor made things worse because there are now more commands to run. Defend the refactor.
    - **A:** The extra commands are the trade-off. In exchange, anything you need to fix or edit sits in a much smaller, byte-sized piece, just as a function should do one task. Git made the same refactor when it split the confusing `git checkout` into `git switch` and `git restore`. *(01:16:48)*

## 16. Validation at each step, parallel runs, and DAGs

*01:18:16–01:21:01*

- **Q:** A team runs all of its data validation checks in one block at the very end of the pipeline. Assess this design.
    - **A:** It is a weaker design. Validation can sit at each step: check rows and columns right after loading, and check that no missing values remain after cleaning. Because the steps are separate, the checks can even run in parallel, for example while the model fits. *(01:18:37)*

- **Q:** Teammates each run the pipeline from whichever folder they happen to be in. Judge whether this is acceptable.
    - **A:** It is not. Everyone must run all code from the root of the repository and not `cd` all over the place. Otherwise everyone ends up with a different command. *(01:20:25)*

---

- prompt: prompt-recall-5-evaluate.md @ 65eb21c
- prompt-hash: 6b82591e2f8e
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ a10966662fe6, links and section references removed, diagrams removed
