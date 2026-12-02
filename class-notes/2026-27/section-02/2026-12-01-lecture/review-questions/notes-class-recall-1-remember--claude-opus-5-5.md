# Non-interactive Python scripts with `click`: review questions, tier 1 — Remember

Date: 2026-12-01

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Warm-up: a new repository with `click` and `sum.py`

*00:02:30–00:06:45*

- **Q:** What was the demo repository created for this class called?
    - **A:** `2026-12-01-scripts`. *(00:02:43)*

- **Q:** Which Python package did the warm-up ask you to install into the new virtual environment?
    - **A:** The `click` package. *(00:02:54)*

- **Q:** Name the Python file and the function the warm-up asked you to create.
    - **A:** A file `sum.py` containing a `sum` function. *(00:06:32)*

- **Q:** What technical term did the instructor give for the single Python file of functions created in the warm-up?
    - **A:** A Python module. *(00:03:06)*

- **Q:** Which two commands did the instructor run to get the `2026-12-01-scripts` repository onto his computer and move into it?
    - **A:** `git clone git@github.com:chendaniely/2026-12-01-scripts.git`, then `cd 2026-12-01-scripts`. *(00:06:51)*

## 2. Review: creating the environment with `uv`

*00:06:45–00:09:57*

- **Q:** Which command, learned in DSCI 521, did the instructor use to start the `uv` project in `2026-12-01-scripts`?
    - **A:** `uv init`, run as `uv init --bare`. *(00:07:01)*

- **Q:** What does the `--bare` flag of `uv init` do, and which file did it create here?
    - **A:** It makes `uv init` create fewer things. Here it created only the `pyproject.toml` file. *(00:07:28)*

- **Q:** State what the instructor said about whether you need `--bare` with `uv init` in the future.
    - **A:** You probably don't need the `--bare` flag. *(00:07:18)*

- **Q:** What shortcut did the instructor admit to when he typed `click` into `pyproject.toml` without a version, and what does that shortcut cause?
    - **A:** You could and should set the package's actual version. Without one, you get the latest version as of the moment you run the code. *(00:08:08)*

- **Q:** What are the bracketed sections of a `pyproject.toml` file called?
    - **A:** Tables. *(00:08:25)*

- **Q:** Which version of `click` did `uv add click` find, and how did it write the dependency into `pyproject.toml`?
    - **A:** Version 8.5.1. It wrote `click>=8.5.1`. *(00:09:02)*

- **Q:** According to the instructor, how would `uv add` have written the version if the uv table settings for explicit versions had been set?
    - **A:** With `==` (double equals) instead of `>=`. *(00:09:02)*

- **Q:** Besides editing `pyproject.toml`, what else did `uv add click` do, according to its output?
    - **A:** It created the virtual environment, printing `Creating virtual environment at: .venv`. *(00:09:13)*

- **Q:** Which command did the instructor name as the one to document in your README for starting over from the beginning, and which file does it create?
    - **A:** `uv sync`. It creates the `uv.lock` file. *(00:09:42)*

## 3. Checking the active environment, and writing `sum.py`

*00:09:57–00:12:05*

- **Q:** What did Positron turn on by default when the instructor opened the new `2026-12-01-scripts` repository with `positron .`?
    - **A:** Nothing. No environment was turned on by default. *(00:10:09)*

- **Q:** Which visual check in Positron did the instructor stress, and what goes wrong if it fails?
    - **A:** Check that the interpreter path shows the project environment's location. If it doesn't, your Python code is not running in the environment you think it is. *(00:10:24)*

- **Q:** Which word did the instructor begin every Python command in the terminal with?
    - **A:** `uv`, as in `uv run ...`. *(00:10:41)*

- **Q:** Which file lets an R project auto-activate its environment when R starts?
    - **A:** The `.Rprofile` file. *(00:10:58)*

- **Q:** Reproduce the `sum` function written in `sum.py`.
    - **A:** `def sum(x, y):` followed by `return x + y`. *(00:11:47)*

