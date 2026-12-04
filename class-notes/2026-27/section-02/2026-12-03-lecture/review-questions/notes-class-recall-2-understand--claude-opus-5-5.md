# Quarto reports and script pipelines: review questions, tier 2 — Understand

Date: 2026-12-03

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Making the report run: turning the folder into a `uv` project

*00:04:46–00:10:50*

- **Q:** Why did `uv run quarto render report.qmd` fail in a fresh clone of `2026-12-03-quarto-pipelines`, with "Jupyter is not available in this Python installation"?
    - **A:** Nothing in the project set it up as a `uv` project, so no environment held the packages the report needs, such as Jupyter. The render could not find what it needed to execute the Python code. *(00:05:31)*

- **Q:** Why might plain `quarto render report.qmd` fail even for someone who forgets about `uv` and has Python installed?
    - **A:** Which Python gets used by default depends on how Python was installed on your computer. That Python might not have all the packages the report needs. Plain `quarto render report.qmd` failed in class with the same "Jupyter is not available" error. *(00:06:30)*

- **Q:** Why did the instructor stress that `uv` is not the only way to manage a Python environment?
    - **A:** You have to be mindful of the toolset you are using. MDS has switched everything to `uv` for Python, but a future workplace might use Conda, Pyenv or Pixi instead. These are all different ways to manage a Python installation and its environment. *(00:05:44)*

- **Q:** Why did the first `uv sync`, run right after `uv init --bare`, not make the report renderable?
    - **A:** It only created the `.venv` virtual environment folder. The dependencies had not yet been listed in `pyproject.toml`, so there was nothing to install, and the terminal showed "Resolved 1 package". The packages were only installed after they were added to the dependency file and `uv sync` was run again. *(00:08:04)*

- **Q:** In the demo's `pyproject.toml`, why was listing `pandas` not strictly necessary, and why was it still acceptable?
    - **A:** `pandas` is already part of what `palmerpenguins` brings in, so in theory you don't need to list it. Listing it directly is still totally okay. *(00:08:16)*

- **Q:** What is the difference between what `pyproject.toml` lists and what the lock file `uv.lock` records?
    - **A:** `pyproject.toml` holds the direct dependencies you specified. The lock file contains every dependency down the entire chain. The second `uv sync` resolved the packages, created the lock file and then installed from it. *(00:09:46)*

- **Q:** Why does a Python Quarto report need `jupyter` installed in its environment?
    - **A:** Quarto executes everything other than R through Jupyter. Jupyter submits the code to the language, captures the output and passes that output back into Quarto. Without Jupyter in the environment, the Python chunks cannot be run. *(00:10:11)*

## 2. Output formats and options in the YAML front matter ([45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter))

*00:10:50–00:13:43*

- **Q:** Why did one `uv run quarto render report.qmd` produce both `report.html` and `report.pdf`, rendering the document twice?
    - **A:** The YAML front matter of `report.qmd` lists two formats under `format:`, `html` and `typst`. Quarto generates every format it is told to generate. *(00:11:40)*

- **Q:** How does passing a `--to` flag on the command line relate to the `format:` section of the YAML front matter?
    - **A:** The `--to` flag overrides the `format:` section, so a README command with `--to html` is fine. Setting default output formats in the YAML lets you keep the command itself simpler. *(00:11:40)*

- **Q:** Why did the PDF from `report.qmd` get a table of contents even though PDFs don't always show one?
    - **A:** Each output format has its own options. The demo sets `toc: true` under both `html` and `typst`, which forces the PDF to include a table of contents too. *(00:12:23)*

- **Q:** What does a `_brand.yml` file do for a Quarto document, and why is it useful?
    - **A:** It is a special file where you specify colours, logos and fonts, and Quarto applies most or all of them to your document. This gives you a quick way to follow brand guidelines, whether your personal brand or your company's. *(00:13:04)*

## 3. Section labels and cross-references ([45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents))

*00:13:43–00:17:34*

- **Q:** Why label a section, as in `# Introduction {#sec-intro}`, and cross-reference it rather than typing "Section 4.6.3" by hand?
    - **A:** Quarto handles the numbering for you. If you add a section earlier, you don't have to update every 4.6.3 to 4.6.4 yourself. Doing that with find-and-replace would also mess up the existing 4.6.4 references. *(00:14:23)*

