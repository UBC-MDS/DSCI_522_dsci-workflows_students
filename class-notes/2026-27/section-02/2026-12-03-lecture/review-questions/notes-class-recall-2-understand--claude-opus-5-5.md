# Quarto reports and script pipelines: review questions, tier 2 — Understand

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Starting from a template repository

*00:00:03–00:04:46*

- **Q:** Explain what problem a GitHub template repository, such as the `2026-12-03-quarto-pipelines` repository, solves when you start a new project.
    - **A:** A template lets you create a new repository with its folder structure and starting files already in place. In this class, every student got a copy that already held a placeholder Quarto report. The instructor gave this as the main reason for making the repository a template. *(00:03:31)*

- **Q:** Why did the instructor make the `2026-12-03-quarto-pipelines` starting repository a template instead of relying on forks?
    - **A:** You can't really fork your own repositories, but you can use your own templates. A template therefore works even for the instructor's own new projects. *(00:03:31)*

- **Q:** Compare what a fork is typically used for with what a template is used for.
    - **A:** A fork is typically for working on a collaborative software project. A data analysis like this one isn't really a software project. GitHub added templates as a second mechanism for starting a new, pre-populated project of that kind. *(00:03:51)*

## 2. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** Why did `uv run quarto render report.qmd` fail in the freshly cloned `2026-12-03-quarto-pipelines` repository?
    - **A:** Nothing in the project set it up as a `uv` project, so no environment with the needed packages existed. The render stopped with errors saying that packages such as Jupyter weren't available. *(00:05:31)*

- **Q:** Why can running plain `quarto render report.qmd`, without `uv run`, fail on a Python project even though Python is installed?
    - **A:** It depends on how Python was installed on your computer. The Python that Quarto finds by default might not have all the packages the report needs. In class it failed with the same "Jupyter is not available" error. *(00:06:30)*

- **Q:** Explain why the instructor stressed that `uv` is "not the only answer" for managing Python.
    - **A:** You have to be mindful of the tool set a project uses. MDS uses `uv` for Python, but a future workplace might use Conda, Pyenv or Pixi. These are all different ways to manage a Python installation and its environment. *(00:05:44)*

- **Q:** Why did the first `uv sync` after `uv init --bare` not make the report renderable?
    - **A:** It created the `.venv` folder, but no dependencies had been listed yet, so it had nothing to install. The terminal showed "Resolved 1 package". The dependencies first had to be specified in `pyproject.toml`. *(00:08:04)*

- **Q:** Summarize what the second `uv sync` did once the dependencies were listed in `pyproject.toml`.
    - **A:** It found the packages, created the lock file, and then installed the packages from that lock file. *(00:09:35)*

- **Q:** What is the difference between the dependencies in `pyproject.toml` and what `uv.lock` records?
    - **A:** `pyproject.toml` lists only the direct dependencies. The lock file records every dependency down the entire chain. *(00:09:46)*

- **Q:** Explain why listing `pandas` in `pyproject.toml` was optional for this report.
    - **A:** The report uses Palmer Penguins, and pandas is already part of what Palmer Penguins brings in. Listing it anyway is "totally okay". *(00:08:16)*

- **Q:** Why does a Python Quarto report need `jupyter` installed in its environment?
    - **A:** Quarto executes every language other than R through Jupyter. Jupyter submits the code to the language, captures the output, and returns that output to Quarto. *(00:10:11)*

## 3. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–13:43*

- **Q:** Explain why a single `uv run quarto render report.qmd` produced both `report.html` and `report.pdf`.
    - **A:** The YAML front matter lists two formats under `format:`, so Quarto rendered the document twice: once for the PDF and once for the HTML. It generated both formats because the file told it to. *(00:11:40)*

- **Q:** How does passing a `--to` flag to `quarto render` relate to the `format:` section of the YAML front matter?
    - **A:** The `--to` flag overrides that section, so commands such as `--to html` in a README are fine. Putting the default outputs in the YAML instead keeps the command itself simpler. *(00:11:40)*