## 4. Why pull code out of the Quarto report ([42.2.1 Why write scripts?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#why-write-scripts))

*00:12:09–00:14:55*

- **Q:** What does this week's homework ask you to do with the code in your group's Quarto document?
    - **A:** Rip all the code out of the Quarto document into separate scripts. *(00:12:27)*

- **Q:** What advice had students been given earlier about the complexity of their project code, given this week's refactor?
    - **A:** Keep the code fairly simple, because this week is a massive refactor. Complicated code makes exam week harder, and that's on you. *(00:12:27)*

- **Q:** What did the instructor say the report was really asked to contain, apart from text?
    - **A:** Just a table and a figure. *(00:13:15)*

- **Q:** State the quality-of-life benefit of a report with the code taken out.
    - **A:** It's a smaller document with less to scroll through when all you care about is the words. *(00:13:39)*

- **Q:** List the small edits the instructor said still cause merge conflicts when people share one file, even with a verbal agreement on who works on what.
    - **A:** Someone puts in a new line, adds a comment, or fixes a typo. *(00:14:27)*

## 5. REPL versus scripts ([42.1 Read-eval-print-loop (REPL) framework versus scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#read-eval-print-loop-repl-framework-i.e.-interactive-mode-versus-scripts))

*00:14:55–00:19:26*

- **Q:** What does REPL stand for?
    - **A:** Read-eval-print loop. *(00:15:06)*

- **Q:** How is a script typically run once it is finished?
    - **A:** You call the script on its own and it runs from top to bottom. *(00:15:26)*

- **Q:** What did `sum(1, 2)` return when the instructor ran `sum.py` in the REPL?
    - **A:** `3`. *(00:17:58)*

- **Q:** What did the first `uv run sum.py` print, and what did the instructor have to add to see a result?
    - **A:** It printed nothing. He had to wrap the call in `print()`, after which it printed `11`. *(00:18:44)*

- **Q:** Which block of project code did the instructor give as an example of code that could become a reusable function?
    - **A:** Code that hits the Kaggle API, downloads the data (perhaps unzipping it) and saves it into the raw folder. *(00:17:06)*

- **Q:** What will the project ask you to do with your code next week?
    - **A:** Write it into smaller functions. *(00:16:08)*

## 6. Where scripts meet this week's data validation

*00:19:26–00:21:51*

- **Q:** How many data checks does this week's project work ask you to write?
    - **A:** Ten. *(00:19:50)*

- **Q:** Which data validation examples did the instructor say he had updated?
    - **A:** All the Python examples. *(00:19:40)*

- **Q:** What file layout for data checks did the instructor say Python scripts make possible?
    - **A:** One file per data check. *(00:20:03)*

- **Q:** At which points in an analysis did the instructor say data checks happen?
    - **A:** At almost every step, not just at the beginning, after cleaning, or before or after model fitting. *(00:20:11)*

- **Q:** Is it acceptable to load the same raw dataset in several different check scripts?
    - **A:** Yes. You can load the same dataset in three different scripts; it doesn't matter. *(00:21:17)*

## 7. Scripts that take inputs, and the link to DSCI 524

*00:21:51–00:23:23*

- **Q:** State the goal the instructor set for the Python script in this part of the class.
    - **A:** A Python script you can call directly from the command line and also pass actual inputs to. *(00:21:55)*

- **Q:** How did the instructor say he often runs his own data analyses?
    - **A:** He just runs everything from top to bottom, because the data flow is so specific to the one dataset. *(00:22:24)*

- **Q:** What is the topic of DSCI 524, the course this material flows into?
    - **A:** Python packaging. *(00:22:49)*

- **Q:** Will DSCI 524 have you keep working on the same code as this course?
    - **A:** No. You start over and create a new package, though the skills carry over. *(00:23:06)*

## 8. Anatomy of a Python script ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:23:23–00:27:26*