- **Q:** Why does the instructor warn that a label must be written `sec-` with a dash and not `sec_`, and not a word like `figure`?
    - **A:** The prefixes are very strict, and an underscore simply won't work. Quarto will not work out that `figure` means a figure. Labels must start with `sec`, `fig` or `tbl`, followed by a dash. *(00:14:11)*

- **Q:** How does a section label like `{#sec-intro}` behave in the rendered HTML?
    - **A:** It becomes an anchor, an extra piece of metadata in the URL. A link with that anchor goes to the page and also scrolls straight down to that section. That is how websites link directly to a section. *(00:15:40)*

- **Q:** Why write an explicit label instead of relying on one taken automatically from the header text?
    - **A:** You can sometimes get away with a label that matches the header text exactly. If the header has a space, though, the automatic label breaks. An explicit label is a reliable way to name the section. *(00:15:15)*

- **Q:** How do creating a label and referring to it differ in a Quarto document?
    - **A:** You create the label with a hash inside curly braces after the header, such as `{#sec-data}`. You refer to it anywhere else with `@` followed by the label, such as `@sec-data`. Every cross-reference begins with `@`. *(00:16:32)*

## 4. Citations and the bibliography ([45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies))

*00:17:34–00:22:39*

- **Q:** How does a citation such as `[@gorman2014]` in `report.qmd` connect to an entry in `references.bib`?
    - **A:** The first word inside a BibTeX entry's braces is its key, here `gorman2014`. You cite it in the text with `@` and that key, so the two must match. The front matter also needs `bibliography: references.bib` to tell Quarto where to look for the references. *(00:19:36)*

- **Q:** When you copy a BibTeX entry from Google Scholar, which parts may you change, and why does changing the key matter?
    - **A:** You can fill in missing metadata, and you can change the first word, which is the citation key. The key is what you write after `@` in the document, so whatever you choose must match how you cite it. *(00:19:25)*

- **Q:** Why add an explicit references section, like `# References {.unnumbered}` with a `::: {#refs}` div, at the bottom of the report?
    - **A:** Depending on the output type, Quarto may just push the references in at the very bottom. Placing the section yourself controls where they go. This matters when an appendix or other follow-up material belongs after the references, as in academic papers. *(00:20:25)*

- **Q:** Why handle citations through a BibTeX file rather than typing them into the text?
    - **A:** Different places you submit reports to may require different citation formats, such as author–year ("McKinney, 2010") or a bracketed number. With Quarto's citation manager you can switch to MLA, Chicago or another format without manually editing any text. Everything is built from the BibTeX file. *(00:21:24)*

## 5. Cross-referencing tables and figures ([45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables))

*00:22:39–00:25:06*

- **Q:** How do you make a table produced by a code chunk, such as the species counts in `report.qmd`, cross-referenceable?
    - **A:** The chunk probably already has a caption (`#| tbl-cap:`). You add the label option to the chunk, such as `#| label: tbl-species`, and refer to it in the text with `@tbl-species`. *(00:22:53)*

- **Q:** Why must a code-chunk label start with `tbl-` or `fig-` rather than any name you like?
    - **A:** Quarto fills in the reference text itself, as "Table 1" or "Figure 1". It has to know whether the object is a table or a figure to know what the reference should say. *(00:23:44)*

- **Q:** What does `@tbl-species` actually insert into the text, and why does the demo write `(@tbl-species)` with parentheses?
    - **A:** A reference inserts only the raw text, such as "Table 1". If you want parentheses, you have to write them yourself. When the reference is part of the sentence, as in "in Table 1", you leave them off. *(00:23:53)*

- **Q:** Why did the instructor describe these labelling features as part of Quarto being a technical publishing platform?
    - **A:** Sections, figures, tables and even equations (with `eq-`) can be labelled and referred to. In HTML and many other formats, the references are clickable, and Quarto HTML shows a preview on hover. All of this feeds into any kind of technical writing. *(00:24:28)*