- **Q:** Explain how per-format options in the front matter let you tweak each output, using the table of contents as the example.
    - **A:** Each output format has its own options. Setting `toc: true` under a format forces that output to include a table of contents. In class this put a table of contents in the PDF as well. *(00:12:23)*

- **Q:** Summarize what a brand YAML file does for a Quarto document.
    - **A:** It is a special file where you specify colours, logos and fonts. Quarto applies most or all of them to your document. This gives you a quick way to follow brand guidelines, whether your personal brand or your company's. *(00:13:04)*

## 4. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** Why label sections such as `# Introduction {#sec-intro}` instead of typing section numbers into the text yourself?
    - **A:** Quarto handles the numbering for you. If you insert a new section earlier, you don't have to change every "4.6.3" to "4.6.4" by hand. Trying that with find-and-replace would also mess up the existing 4.6.4 references. *(00:15:00)*

- **Q:** Why is a section label's prefix so strict, and what happens if you write `sec_` instead of `sec-`?
    - **A:** Quarto only recognizes the exact prefixes: `sec-` with a dash, `fig-` and `tbl-`. An underscore simply won't work. Writing a word like `figure` won't work either, because Quarto can't figure out what you meant. *(00:16:56)*

- **Q:** Why give a section an explicit label instead of relying on one generated from the header text?
    - **A:** You can sometimes get away with a label made from the exact header text. If the header contains a space, though, it breaks. An explicit label is the reliable way to name a section. *(00:15:15)*

- **Q:** Explain what a section label becomes in the rendered HTML and why that is useful.
    - **A:** It becomes an anchor: an extra piece of metadata in the URL. A link with that anchor goes to the page and also scrolls straight down to that section. This is how websites link directly to a section. *(00:15:40)*

- **Q:** Compare how a cross-reference label is created with how it is used in the text.
    - **A:** You create the label with a hash in curly braces in the header, such as `{#sec-intro}`. You refer to it anywhere in the document with `@` followed by the label, such as `@sec-data`. *(00:16:32)*

## 5. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** How does an in-text citation in `report.qmd` connect to an entry in `references.bib`?
    - **A:** The first word inside a BibTeX entry is the key for that citation, such as `gorman2014`. In the document you cite it with `@` and that key, so the two must match. The front matter's `bibliography:` line tells Quarto where to look for the entries. *(00:19:36)*

- **Q:** Why manage citations through a BibTeX file instead of typing them into the text?
    - **A:** Different places you submit to want different citation formats, such as author–year or a bracketed number. With Quarto's citation handling you can switch to MLA, Chicago or another format without editing any text. Everything is generated from the BibTeX file. *(00:22:19)*

- **Q:** Why add an explicit references section at the bottom of the report instead of letting Quarto place the list?
    - **A:** Some output types just put the references at the very end on their own. You may have an appendix or other follow-up material that belongs after the references, as in academic papers. Placing the section yourself gives you control over where the list goes. *(00:20:25)*

## 6. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** Explain how a table or figure produced by a code chunk, such as `tbl-species` or `fig-fit` in `report.qmd`, becomes something you can cross-reference.
    - **A:** You probably already have a caption on the chunk. You add a `label` option to the chunk, starting with `tbl-` for a table or `fig-` for a figure. You then refer to it in the text with `@`. *(00:22:53)*

- **Q:** Why must a code chunk's label start with `tbl-` or `fig-` rather than any name you like?
    - **A:** Quarto fills the reference in as "Table 1" or "Figure 1". It has to know whether the object is a table or a figure to write that text correctly. *(00:23:44)*

- **Q:** Why does `report.qmd` write `(@tbl-species)` with parentheses typed around the reference?
    - **A:** A reference inserts only the raw text, such as "Table 1". If you want parentheses, you have to write them yourself. Inside a sentence like "in Table 1" you leave them off. *(00:23:53)*

