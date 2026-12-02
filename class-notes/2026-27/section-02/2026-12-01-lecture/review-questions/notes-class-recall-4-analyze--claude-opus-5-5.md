# Non-interactive Python scripts with `click`: review questions, tier 4 — Analyze

Date: 2026-12-01

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Review: creating the environment with `uv`

*00:06:45–00:09:57*

- **Q:** Break down how the `2026-12-01-scripts` environment was built with `uv init --bare`, `uv add click` and `uv sync`. What did each command contribute, according to its output and the `ls` listings?
    - **A:** `uv init --bare` added only `pyproject.toml`. The `ls` that followed showed `LICENSE`, `pyproject.toml` and `README.md`, and the other two files came from the GitHub repository. `uv add click` wrote `click` into the dependencies with its current version (`click>=8.5.1`). Its output also showed `Creating virtual environment at: .venv` and `+ click==8.5.1`, so it built the environment and installed the package in one go. `uv sync` checked that everything was installed, and the next `ls` showed `uv.lock`, which Daniel said it creates. `uv sync` is the command to document in the README for starting from scratch. *(00:09:42)*

- **Q:** Distinguish three ways of adding `click` to `pyproject.toml`: typing it in by hand without a version, running `uv add click`, and running `uv add click` with the explicit-version setting in the `[tool.uv]` table. What version requirement does each one record?
    - **A:** Typing `click` by hand with no version is a shortcut. You get whatever version is latest at the moment you run the code, and Daniel said you could and should set the actual version. `uv add click` edits the file for you and looks up the current version, so it wrote `click>=8.5.1`. With the `[tool.uv]` table set to use explicit versions, it would have written `==` instead of `>=`. All three do essentially the same thing, with small differences in how tightly the version is pinned. *(00:09:02)*

## 2. Checking the active environment, and writing `sum.py`

*00:09:57–00:12:05*

- **Q:** Separate the three places Daniel made sure the project's environment was the one in use: Positron, the terminal, and an R project. What does each rely on, and what goes wrong if you skip it?
    - **A:** In Positron, opening the fresh repository did not turn any interpreter on. You check by eye that the interpreter path points at the project's environment. If it doesn't, your Python code is not running in the environment you think it is. In the terminal, every Python command starts with `uv` (`uv run ...`), so the project environment is always used. In R, the `.Rprofile` file activates the environment automatically when R starts. Every language has some virtual-environment system, each slightly different. Whichever you use, make sure the environment you created is the one that gets loaded. *(00:11:19)*

## 3. REPL versus scripts ([42.1 Read-eval-print-loop (REPL) framework versus scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#read-eval-print-loop-repl-framework-i.e.-interactive-mode-versus-scripts))

*00:14:55–00:19:26*

- **Q:** Distinguish what happened when `sum` was called in the REPL from what happened when `sum.py` was run with `uv run sum.py`. Point out the change that made the terminal show `11`.
    - **A:** In the REPL, Daniel sent code to the Python interpreter with a keyboard shortcut. `sum(1, 2)` came back as `3`, because the interpreter answers each line as it receives it. `uv run sum.py` instead runs the whole file top to bottom, the same way `uv run quarto render` runs a report. The first run printed nothing, because a script shows only what it explicitly prints. Once the call was wrapped in `print()`, the next run printed `11` for `sum(1, 10)`. *(00:18:44)*

## 4. Where scripts meet this week's data validation

*00:19:26–00:21:51*

- **Q:** Break down where data checks fall in an analysis, and relate each part to what separate check scripts make possible.
    - **A:** Checks don't all happen at the beginning, or all after cleaning, or all around model fitting. There are checks at almost every step of an analysis. Separate scripts give each check its own entry point, so you can run them in parallel, in sequence, or in whatever order you choose. Teammates can each own different checks without colliding over who is responsible for what. Each script can load the same raw dataset again: one can count the rows while another checks that the columns match a list. *(00:20:35)*

## 5. Anatomy of a Python script ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:23:23–00:27:26*

- **Q:** Break down the comment skeleton at the top of `sum.py` and the PEP 8 order of imports within it. What can a reader deduce from a file that follows these conventions?
    - **A:** `sum.py` is laid out under the headers `# docs`, `# libraries`, `# custom functions` and `# command line arguments`. General documentation comes first, then imports, then your own functions, then the command-line handling. Daniel said the exact order of these parts doesn't matter much, and he likes his functions at the very top. Within the imports, PEP 8 puts modules built into Python first, then packages you installed, then your own project modules. A reader can then see at a glance which packages need no install, which do, and which exist only in this project. *(00:24:05)*

- **Q:** Examine the `import json` that Daniel added to show the linter. Relate the warning it triggered to the confusion an unused import causes for a human reader.
    - **A:** The IDE's static analysis flagged `json` as "imported but unused", and warnings like this are why VS Code's Problems pane fills up. The tool checks things like whether `pd.` appears anywhere after `import pandas as pd`. A human reader goes through a similar process. If `polars` is imported but only `pandas` is used, the reader expects a reason for `polars`, can't find one, and starts to wonder whether they are misreading the code. The squiggly line is your cue to delete the import and keep the import list minimal. *(00:26:30)*