## 6. Inline code: numbers in sentences come from code ([45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code))

*00:25:06–00:31:10*

- **Q:** Why not calculate the number of penguins once and type 344 into the report text?
    - **A:** If the data updates and you get a new data set, the hard-coded 344 is wrong and the report is out of date. The instructor admitted he sometimes hard-codes numbers in practice, but this class shows you all the ways to do it. *(00:25:38)*

- **Q:** How does inline code such as `` `{python} len(penguins)` `` differ from a regular code chunk?
    - **A:** A single backtick is Markdown's way of marking code. Starting it with a language in curly braces runs the code in line. Instead of a big chunk with output below it, the result goes straight into the sentence. The instructor called this really different from normal Jupyter notebooks. *(00:26:20)*

- **Q:** Why does the demo write `` `{python} round(r2, 2)` `` instead of inserting `r2` directly?
    - **A:** A computed value like an R² or an AUC score may have seven decimal places, which you don't want in a sentence. You can format the value inline, for example with `round` or a Python f-string, so it reports only two decimals. *(00:26:37)*

- **Q:** Why must a value such as R² that you quote in an abstract at the top of the report already be computed somewhere?
    - **A:** The report still runs top to bottom. You can't use a variable at the top that only gets computed further down. It has to be precomputed and loaded before the point where you use it. *(00:28:32)*

- **Q:** Why does the instructor call this course's practice of saving every needed number with `pickle` "extreme"?
    - **A:** In the course's version, a report would begin with a whole bunch of pickle loads for every variable it needs. That takes the rule to one extreme on purpose. In practice, you know the rule, so you know when and how you are breaking it. *(00:29:13)*

- **Q:** Why is `len(penguins)` acceptable as an inline calculation, while full cross-validation in the report is not?
    - **A:** `len(penguins)` is a small calculation that isn't used elsewhere in the code, so saving it out with pickle would be pointless. Heavy computation in the report "completely negates" doing the computation outside it. The point of refactoring the code out is that rendering the report stays fast. *(00:30:19)*

- **Q:** Explain the instructor's typo example for why a report should not do the analysis's heavy computation.
    - **A:** If you spell "missing" wrong and want to fix the typo, you should not have to rerun a three-hour analysis just to re-render the report. Having to do that really hinders your ability to move quickly. *(00:30:45)*

## 7. Child documents with `include` ([45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents))

*00:31:10–00:39:45*

- **Q:** Why split a large report into smaller child documents such as `intro.qmd`?
    - **A:** With several authors, you are always fighting merge conflicts and trying to separate one person's work from another's. A 10,000-line file is also scary to flip through, even if it is all text. Smaller files help with collaboration and version control, and they help you focus without editing unrelated text. *(00:31:45)*

- **Q:** Why did the introduction disappear from the rendered report after its text was moved into `intro.qmd`?
    - **A:** The text had literally been taken out of `report.qmd`, and nothing yet pointed back to the new file. The report needs an include, `{{{< include intro.qmd >}}}`, to bring the intro document back in. *(00:33:18)*

- **Q:** What is a shortcode like `{{{< include intro.qmd >}}}` in Quarto?
    - **A:** The double curly-angle-bracket syntax marks a command for Quarto to run. Other shortcodes exist, such as one that takes a YouTube ID and writes the HTML to embed the video. You can build your own. `include` is one that comes with Quarto, and it points to a file. *(00:33:44)*

- **Q:** How does `include` actually work when the report renders?
    - **A:** Quarto finds the file, copies it, pastes it in place, and then renders the report. It does not go to the child file, execute its code and bring back the output. It really is copy and paste. *(00:35:36)*

- **Q:** Why might a child document that loads data with a relative path fail when the files live in separate folders?
    - **A:** Because `include` just copies and pastes, the real working directory comes from the main report, not from the child's folder. Relative paths in the child are always resolved from the main document. In a complicated folder structure you lose the flexibility of rendering each file wherever you like. *(00:34:51)*

- **Q:** Why leave the YAML header out of a child document such as `intro.qmd`?
    - **A:** The YAML header would be copied and pasted into the middle of the parent document. Your mileage will vary in what Quarto does with that stray YAML. The instructor admitted he hasn't always been consistent about this, so don't follow his older examples. *(00:36:25)*