## 7. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** Why shouldn't you calculate the number of penguins and type 344 directly into the report's text?
    - **A:** If the data updates and you get a new data set, the hard-coded 344 is wrong and the report is out of date. Handling changing data is the whole point of this class. *(00:25:38)*

- **Q:** How does inline code such as `` `{python} len(penguins)` `` differ from a normal code chunk?
    - **A:** A single backtick marks code in Markdown. Starting it with a language in curly braces makes Quarto run it right inside the sentence. Instead of a big code chunk and its output, the result appears straight in the text. In the rendered report, the 333 shown came from code that actually ran. *(00:26:20)*

- **Q:** Explain why you would format a value inside inline code, for example with `round(r2, 2)` or an f-string.
    - **A:** A raw value such as an AUC score may carry seven decimal places, which you don't want in a sentence. Formatting it inline lets you report it to two decimal places. In Python you can do this with an f-string. *(00:26:37)*

- **Q:** Why must a value quoted in an abstract at the top of the report already be computed somewhere and loaded?
    - **A:** The report still runs top to bottom. A variable computed further down doesn't exist yet when the abstract is rendered. The value must be precomputed and loaded at the start. *(00:28:32)*

- **Q:** Explain why the instructor called saving every needed number with `pickle` and loading them all at the top of the report an "extreme".
    - **A:** It is how this class takes the rule to one extreme, to teach it. Saving out something like `len(penguins)`, which isn't used anywhere else, isn't necessary. In practice you know the rule, so you know when and how you are breaking it. *(00:29:13)*

- **Q:** Why should you never put heavy computation, such as a full cross-validation, back into the report?
    - **A:** You refactor code out of the report so that rendering ends up faster. Putting heavy compute back in completely negates the fact that you did that compute outside the report. Inline code should be kept to small calculations and used sparingly. *(00:30:19)*

- **Q:** Explain the instructor's "typo" example for why the report should load precomputed results.
    - **A:** If you misspell a word like "missing" in the report, fixing it shouldn't require rerunning a three-hour analysis. Having to do that really hinders your ability to move quickly. *(00:30:45)*

- **Q:** Why should a report usually load a summary table rather than the full million-row data set?
    - **A:** The report probably doesn't need the full data set, just summary tables of it. A script should save out the summary table, and the report should load only that. *(00:30:35)*

## 8. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** Why break a large report into child documents such as `intro.qmd`?
    - **A:** With several authors, the constant fight is merge conflicts and separating one person's work from another's. A 10,000-line file is also scary to flip through, even if it is all text. Smaller files help collaboration and version control, and let you focus on one section without editing unrelated text. *(00:32:24)*

- **Q:** Explain what Quarto actually does with `{{{< include intro.qmd >}}}` when it renders `report.qmd`.
    - **A:** It finds the file, copies its text and pastes it at that spot, then renders the report. It does not go to the child file, execute its code and bring back the output. It really is copy-paste. *(00:35:36)*

- **Q:** Why do relative paths inside a child document resolve from the main report rather than from the child's own folder?
    - **A:** The include copies and pastes the child's text into the main document, so the working directory comes from the report, not from where the child lives. In a complicated folder structure, a child that loads data may not render on its own. You lose the flexibility of rendering each file wherever you like. *(00:35:36)*

- **Q:** Why should a child document such as `intro.qmd` not have its own YAML header?
    - **A:** The YAML header gets copied and pasted into the middle of the main document along with the text. Your mileage will vary in what Quarto does with that stray YAML. *(00:36:25)*

- **Q:** Explain what a Quarto shortcode is, using `include` as the example.
    - **A:** Shortcodes, written in double curly and angle brackets, are commands that Quarto runs. `include` is one built into Quarto and simply points to a file. Others embed things such as a YouTube video from its ID, and you can build your own. *(00:34:12)*