## 6. The `if __name__ == "__main__":` guard ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:29:17–00:35:44*

- **Q:** Examine `test.py`, which contains only `import sum`, before and after the guard was added to `sum.py`. What ran in each case, and what stayed available?
    - **A:** Before the guard, `import sum` executed the whole file, including the printed call, so `11` appeared just from importing. Daniel compared that to `import pandas as pd` suddenly doing work. After the call moved into `main()` under `if __name__ == "__main__":`, importing no longer printed `11`. The functions were still available, and `sum.main()` could still be called on purpose. `uv run sum.py` runs the file directly, so the guarded code does run there. The result is one dual-purpose file: functions to import, and an analysis that runs when the file is called directly. *(00:35:07)*

- **Q:** Break down the loop of editing `sum.py`, re-importing it and testing it within one Python session. Point out the step where Daniel's warning bites and what it affects after that.
    - **A:** Once a module has been imported in a Python session, importing it again does not pick up your edits. Your bug fix appears not to work, and even a new `print` statement you just added won't show. Every test after that point runs the old code. The fix is Positron's or VS Code's restart button, which turns Python off and back on so the next import loads the new version. Python has a built-in module that forces a reimport, but it puts temporary code into your script, so Daniel advised just restarting. He warned you will run into this a lot in DSCI 524. *(00:34:39)*

## 7. `click` and Python decorators ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:35:44–41:52*

- **Q:** Break down what `@click.command()` does to `def main` in `sum.py`: what goes into the decorator, what comes out, and why `main` gets decorated rather than `sum`.
    - **A:** A decorator is an ordinary Python function (technically a callable) that takes a function as input and returns a modified version of it. Daniel said the `@` line could be rewritten as assigning a new main equal to `click.command` applied to `main`. Here the modification lets `main` receive command-line values, and someone else has already written that parsing for you. `main` is decorated because it is the function that runs when the file is called from the terminal. `sum` stays a plain function that anyone importing the file can reuse. Stacked decorators read from top (outermost) to bottom, so you don't read inside out, much like R's pipe. *(00:39:46)*

## 8. Positional arguments with `@click.argument` ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:41:52–00:45:19*

- **Q:** Break down the run of failures on the way to `uv run sum.py 1 10` printing `11`: the `NameError`, then the `TypeError`. What piece was missing at each stage?
    - **A:** First, `main` called `print(sum(num1, num2))` with nothing defining `num1`. That gave `NameError: name 'num1' is not defined`, even when `1 10` was typed on the command line, because nothing read those values. Daniel then added `@click.argument('num1', type=int)` and `@click.argument('num2', type=int)`, which map the first and second inputs to those names. Because `main` still took no parameters, `click` could not pass the values in: `TypeError: main() got an unexpected keyword argument 'num1'`. Once the definition became `def main(num1, num2):`, the call printed `11`. Three pieces have to line up: the decorators declare the names, the function signature accepts them, and the command line supplies the values in order. *(00:43:39)*

## 9. Named options and multi-line commands ([44.3 Positional arguments vs options in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python))

*00:45:19–00:50:26*

- **Q:** Set `@click.argument` and `@click.option` side by side in `sum.py`. Compare the decorator line, the command that calls the script, what happens to the old call after switching, and how each reads in a README.
    - **A:** `@click.argument('num1', type=int)` takes values by position: `uv run sum.py 1 10`. `@click.option('--num1', type=int)` adds a `--` name, and everything else stays the same. The call becomes `uv run sum.py --num1=1 --num2=10`, which printed `11`. After the switch, the old positional call failed with `Usage: sum.py [OPTIONS]` and `Error: Got unexpected extra arguments (1 10)`. Options work like Python keyword arguments: labels such as input and output paths tell a teammate, or you a day later, what each value means. Commands with options are easy to paste into a README, which is why Daniel prefers them. *(00:47:54)*