- **Q:** Give an example from class of using `include` for something other than splitting a long report, and explain the benefit.
    - **A:** One example is a workshop schedule written once in its own file and included in every slide deck and page. Another is a README that includes the same text as a Quarto website's front page. Either way, text that appears in several places only has to be edited in one place, and everywhere else updates. *(00:38:54)*

## 8. Where commands run: the working directory and `_quarto.yml` ([45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories))

*00:39:45–00:47:27*

- **Q:** Why does `cd`-ing into `reports` and rendering there work for now, but stop being a good approach once code comes out of the report?
    - **A:** It works while everything is self-contained in one report. Once things come out, you may have different folder structures, and you don't want to `cd` into each folder to run something and then `cd` back out. The team needs to document clearly where commands run, and typically that is always the project root. *(00:42:20)*

- **Q:** Why do IDE buttons and Jupyter notebooks cause path problems, and how does running from the command line help?
    - **A:** IDE buttons sometimes guess the working directory. Jupyter changes the working directory to wherever the notebook file is, so moving the file breaks its paths. Executing from the command line forces the working directory to one place, so you don't have to change the paths to any files. *(00:43:05)*

- **Q:** Why does the instructor warn against relying on the render or preview button in RStudio and other IDEs?
    - **A:** In more complicated projects with folder structures, those buttons just stop working. They may also work when you click them in the IDE while the same render fails from the command line. Running commands in the terminal is the common denominator that everything can do. *(00:45:21)*

- **Q:** What does a `_quarto.yml` file tell Quarto, and why did DSCI 521 have you create one?
    - **A:** When Quarto finds the file where you run commands, it treats that location as the root for all the files it runs and finds. It is Quarto's way of saying "I am now a project", rather than switching the working directory to each file. This is how the course textbook's files in subfolders can still find each other. *(00:44:21)*

- **Q:** Why does a consistent working directory matter once a report's code is refactored into scripts?
    - **A:** The refactored scripts will be saving and loading files. Everyone needs the same working directory so people have a consistent way of running the code, and the files all get saved in a consistent way. *(00:47:04)*

## 9. Refactoring code out of the report: `get_data.py` ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:53:18–00:59:15*

- **Q:** Why did `uv run quarto render report.qmd` fail with `NameError: name 'penguins' is not defined` after the loading code moved to `get_data.py`?
    - **A:** The code that created `penguins` had literally been taken out of the report. The remaining chunk tried to do something with `penguins`, which no longer existed. The report can't be rendered with just one command anymore. *(00:57:38)*

- **Q:** Why does `get_data.py` call `penguins.to_csv(output, index=False)` rather than `to_csv(output)`?
    - **A:** It is something you have to put in for pandas. Otherwise you get a weird extra column in the CSV. *(00:56:10)*

- **Q:** How does the file name in `uv run get_data.py --output penguin.csv` reach the code that writes the CSV?
    - **A:** `@click.command()` and `@click.option("--output", ...)` make `main` a command-line tool with an `--output` option. `main` must take an `output` parameter, which is then used in `to_csv`. The instructor flagged forgetting that parameter as the mistake he made last class. *(00:57:04)*

- **Q:** Explain what a pipeline is, as the instructor described it once the report's code was split into scripts.
    - **A:** A pipeline is a sequence of things that get run in whatever order you want, so there is now a chain of steps to reach the final report. It is like running the document from beginning to end, but you have manual control of what runs and in what order. *(00:58:57)*

## 10. Chaining scripts: `clean_data.py`, inputs to outputs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*00:59:15–01:05:43*

- **Q:** How do `get_data.py` and `clean_data.py` work together as a pipeline?
    - **A:** One script does its thing and saves a file, and the next step reads that file as its input and saves its own output. `uv run clean_data.py --input penguin.csv --output clean.csv` reads the file that `get_data.py` wrote. You are literally chaining inputs and outputs together. *(01:02:20)*