- **Q:** Give an example from class of using includes for something other than splitting up a long document.
    - **A:** The instructor makes a README show exactly the same text as a Quarto website's front page by including the shared text in both. He also writes a conference workshop schedule once and includes it in every slide deck and page. That way it only ever needs editing in one place. *(00:38:54)*

## 9. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** Why does running `cd reports` and then `uv run quarto render` work for now, but stop being a good approach once code is refactored out?
    - **A:** It works while everything is self-contained in the one report. Once code comes out into scripts, the project may have different folder structures. You don't want to `cd` into each folder and back out to run things. The team must document where commands are run, typically from the project root. *(00:42:20)*

- **Q:** Explain how IDE buttons and Jupyter notebooks cause working-directory problems.
    - **A:** Tools like the RStudio render button guess the working directory. Jupyter changes the working directory to wherever the file is, so moving the file into a new folder structure breaks things. *(00:43:05)*

- **Q:** How does running a notebook or report from the command line avoid these path problems?
    - **A:** It forces the working directory to one place, so you don't have to change the paths to any of the files. *(00:43:32)*

- **Q:** Explain what a `_quarto.yml` file does when Quarto finds it where you run commands.
    - **A:** Quarto treats that folder as the starting point, or root directory, for all the commands and files that get run. It is Quarto's way of saying "I am now a project" instead of switching the working directory to each file. That is how the course textbook's lecture files in subfolders can still find each other. *(00:44:36)*

- **Q:** Why did the instructor warn against depending on the render or preview buttons in larger projects?
    - **A:** In more complicated projects with folder structures, those buttons just stop working. Or they work only when clicked in the IDE, while the same render fails from the command line. Running commands in the terminal is the least common denominator that everything can run. *(00:45:21)*

- **Q:** Why does a shared working directory matter for the scripts being refactored out of the report?
    - **A:** Those scripts will save and load files. Everyone needs the same working directory so people have a consistent way of running code. Files then all get saved in a consistent place. *(00:47:04)*

## 10. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** Why does `get_data.py` call `penguins.to_csv(output, index=False)` rather than leaving out `index=False`?
    - **A:** Without it, pandas writes a weird extra column into the CSV. It is just something you have to put in when saving with pandas. *(00:56:10)*

- **Q:** In `get_data.py`, why must `main` take an `output` parameter once it is decorated with `@click.option("--output", ...)`?
    - **A:** Click passes the option's value into `main`, and the function uses it as the path to save the CSV to. The instructor flagged forgetting this parameter as the mistake he made in the previous class. *(00:57:15)*

- **Q:** Explain why rendering `report.qmd` failed with `NameError: name 'penguins' is not defined` after the loading code moved into `get_data.py`.
    - **A:** The code that created `penguins` had literally been taken out of the report. The remaining chunk tried to do something with a variable that no longer existed. The failure makes sense. *(00:57:38)*

- **Q:** Why didn't running `uv run get_data.py --output penguin.csv` on its own make `report.qmd` render again?
    - **A:** The script wrote `penguin.csv`, but the report never loaded that data set. The instructor also didn't want the report to load it, because in theory it stands in for a million-row data set. A cleaned version was needed first. *(00:59:15)*

- **Q:** Explain how a pipeline of scripts compares to running a Quarto document top to bottom.
    - **A:** A pipeline is a sequence of things run in whatever order you want. It is like running the document from beginning to end. The difference is that you have manual control over what runs and in what order. *(00:57:57)*

## 11. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** Explain how `get_data.py` and `clean_data.py` are chained together into a pipeline.
    - **A:** Each script does its thing and saves a file, and the next step reads that file as its input. Here `get_data.py` writes `penguin.csv`, and `uv run clean_data.py --input penguin.csv --output clean.csv` reads it and writes `clean.csv`. You are literally chaining inputs and outputs together. *(01:02:20)*