- **Q:** List, in order, the comment headers that lay out `sum.py`.
    - **A:** `# docs`, `# libraries`, `# custom functions`, `# command line arguments`. *(00:23:39)*

- **Q:** State the order of imports recommended by the PEP 8 style guide, as given in class.
    - **A:** Libraries built into Python first, then the ones you've installed, then your own custom modules last. *(00:23:39)*

- **Q:** Which pair of libraries did the instructor use to show how an unused import confuses a reader?
    - **A:** `pandas` and `polars`, both imported, with only `pandas` used. *(00:24:45)*

- **Q:** Which import did the instructor add to demonstrate a linter warning, and what message did it get?
    - **A:** `import json`. It was flagged as "imported but unused". *(00:26:12)*

- **Q:** What kind of tools in IDEs flag unused imports?
    - **A:** Static analysis tools (linters), which scan your code, for example for whether `pd.` appears anywhere. *(00:26:12)*

- **Q:** Where in a file does the instructor himself like to put his functions?
    - **A:** At the very top. *(00:27:13)*

## 9. Command-line arguments and modules ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:27:26–00:29:17*

- **Q:** In the command `cd something`, what is `something`, according to the instructor?
    - **A:** A parameter passed into the bash command `cd` (change directory). *(00:27:35)*

- **Q:** What personal script did the instructor describe keeping on his computer?
    - **A:** A file-renamer script that takes a folder of GoPro footage, splits each name by the dash and moves the two pieces around so files sort properly. *(00:27:57)*

- **Q:** How did the instructor say you run your own small tool scripts?
    - **A:** With `uv run python` plus the script, followed by whatever inputs you want. *(00:28:31)*

- **Q:** Define a Python module as the instructor described it.
    - **A:** Think of it as a package that's one file: a single `.py` file, versus a package, which is a bigger thing you install. *(00:28:42)*

## 10. The `if __name__ == "__main__":` guard ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:29:17–00:35:44*

- **Q:** Quote the guard line added near the bottom of `sum.py`, and the function call it guards.
    - **A:** `if __name__ == "__main__":`, which calls `main()`. *(00:29:41)*

- **Q:** What single line did the file `test.py` contain?
    - **A:** `import sum`. *(00:30:15)*

- **Q:** What got printed when `test.py` imported `sum` before the guard was added?
    - **A:** `11`. *(00:30:37)*

- **Q:** State which two ways of using a file the `if __name__ == "__main__":` guard tells apart.
    - **A:** Importing the file versus running it as its own script from top to bottom. Code under the guard does not run on import. *(00:31:36)*

- **Q:** After `import sum` in `test.py`, how can you still run the guarded `main` function?
    - **A:** Call it explicitly as `sum.main()`. *(00:35:07)*

- **Q:** What warning did the instructor give about re-importing a module you have edited in the same Python session, and what is the fix?
    - **A:** Re-importing does not update it, so your fix (even a new `print`) seems to do nothing. Click the restart button in Positron or VS Code to turn Python off and on again. *(00:33:38)*

- **Q:** Which alternative to restarting did the instructor mention, and what is his advice?
    - **A:** A built-in Python module can reimport something, but it leaves temporary code in your script. His advice is to just click the restart button. *(00:34:39)*

- **Q:** In which course did the instructor say you will really run into the re-import problem?
    - **A:** DSCI 524. *(00:34:13)*

## 11. `click` and Python decorators ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:35:44–00:41:52*

- **Q:** Which command, with which output, did the instructor set as the target for `sum.py`?
    - **A:** `uv run sum.py 1 10`, which should print `11`. *(00:36:14)*

- **Q:** What is `click`?
    - **A:** One of the Python packages that help parse command-line arguments; the course has settled on it. *(00:37:01)*

- **Q:** Quote the error `uv run sum.py` gave when `main` used `num1` before anything defined it.
    - **A:** `NameError: name 'num1' is not defined`. *(00:36:14)*