- **Q:** Why did the first runs of `uv run clean_data.py --input penguin.csv --output clean.csv` fail, with `TypeError: main() missing 1 required positional argument: 'output'` and then `AttributeError: options. Did you mean: 'option'?`, and what fixed it?
    - **A:** The two options had not been declared correctly, so `--output` never reached `main`. Then `@click.options` was tried, which doesn't exist. The fix was one `@click.option` decorator per option, `@click.option("--input")` and `@click.option("--output")`, because "each option is its own thing". *(01:04:55)*

- **Q:** Give examples of steps in a pipeline that don't map one input to one output.
    - **A:** A step can take one input and produce many outputs, such as five figures, saved as individual file names or into an output directory. Some steps only take inputs, such as an EDA script that just needs the cleaned data and spits out exploratory results. *(01:02:39)*

- **Q:** Why keep data-exploration code in its own script even if its results don't go into the report?
    - **A:** Data exploration is really important, and sometimes a meeting brings up one of the exploration results you calculated. Splitting the code into scripts lets you keep all that code. *(00:59:43)*

- **Q:** Why is it acceptable to keep a complicated data cleaning process in a single script?
    - **A:** It's okay as long as you know what the script's input is, probably the raw data set, and what its output is, probably one cleaned data set. As you do more EDA or need more variables, you change the cleaning script, and it regenerates the data set needed later on in the pipeline. *(01:05:35)*

- **Q:** What did the instructor mean by a "parallel fork in your compute" when producing more than one clean data set?
    - **A:** You might make one cleaned data set with all the columns for EDA and another for pre-processing for the model you actually care about. The pipeline then branches into parallel paths from the same cleaning step. *(01:05:43)*

## 11. Numbering scripts and tab completion

*01:05:43–01:08:43*

- **Q:** Why might you name the scripts `01_get_data.py` and `02_clean_data.py`?
    - **A:** As files multiply, the folder becomes unruly. A number in front makes the execution order really obvious, so you aren't left figuring out what to run first. *(01:06:31)*

- **Q:** If the README must document the run order anyway, why do numbered file names still help?
    - **A:** This course requires you to document the order in your README, but having the number in the file name helps too. Numbers also save typing: type `uv run 01`, press Tab, and the rest of the file name gets completed. *(01:07:08)*

- **Q:** Compare dragging a script from the Finder window into the terminal with typing a prefix and pressing Tab.
    - **A:** Dragging works and is fine, and it makes sense for `cd`-ing into a complicated folder structure. You won't always have a GUI to drag from, though. For a script that is right there, it's easier to type the start of the name and hit Tab than to find the window and drag the file in. *(01:07:56)*

## 12. The report reads only what it needs ([47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines))

*01:08:43–01:12:25*

- **Q:** Why does the refactored `report.qmd` load `clean.csv` instead of loading and cleaning the raw penguins data itself?
    - **A:** The report only needs to read in the pieces that matter for it to run. Typically that is a small, precomputed version of a table rather than the raw data. All the input–output steps happen beforehand, outside the report. *(01:10:12)*

- **Q:** Why was `value_counts()` allowed to stay in `report.qmd`, and when should code like it move out?
    - **A:** `value_counts()` is fairly simple, so the report can probably get away with running it. If that code gets more and more complicated, refactor it into a little script off to the side and just load its results in the report. *(01:10:19)*

- **Q:** Explain the benefits the instructor gave for keeping each piece of computation in its own script.
    - **A:** When something needs fixing, it's obvious where the code is. You can work on that script interactively in a REPL without messing with the Quarto document. Smaller pieces also make collaboration easier: a teammate can fix one file while you work on another, without risking a merge conflict. *(01:10:32)*

- **Q:** How should the final report after refactoring compare with the report from week one?
    - **A:** It should be essentially the same deliverable, with the same text, the same code and everything still running. The difference is that the code has been taken out because it is more modular. *(01:11:28)*

- **Q:** How does having clean data as its own file make side analyses easier?
    - **A:** Once the clean data exists on its own, you can do other computation from it, whether or not it is part of the report. The instructor has written a totally separate missing-data report as another `.qmd` file built from the same clean data. *(01:11:45)*

## 13. Intermediate files, formats and data folders

*01:12:25–01:16:05*