- **Q:** Interpret the error `AttributeError: options. Did you mean: 'option'?` from running `clean_data.py`.
    - **A:** The script used `@click.options(...)`, which doesn't exist in click. The decorator is `click.option`, and each option is its own thing with its own decorator. The fix was `@click.option("--input")` and `@click.option("--output")` as two separate decorators. *(01:04:55)*

- **Q:** Why is it worth keeping a script, such as an EDA script, that only takes an input and doesn't feed the final report?
    - **A:** Data exploration is really important even when you don't know where it will lead. Sometimes in a meeting a conversation will bring up one of those exploration results you calculated. *(00:59:43)*

- **Q:** Why is it acceptable to keep all of a complicated cleaning process in a single script?
    - **A:** The point is to know the script's input and output: probably the raw data set in, and one cleaned data set out. *(01:05:35)*

- **Q:** Explain why having more than one cleaned data set is fine in a pipeline.
    - **A:** You might need one data set with all columns for EDA and another prepared for the model you care about. That creates a parallel fork in your compute. When you change the cleaning script, it regenerates whatever later steps need. *(01:05:43)*

- **Q:** Give examples of the different shapes a pipeline step can take beyond one input and one output.
    - **A:** One input can produce many outputs, such as five figures, saved as individual files or into an output directory. Some steps are inputs only, such as an EDA step that reads the cleaned data and spits out exploratory results. *(01:02:39)*

## 12. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Q:** Why prefix script names with numbers, as in `01_get_data.py` and `02_clean_data.py`?
    - **A:** As files multiply, the folder becomes unruly. Numbering the scripts makes it obvious what the execution order is. This course still asks you to document the order in your README, and the numbers help on top of that. *(01:06:31)*

- **Q:** Explain how numbered script names save typing in the terminal.
    - **A:** You can type `uv run 01` and press Tab, and the shell completes the rest of the file name. Typing the whole name isn't necessary. *(01:07:08)*

- **Q:** Compare dragging a file from Finder into the terminal with typing a prefix and pressing Tab.
    - **A:** Dragging works and makes sense for `cd` into a complicated folder structure. You won't always have a GUI to drag from, though. For running a script that is right there, typing a prefix and pressing Tab is easier than finding the window and dragging. *(01:08:30)*

## 13. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** Explain what the top of the refactored `report.qmd` loads and why.
    - **A:** It loads only the smaller, precomputed data the report needs. The data is named `penguins`, but it really comes from `clean.csv`. Typically you do all the compute elsewhere to create one summary table, and the report just loads it. *(01:09:28)*

- **Q:** Why could the `value_counts()` table stay in the report, and when should such code move out into a script?
    - **A:** `value_counts()` is fairly simple, so running it in the report is probably fine. If the code gets more and more complicated, refactor it into a small script off to the side and load its results. *(01:10:19)*

- **Q:** Summarize the benefits of having report code live in separate scripts.
    - **A:** When something needs fixing, it's clear where the code is. You can do interactive REPL work on that script without disturbing the Quarto document. Collaboration is easier because the pieces are smaller, so teammates working on different files don't risk merge conflicts. *(01:10:32)*

- **Q:** Explain why the final report at the end of the week should be the same deliverable as in week one.
    - **A:** The text and code are essentially the same and everything still runs. The code has just been taken out because that is more modular. *(01:11:28)*

- **Q:** Give an example of how clean data saved on its own enables work beyond the main report.
    - **A:** With the clean data available independently, you can do other side compute that may or may not be part of the report. The instructor has created a totally separate missing-data report as another `.qmd` file. It comes from the same clean or pre-clean data set. *(01:11:45)*

## 14. Intermediate files, formats and data folders ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:12:25–01:16:05*