- **Q:** Which function in `sum.py` receives the command-line values?
    - **A:** The `main` function. *(00:38:12)*

- **Q:** Where does the name `main` come from?
    - **A:** It is a convention from the C language. *(00:38:12)*

- **Q:** What is the `@` notation placed above `def main` called, and which one starts a `click` command?
    - **A:** A Python decorator; `@click.command()`. *(00:39:16)*

- **Q:** Define a decorator as the instructor did.
    - **A:** A regular Python function (technically a callable) that takes a function as input and returns a modified version of that function. *(00:39:28)*

- **Q:** How did the instructor rewrite the `@click.command()` decorator without the `@` symbol?
    - **A:** As a new function, `new_main`, set equal to `click.command` applied to `main`. *(00:39:46)*

- **Q:** Which other use of decorators did the instructor describe, and what does it set up?
    - **A:** Memoization, which sets up a cache of inputs and outputs so repeated calls are looked up instead of recomputed. *(00:40:48)*

- **Q:** In what order are stacked decorators read, and which R feature did the instructor compare this to?
    - **A:** Top to bottom, the top one being the outermost. He compared it to the R pipe operator versus reading nested code inside out. *(00:41:39)*

## 12. Positional arguments with `@click.argument` ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:41:52–00:45:19*

- **Q:** Which `click` decorator declared `num1` and `num2` as positional inputs to `sum.py`, and with what type?
    - **A:** `click.argument`, with `type=int`. *(00:42:27)*

- **Q:** Which positions on the command line become `num1` and `num2`?
    - **A:** `num1` is the first command-line argument (index `[0]`) and `num2` the second (index `[1]`). *(00:43:00)*

- **Q:** Quote the error `uv run sum.py 1 10` gave once the decorators were in place but `main` took no parameters.
    - **A:** `TypeError: main() got an unexpected keyword argument 'num1'`. *(00:43:34)*

- **Q:** What fixed that `TypeError`, and what did `uv run sum.py 1 10` print afterwards?
    - **A:** The function itself had to take the parameters, `def main(num1, num2):`. It then printed `11`. *(00:43:39)*

- **Q:** What input did the instructor give as an example for a cleaning script in this week's project?
    - **A:** The path to your raw dataset. *(00:44:05)*

- **Q:** Does this class require one function per small operation in your cleaning code?
    - **A:** No. Fifty lines of cleaning code can be one function; just make each block one function. *(00:44:43)*

## 13. Named options and multi-line commands ([44.3 Positional arguments vs options in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python))

*00:45:19–00:50:26*

- **Q:** Which Python habit did the instructor say named command-line options resemble, one he follows himself?
    - **A:** Writing function calls with keyword arguments (kwargs) so it's clear what each piece means. *(00:46:09)*

- **Q:** Which pair of option names did the instructor suggest for a script with an input path and an output path?
    - **A:** `input` and `output`. *(00:46:57)*

- **Q:** What two changes turn `click.argument('num1', type=int)` into a named option?
    - **A:** Use `click.option` instead, and add the `--` prefix: `@click.option('--num1', type=int)`. *(00:47:38)*

- **Q:** Which command ran `sum.py` with named options, and what did it print?
    - **A:** `uv run sum.py --num1=1 --num2=10`, which printed `11`. *(00:47:46)*

- **Q:** Quote the error the old positional call `uv run sum.py 1 10` gave after the switch to options.
    - **A:** `Error: Got unexpected extra arguments (1 10)`. *(00:47:54)*