- **Q:** Why might pipeline steps pass Parquet or pickle files instead of CSVs?
    - **A:** This class uses CSV, but for a very big file you might use Parquet or another format. If a pandas column holds something like dictionary values, a pickle file may be the input–output format instead. *(01:12:25)*

- **Q:** How does a modelling step fit into a script pipeline that feeds `report.qmd`?
    - **A:** The modelling script's input is the data set, and its output is a pickle or joblib object of the fitted model. The report then reads in the model object and calls something like `model.score` to report R². The computation happens elsewhere. *(01:12:58)*

- **Q:** Explain why the computational graph means fixing the model does not require cleaning the data again.
    - **A:** When you update one piece, you only rerun the code downstream of it, not the code upstream. With everything in the report, a model tweak reruns all the code. If each step takes an hour, that wastes two hours of compute to fix one thing. *(01:13:54)*

- **Q:** Why move even a thirty-second step out of the report and save its result?
    - **A:** When you are rapidly iterating, waiting even thirty seconds is a big issue that stops you from working or thinking as fast as you want. Moving that computation elsewhere and just loading the result means you are making your own cache, a precomputed saved version. *(01:14:20)*

- **Q:** Why can the intermediate data folder (for example `02_working`) be deleted at any time?
    - **A:** It only holds intermediate calculations that this report needs and no one else uses, saved to save time later. Because the pipeline can recreate them, throwing them away doesn't matter. The folder names themselves don't matter either. *(01:15:43)*

- **Q:** When swapping flat files for a database, why might intermediate results and the final clean data be treated differently?
    - **A:** An intermediate file may only matter within this project and no one else needs it, so it may not be worth writing to the database. The fully cleaned data you use for your actual model might be worth updating in the database. *(01:15:13)*

## 14. More commands to run, but each piece does one thing

*01:16:05–01:18:16*

- **Q:** Why does documenting how to run the report now take more than `uv run quarto render report.qmd`?
    - **A:** The file has been split into more files that must run first to generate the data the report needs. You can't just run that one command, or its `docker compose` version, anymore. Every one of those commands has to be documented. *(01:16:18)*

- **Q:** What is the trade-off in splitting a report into many scripts, and why is it worth it?
    - **A:** You have more commands to run. In return, anything you need to fix or edit is in a much smaller, bite-sized piece. It's the same reason you write functions that each do one little task. *(01:16:48)*

- **Q:** How does Git's replacement of `git checkout` with `git switch` and `git restore` illustrate this refactoring?
    - **A:** `git checkout` switched branches, reset files and more, and doing so many things confused a lot of people. It was refactored so that `git switch` works with branches and `git restore` resets files. Each command now has one clear job, just as each script should. *(01:17:39)*

## 15. Validation at each step, parallel runs, and DAGs

*01:18:16–01:21:01*

- **Q:** Why can data validation checks be spread across the pipeline instead of all running at the end?
    - **A:** Your analysis has different steps, so each step can have its own check. Right after loading, you can check the expected rows (around 344) and columns. After cleaning, you can check that no missing values are left. *(01:18:37)*

- **Q:** How does splitting the analysis into separate files make parallel work possible?
    - **A:** Because the steps are separate files, you can open another terminal and run another step at the same time. For example, you can run the data validation checks while the model is fitting. Tools that automate this are where the course goes next. *(01:19:10)*

- **Q:** Compare the computational graph of an analysis pipeline with Git history.
    - **A:** Both are directed acyclic graphs, or DAGs. In Git, the graph holds the history of the files, and branches are parallel work. In an analysis pipeline, the branches can be parallel computation, and the graph also gives the execution order. *(01:19:51)*

- **Q:** Why must everyone on a team run all pipeline commands from the repository root?
    - **A:** If people `cd` all over the place, everyone ends up with a different command. Running from the root gives the team one shared understanding of how the code runs. The instructor noted this matters most once folders and subfolders are involved. *(01:20:25)*

---

- prompt: prompt-recall-2-understand.md @ 65eb21c
- prompt-hash: 17df43f38e78
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-04
- notes-input: notes-class-main--claude-opus-5-5.md @ 156a0e3ad335, links and section references removed