- **Q:** Why might a pipeline step write something other than a CSV?
    - **A:** For a very big file, as in Capstone, a format such as Parquet may suit better. When a pandas column holds things like dictionary values, the input and output may end up being pickle files. *(01:12:54)*

- **Q:** Explain how a model-fitting step fits into the pipeline and the report.
    - **A:** The modelling script takes the data set as input and outputs a pickle or joblib object of the fitted model. The report then reads in that model object and calls something like `model.score` to get R². The compute stays somewhere else. *(01:13:11)*

- **Q:** Explain what thinking of the pipeline as a computational graph means for rerunning code after a fix.
    - **A:** If you update one piece, you only need to rerun the code downstream of it, not upstream. If you fix the model, you don't have to re-clean the data. With the code all inside the report, a model tweak reruns everything, which could waste two hours if each step takes an hour. *(01:14:11)*

- **Q:** Why move even a thirty-second step out of the code you are iterating on?
    - **A:** When you are trying to iterate rapidly, waiting thirty seconds each time stops you from working or thinking as fast as you want. Move that compute elsewhere, save its result and load it. You are essentially making your own cache. *(01:14:47)*

- **Q:** Explain the role of an intermediate data folder alongside original and final data.
    - **A:** It holds intermediate calculations that this report needs and no one else uses, saved to save time later on. You can throw them away and recreate them, and it doesn't matter. The folder names themselves don't matter either. *(01:16:01)*

- **Q:** Compare which pipeline outputs might go into a database and which might not.
    - **A:** An intermediate file that only this project needs probably doesn't need to be written to a database. The fully cleaned data you use for your actual model might be worth updating in the database. *(01:15:13)*

## 15. More commands to run, but each piece does one thing ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:16:05–01:18:16*

- **Q:** Why can `report.qmd` no longer be built with just `uv run quarto render report.qmd`?
    - **A:** The report now depends on files that other commands generate. You must first run the scripts that produce the data it needs, such as `get_data.py` and `clean_data.py`. The documentation has to list all of those commands, not just the render. *(01:16:18)*

- **Q:** Explain the trade-off of splitting the report into many scripts.
    - **A:** You have more commands to run because the work is split into more files. In exchange, when you need to fix or edit one particular thing, it sits in a much smaller, bite-sized piece. *(01:16:48)*

- **Q:** Explain how Git's replacement of `git checkout` illustrates the same principle as splitting a report into scripts.
    - **A:** `git checkout` switched branches, reset files and more, and doing so many things confused people. It was refactored into `git switch` for branches and `git restore` for files, each with one clear job. Scripts, like functions, should likewise each do one task. *(01:17:47)*

## 16. Validation at each step, parallel runs, and DAGs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:18:16–01:21:01*

- **Q:** Why can data validation checks be placed at each step of the pipeline instead of all at the end?
    - **A:** Validation belongs to different steps of the analysis, so each step can carry its own check. Right after loading, you might check for 344 rows with the expected columns. After cleaning, you might check that no missing values are left. *(01:18:37)*

- **Q:** Explain why splitting an analysis into separate script files makes parallel work possible.
    - **A:** Because the steps are separate files, you can open another terminal and run some at the same time. For example, you could run data validation checks while the model fits. Workflow tools can automate this, which is where the course goes next. *(01:19:24)*

- **Q:** Compare a pipeline's computational graph with Git's history.
    - **A:** Both are directed acyclic graphs (DAGs). In Git, branches are parallel work on the history of files. In an analysis pipeline, the branches are parallel compute. *(01:19:55)*

- **Q:** Why must everyone on a team run all pipeline commands from the repository root?
    - **A:** If people `cd` all over the place, everyone ends up with a different command for the same step. Running from the root gives everyone the same commands. That shared understanding matters even more once folders and subfolders are involved. *(01:20:25)*

---

- prompt: prompt-recall-2-understand.md @ 65eb21c
- prompt-hash: 17df43f38e78
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ a10966662fe6, links and section references removed