- **Q:** Which character splits a single Bash command over several lines, and what does it tell Bash?
    - **A:** A backslash `\` at the end of the line, telling Bash the command continues on the next line instead of running at the newline. *(00:49:10)*

- **Q:** Where did the instructor say you'll often see commands split with backslashes?
    - **A:** In README files, and especially in very long `docker run` commands. *(00:48:47)*

- **Q:** Does Python have this backslash line continuation for commands, according to the instructor?
    - **A:** No, "we don't have this in Python." *(00:49:25)*

## 14. How to split up the data validation checks

*00:51:31–00:55:09*

- **Q:** Can you turn your scripts into functions while refactoring this week?
    - **A:** Yes. That's what next week asks for anyway, so it makes your life easier. *(00:51:35)*

- **Q:** How is the data validation example you were given structured?
    - **A:** As one data validation script that does everything. *(00:52:13)*

- **Q:** If all validation checks are in one script and your data needs duplicates dropped, when must that script run?
    - **A:** At the very end of the analysis, after the whole cleaning and preprocessing has been done. *(00:52:46)*

- **Q:** What two-file split for validation checks did the instructor suggest?
    - **A:** Pre-data-cleaning and post-data-cleaning. *(00:54:27)*

- **Q:** Name the course in which the instructor said you'll learn to run checks right after each step.
    - **A:** Capstone. *(00:53:50)*

## 15. Saving intermediate objects ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*00:55:09–01:01:24*

- **Q:** Which two ways of saving a scikit-learn model did the instructor name, and which one is documented by scikit-learn?
    - **A:** `pickle` and `joblib`; `joblib` is documented in the scikit-learn documentation. *(00:56:07)*

- **Q:** Which file format and functions save objects in R?
    - **A:** An RDS file, with read RDS and save RDS. *(01:00:58)*

- **Q:** What does "milestone" mean when the instructor says to save an object after each milestone step?
    - **A:** A milestone step in the analysis, not a course milestone. *(00:56:38)*

- **Q:** State the save-and-reload workflow for data the instructor expects in this class.
    - **A:** Read in a CSV, clean it, save the clean data as a CSV, then read that CSV back in right before fitting the model. *(00:56:47)*

- **Q:** Which file format did the instructor call the most flexible for tabular data?
    - **A:** CSV. *(00:57:30)*

- **Q:** What did the instructor say about parquet files?
    - **A:** They are another way to read and write tabular data that also works across different languages. *(00:57:56)*

- **Q:** Which plotting library does the instructor think in, which leads him to load saved data into R?
    - **A:** `ggplot2`. *(00:58:07)*

- **Q:** Which folder structure from milestone 1 exists for intermediate objects?
    - **A:** `data/raw` (or original) and final, possibly with an intermediate folder in the middle. *(00:58:32)*

- **Q:** What happens to a saved file when you rerun the script, and which two workarounds did the instructor give?
    - **A:** It gets rewritten. Use an if statement that skips writing if the file exists, or put a date on it. *(00:59:16)*

- **Q:** Where should intermediate data files live?
    - **A:** Only in your folder on your computer; you should probably be ignoring them so they're not in the repository. *(00:59:40)*

- **Q:** Name the two example model scripts the instructor said could run at the same time in two Python terminals.
    - **A:** A GLM file (`glm.py`) and a tree file (`tree.py`). *(01:00:32)*

## 16. One script per figure or table, and choosing file formats

*01:01:24–01:05:22*

- **Q:** How does the instructor organise the code for a big figure or table?
    - **A:** Each one gets its own script file, and all the code in it generates that one figure or table. *(01:01:24)*

- **Q:** What is the first thing a self-contained figure script must do?
    - **A:** Load the dataset relevant to that figure or table. *(01:01:56)*

- **Q:** Which Python package did the instructor name for making a pretty static table from a clean dataset?
    - **A:** The great tables package. *(01:03:20)*

- **Q:** Which file format has the instructor used when his text contains commas?
    - **A:** A tab-separated file. *(01:03:59)*

- **Q:** What breaks CSV files when the text is user-generated, and which format has the instructor used instead?
    - **A:** New line (return) characters, since each line is supposed to be a new row. He has saved such data as Excel files, because Excel keeps contents in a cell. *(01:05:14)*

- **Q:** What did the instructor warn about CSV parsing?
    - **A:** CSVs are problematic and parsing them is actually very complicated, which is why `read_csv` has about 500 options. *(01:04:45)*

## 17. Configuration files ([42.4 Configuration files](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files))

*01:05:22–01:07:58*

- **Q:** Name the configuration file mentioned in class and the package used to read it.
    - **A:** A `config.yml` file, read with the YAML package. *(01:05:40)*

- **Q:** Which model hyperparameter setting did the instructor use as a configuration file example?
    - **A:** Max iterations set to 50 ("max iter 50"). *(01:06:13)*

- **Q:** State the cue the instructor gave that you should probably have a configuration file.
    - **A:** You find yourself editing a script just to tweak numbers. *(01:06:21)*

- **Q:** Has the instructor seen students use configuration files in recent years?
    - **A:** No, not in the last couple of years; they're available but not required. *(01:06:21)*

- **Q:** What has the instructor himself used configuration files to specify?
    - **A:** The models he wants to fit, such as a tree model and a GLM, each with a shortcut name and its parameters. *(01:07:07)*

## 18. The report should only read saved outputs

*01:07:58–01:11:48*

- **Q:** Which two code-chunk options did the instructor mention for figures in a Quarto document?
    - **A:** The fig caption option for a figure caption, and a label option for a cross-reference label. *(01:08:41)*

- **Q:** When will cross-references be covered?
    - **A:** In the next class. *(01:08:41)*

- **Q:** Which syntaxes did the instructor list for including a saved image in the report?
    - **A:** Regular Markdown syntax, full HTML syntax, or a Quarto syntax. *(01:09:13)*

- **Q:** How long should re-rendering take after fixing a typo, once the code is refactored out?
    - **A:** Only a couple of seconds, since little or no code runs. *(01:09:52)*

- **Q:** List the kinds of code the instructor said are still fine to keep in the report.
    - **A:** Loading a dataset for an inline calculation, and writing great tables code to make a prettier table. *(01:10:58)*

- **Q:** What example did the instructor give of code you don't want in the report?
    - **A:** Refitting the model to get the confusion matrix. *(01:10:58)*

- **Q:** Which other kind of document did the instructor say the same rule applies to?
    - **A:** Presentations: separate large compute from the presentation, or make the compute fast. *(01:11:36)*

## 19. Table packages and updating the README

*01:11:48–01:16:24*

- **Q:** What did the instructor say about the textbook's table package material?
    - **A:** It's wrong now, out of date. *(01:11:58)*

- **Q:** Name the table packages for Python and R mentioned in class.
    - **A:** Python: great tables (great-tables). R: GT, and also kable ("cable"). *(01:14:30)*

- **Q:** Who wrote GT, and what made him number one on Hacker News?
    - **A:** Rich. His essay on the history and philosophy of the table, released with Great Tables for Python. *(01:13:52)*

- **Q:** Which data validation packages did the instructor name, and can you mix them?
    - **A:** Pandera and Pointblank. You can mix and match, as long as all the data checks are covered. *(01:12:30)*

- **Q:** What did the instructor warn happens if your README still only says `uv run quarto render` on the report?
    - **A:** It no longer works: your code will not run, because the code has been pulled out of the report. *(01:13:19)*

- **Q:** List, in order, the example README commands the instructor gave for this week.
    - **A:** `uv run get_data.py`, `uv run clean_data.py`, `uv run analyze_data.py`, then `uv run quarto render` on the report. *(01:14:58)*

- **Q:** What is the easiest way to check that your README instructions are up to date?
    - **A:** Make a fresh clone of the repository, copy and paste the instructions, and run them; the report should still render. *(01:15:24)*

- **Q:** How should the rendered report differ at the end of this week?
    - **A:** It shouldn't: it should be essentially the same report, perhaps prettier, because you are only refactoring. *(01:15:42)*

---

- prompt: prompt-recall-1-remember.md @ 65eb21c
- prompt-hash: e448f8420cdb
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ 899ee1ffe22b, links and section references removed, diagrams removed