- **Q:** Break down the three-line `uv run sum.py \` command from the terminal. What does Bash do at each line ending, and what did the earlier one-line attempt containing `\--num1=1` show?
    - **A:** Normally Bash treats a newline the way a REPL does: the command is finished, so run it. A trailing backslash tells Bash that the command continues on the next line. That let `--num1=1` and `--num2=10` each sit on their own line and still print `11` as one command. The earlier attempt, `uv run sum.py \--num1=1 --num2=10`, had the backslash in the middle of a single line, so it split nothing and also printed `11`. One parameter per line keeps long folder paths readable in a README or a long `docker run` command. Python has no equivalent. *(00:49:10)*

## 10. How to split up the data validation checks

*00:51:31–00:55:09*

- **Q:** Set one all-in-one validation script against one file per check. Compare when each lets a check run, what happens when a check fails in a long analysis, and how each works for a group.
    - **A:** With every check in one script, the whole script runs at the end: duplicates dropped, data filtered, the entire analysis done, and only then the checks. With each check in its own file, you can clean the data and immediately run the check that belongs after cleaning. If an analysis takes a day, such as a neural net, separate checks fail fast. You don't discover at the end that duplicates weren't dropped, or that the toy example dataset was loaded. One file is probably easier, but harder to collaborate on. Two files, one before cleaning and one after, sit in the middle. One file per check per person splits the work cleanly. *(00:53:59)*

## 11. Saving intermediate objects ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*00:55:09–01:01:24*

- **Q:** Break down the chain Daniel expected in the project: read the raw CSV, clean it, save the clean CSV, read it back before the model fit, and save the model. What does each saved file spare you, and what happens to those files when a script is rerun?
    - **A:** Saving the clean CSV means a later step, such as redoing a train/test split, doesn't have to wait 20 minutes to re-clean the data. Saving the fitted model with `pickle` or `joblib` means a model that took an hour isn't refit just to fix a typo in a figure. The files go into the milestone 1 folder structure: `data/raw` (or original), final, and an intermediate folder if needed. Rerunning a script rewrites its output. If that is a problem, use an `if` statement that skips writing when the file exists, or put a date in the name. Intermediate files should usually be ignored by Git, so they stay on your computer and out of the repository. *(00:59:40)*

- **Q:** Distinguish the formats Daniel named for saving work between steps: CSV, pickle, parquet, `joblib` and R's RDS. What kind of object does each hold, and which languages can read it?
    - **A:** CSV is the most flexible format for a table. Python can read and write pickle files a bit faster. Parquet also stores tabular data and works across languages, which is how Daniel saves clean data and loads it in R to plot with ggplot2. For model objects, a scikit-learn model is saved with `pickle` or `joblib`, the one documented by scikit-learn. R uses RDS files with `saveRDS` and `readRDS`. Pickle and RDS are each specific to their own language. *(01:00:58)*

## 12. One script per figure or table, and choosing file formats ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:01:24–01:05:22*

- **Q:** Break down a self-contained script for one figure: what it does first, what it produces, and which changes can be made inside it without touching the rest of the analysis.
    - **A:** The script first loads the saved data relevant to that one figure or table. All the code in it then builds that single artifact. A font size that is too small, or a title that must change after new findings, is fixed in that one file without rerunning the analysis, as long as the data hasn't changed. A teammate can polish the figure to a colour or brand guideline, or write hundreds of lines of table theming, without affecting any other code. *(01:02:41)*

- **Q:** Distinguish the two ways Daniel described text data breaking a CSV file, and relate each to the format he switched to.
    - **A:** Commas inside text can be read as separators between items, so Daniel has written such data to tab-separated files instead. User-generated text can contain newline characters. Because each line of a CSV is supposed to be a new row, a return character splits one observation across lines and causes read problems. For that case, Daniel has saved to Excel files he never meant to open in Excel, because Excel keeps contents inside a cell. CSV parsing is hard, which is why `read_csv` has so many options, so choose the format to suit the data. *(01:04:45)*

## 13. Configuration files ([42.4 Configuration files](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files))

*01:05:22–01:07:58*

- **Q:** Separate what lived in the configuration file from what lived in the code in Daniel's model-fitting example, and relate each part to who reads it.
    - **A:** The configuration file listed the models to fit, each under a shortcut name: a tree model with its parameters and a GLM with its parameters. The Python code read those settings with a YAML package and handled the actual fitting. A colleague can read the human-friendly configuration file to see every model and parameter, instead of thousands of lines of fitting code. The cue that you need one is editing a script just to tweak numbers, such as setting max iterations to 50. *(01:07:37)*

## 14. The report should only read saved outputs ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:07:58–01:11:48*

- **Q:** Separate what may stay in the Quarto report after the refactor from what must move out into scripts, and relate the split to how long a re-render takes.
    - **A:** The scripts save every figure and table, and the report reads them back with Markdown, HTML or Quarto image syntax. Loading a dataset for an inline calculation can stay. So can writing table-prettifying code such as `great_tables` directly in the report. Heavy data processing, such as refitting a model to get a confusion matrix, must not stay. Because little or no code runs, fixing a typo re-renders in seconds instead of waiting the hour the analysis might take. *(01:11:18)*

## 15. Table packages and updating the README

*01:11:48–01:16:24*

- **Q:** Break down the README run instructions before and after this week's refactor. Point out why the old single command fails afterwards and how to check the new sequence.
    - **A:** Before, one command was enough: `uv run quarto render` on the report `.qmd`. After the code moves out, `uv run quarto render` on its own will fail, because the figures and tables it reads are now made by the scripts. The instructions become a sequence: `uv run` on a get-data script, then a clean-data script, then an analyze-data script, and finally `uv run quarto render`. To check them, make a fresh clone of the repository, copy and paste the README commands, and confirm the report still renders. The rendered report should be essentially the same as before, because you are only refactoring. *(01:15:24)*

---

- prompt: prompt-recall-4-analyze.md @ 65eb21c
- prompt-hash: 7dde50dd5ebf
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ 899ee1ffe22b, links and section references removed
