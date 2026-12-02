# Non-interactive Python scripts with `click`: review questions, tier 3 — Apply

Date: 2026-12-01

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Creating the environment with `uv`

*00:06:45–00:09:57*

- **Q:** You clone `2026-12-01-scripts`, which holds only `README.md`, `LICENSE` and `.gitignore`. You run `uv init --bare` and then `ls`. Predict what you see, and say what still doesn't exist.
    - **A:** `ls` lists `LICENSE`, `pyproject.toml` and `README.md`. `--bare` creates fewer things, here only `pyproject.toml`. There is no `.venv` and no `uv.lock` yet. *(00:07:28)*

- **Q:** You add `click` by typing it into the `dependencies` list of `pyproject.toml`, with no version. Which version of `click` will be installed, and what should you have done instead?
    - **A:** You get whatever version is latest at the moment you install. You could and should set the actual version of the package in the file. *(00:08:08)*

- **Q:** Your project has a `pyproject.toml` but no `.venv` folder. You run `uv add click`. Predict what it writes into `pyproject.toml`, and what else it does.
    - **A:** It looks up the current version and writes `click>=8.5.1` into `pyproject.toml`. It also prints `Creating virtual environment at: .venv` and installs `click==8.5.1`, all in one go. Because steps can happen in different orders like this, pick one order and use it consistently. *(00:09:13)*

- **Q:** You want `uv add` to record exact pins (`==`) rather than minimums (`>=`). Where do you change this?
    - **A:** Set uv's explicit-version option in its tool table in `pyproject.toml` (the bracketed sections are called tables). With that set, `uv add click` writes `==` instead of `>=`. *(00:09:02)*

- **Q:** A teammate wants to build the project's environment from scratch after cloning. Which command goes in your README, and which file will appear afterwards?
    - **A:** `uv sync`. It makes sure everything is installed and loaded properly. It also creates `uv.lock`, which `ls` then shows next to `pyproject.toml`. *(00:09:39)*

## 2. Checking the active environment, and writing `sum.py`

*00:09:57–00:12:05*

- **Q:** You open a fresh repository with `positron .` and start running Python code. The interpreter path Positron shows does not point at the project's environment. What goes wrong, and what do you do?
    - **A:** Your Python code doesn't run in the environment you think it does, so packages such as `click` may be missing or be the wrong version. Opening Positron doesn't turn the environment on by default. Visually check the path, and load the project's environment before running anything. *(00:10:24)*

- **Q:** In the terminal, you want to run `sum.py` and be sure it uses the project's environment. How do you start the command?
    - **A:** Begin every Python command with `uv`, as in `uv run sum.py`. That way the command always runs in the project's environment, whatever else is active in the shell. *(00:10:41)*

- **Q:** Your group's project is in R instead of Python. What activates the environment when you run R code, and what must you still check?
    - **A:** R picks up the `.Rprofile` file and activates the environment by itself. Every language has its own virtual-environment system. Whichever one you use, check that the environment you created is the one that actually gets loaded. *(00:10:58)*

## 3. REPL versus scripts ([42.1 Read-eval-print-loop (REPL) framework versus scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#read-eval-print-loop-repl-framework-i.e.-interactive-mode-versus-scripts))

*00:14:55–00:19:26*

- **Q:** `sum.py` ends with the line `sum(1, 10)`. You run `uv run sum.py` in the terminal. Predict the output, and say how to fix it.
    - **A:** Nothing appears. A script running top to bottom only shows what it explicitly prints. Wrap the call as `print(sum(1, 10))` and the same command prints `11`. *(00:18:44)*

- **Q:** You select `sum(1, 2)` in `sum.py` and send it to the Python console with Cmd+Enter. Predict what you see, and why it differs from running the file with `uv run`.
    - **A:** The console shows `3`. In the read-eval-print loop the interpreter prints the value of each expression you send. When the file runs as a script, nothing is shown unless you call `print`. *(00:17:58)*

- **Q:** Your project has a block of code that downloads a Kaggle dataset into the raw folder and unzips it. Another group with its own Kaggle project wants the same thing. What do you do?
    - **A:** Turn the block into a function that takes the steps as inputs, then give it to them. As long as they have their API key, they can download into their raw folder the same way. Making the function gradually more general is what makes it reusable. *(00:17:06)*

## 4. Where scripts meet this week's data validation

*00:19:26–00:21:51*

- **Q:** You write two checks on your raw dataset, one for the number of rows and one for the column names, in two separate scripts. Should each script load the raw data again?
    - **A:** Yes, that's fine. You can load the same dataset in several different scripts. Each check script loads what it needs to check. *(00:21:17)*

- **Q:** One of your checks belongs right after loading the data, and another belongs just before model fitting. How do you arrange them so each runs at the right point?
    - **A:** Put them in separate scripts. Each one is then its own entry point, so you can run it at its point in the pipeline, in any order you choose, or in parallel. Checks happen at almost every stage of an analysis, not all at once. *(00:20:35)*

- **Q:** Your group is splitting ten data checks among several people. How do you set up the files so you don't collide over who is responsible for what?
    - **A:** Give each check its own file. Different people can then work on different checks at the same time without editing the same file. *(00:20:46)*

## 5. Anatomy of a Python script ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:23:23–00:27:26*

- **Q:** You are laying out a new script with the comment headers `# command line arguments`, `# docs`, `# custom functions` and `# libraries`. Put them in order.
    - **A:** `# docs`, then `# libraries`, then `# custom functions`, then `# command line arguments`. The file starts with general documentation and then the imports. Where custom functions go doesn't matter too much; the instructor likes them near the top. *(00:23:34)*

- **Q:** Your script imports one of your own project modules, `pandas`, and the built-in `json`. Put the imports in PEP 8 order.
    - **A:** `json` first (it comes with Python), then `pandas` (it has to be installed), then your own module last. Following the order lets a reader see at a glance what needs installing and what exists only in this project. *(00:23:39)*

- **Q:** Your script imports both `pandas` and `polars`, but only `pandas` is ever used. What will happen when a teammate reads it, and what should you do?
    - **A:** They will start looking for where, and why, you use `polars`, and wonder whether they're misreading the code when they can't find it. Delete the unused import. Keeping imports to the minimum helps other people read your code. *(00:24:43)*

- **Q:** Positron underlines `import json` with a squiggle, and the Problems pane says it is "imported but unused". What does this mean, and what do you do?
    - **A:** The IDE's static analysis checked whether the imported name is used anywhere in the file and found no use. Treat the squiggle as a cue to delete the import. *(00:26:12)*

## 6. The `if __name__ == "__main__":` guard ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:29:17–00:35:44*

- **Q:** `sum.py` ends with an unguarded `print(sum(1, 10))`. You create `test.py` containing only `import sum` and run it. Predict the output, and say how to fix it.
    - **A:** `11` is printed just because you imported the module, as odd as `import pandas as pd` suddenly doing work. Move the call into `def main():` and call `main()` only under `if __name__ == "__main__":`. *(00:30:37)*

- **Q:** `sum.py` now has the guard. In `test.py`, `import sum` prints nothing. How do you still run the script's main code from `test.py`?
    - **A:** Call `sum.main()` explicitly. Importing the module gives you access to all its functions, including `main`. The guard only stops `main` from running automatically on import. *(00:35:07)*

- **Q:** With the guard in place, you run `uv run sum.py`. Does `main()` run?
    - **A:** Yes. Running the file directly from top to bottom is the case the guard lets through. That's how one file can be both an importable set of functions and a script that runs your analysis. *(00:31:46)*

- **Q:** You fix a bug in `sum.py` and run `import sum` again in the same Positron session. Even a new `print("hello")` doesn't show. What's wrong, and what's the fix?
    - **A:** Once Python has imported a module in a session, importing it again does not load your edits, so your fix seems not to work. Click the restart button to turn Python off and on, then import again. A built-in module can force a reimport, but it leaves temporary code in your script, so restarting is easier. *(00:34:39)*

## 7. `click` and Python decorators ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:35:44–00:41:52*

- **Q:** You want `sum.py` to take its two numbers from the command line. Should you decorate `sum` or `main`?
    - **A:** Decorate `main`. `main` is the function called when the file runs from the terminal, so it receives the inputs instead of hardcoded values. `sum` stays a plain function that anyone can import and use. *(00:37:57)*

- **Q:** Rewrite `@click.command()` above `def main` without the `@` symbol.
    - **A:** Define `main` as usual, then write `new_main = click.command()(main)`. A decorator is an ordinary function that takes a function as input and returns a modified version of it. *(00:39:46)*

- **Q:** You see `@click.command()` stacked above two `@click.option(...)` lines and `def main`. In what order do you read these layers?
    - **A:** Top to bottom: the top decorator is the outermost layer, and you work inwards towards the function. Like R's pipe, this saves you from reading nested calls from the inside out. *(00:41:12)*

## 8. Positional arguments with `@click.argument` ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:41:52–00:45:19*

- **Q:** `main` contains `print(sum(num1, num2))`, but nothing defines `num1` or `num2`. You run `uv run sum.py 1 10`. Predict the result, and say what is missing.
    - **A:** It fails with `NameError: name 'num1' is not defined`, with or without the `1 10`. Nothing passes command-line values into `main` yet. Add `click` decorators declaring `num1` and `num2`. *(00:36:14)*

- **Q:** Complete the decorators so that `main` takes two integers from the command line, in order.
    - **A:** `@click.command()`, then `@click.argument('num1', type=int)` and `@click.argument('num2', type=int)`, directly above `def main(num1, num2):`. Each argument maps a user input to an internal variable name. `type=int` tells click to expect an integer. *(00:42:27)*

- **Q:** The `@click.argument` decorators are in place, but the function is still `def main():`. You run `uv run sum.py 1 10`. Predict the error, and give the fix.
    - **A:** It fails with `TypeError: main() got an unexpected keyword argument 'num1'`. click tries to pass the values into `main`, but the function takes no parameters. Change it to `def main(num1, num2):` and the command prints `11`. *(00:43:39)*

- **Q:** `num1` and `num2` are declared with `@click.argument`, in that order. You run `uv run sum.py 1 10`. Which value goes to which variable?
    - **A:** `num1` is `1` and `num2` is `10`, so it prints `11`. Positional arguments are assigned in order, like taking items `[0]` and `[1]` of the command-line arguments. *(00:42:57)*

- **Q:** You are writing your project's data-cleaning script. What should it take as a command-line input, and does your download script need one?
    - **A:** The cleaning script takes the path to the raw data file and works on that file. A download script whose URL is fixed can take no input, and that's fine. *(00:44:15)*

- **Q:** Your cleaning code is fifty lines long. Do you have to split it into many small functions for this week's scripts?
    - **A:** No. In this class one function can hold all the cleaning code; just make each block one function. You're writing processing code, not a package. *(00:44:43)*

## 9. Named options and multi-line commands ([44.3 Positional arguments vs options in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python))

*00:45:19–00:50:26*

- **Q:** Change `@click.argument('num1', type=int)` so that `num1` becomes a named option.
    - **A:** Write `@click.option('--num1', type=int)`: swap `argument` for `option` and add `--` to the name. Everything else stays the same, including `def main(num1, num2):`. *(00:47:38)*

- **Q:** `sum.py` now uses `@click.option('--num1', ...)` and `@click.option('--num2', ...)`. You run the old command `uv run sum.py 1 10`. Predict the result, and give the command that works.
    - **A:** It fails with `Usage: sum.py [OPTIONS]` and `Error: Got unexpected extra arguments (1 10)`. Options must be named on the command line: `uv run sum.py --num1=1 --num2=10` prints `11`. *(00:47:54)*

- **Q:** Your script needs a path to read data from and a path to save results to. Should you make them positional arguments or options?
    - **A:** Use options such as `--input=...` and `--output=...`. The labels show a teammate, or you a day later, what each value means. Named commands can also be pasted straight into the README. *(00:46:35)*

- **Q:** A `uv run sum.py` command with long paths is hard to read on one line of your README. How do you put each option on its own line?
    - **A:** End each line except the last with a backslash: `uv run sum.py \`, then `--num1=1 \`, then `--num2=10`. Bash normally runs a command at each newline. A trailing `\` tells it the command continues on the next line. *(00:49:10)*

- **Q:** You mistype the command as `uv run sum.py \--num1=1 --num2=10`, all on one line. Predict what happens.
    - **A:** It still prints `11`. A backslash only continues a command when it ends a line, so this one doesn't split the command. Put the `\` at the end of each line to get the multi-line layout. *(00:48:37)*

## 10. How to split up the data validation checks

*00:51:31–00:55:09*

- **Q:** Your data has duplicates, which cleaning drops, and all your checks, including the no-duplicates check, are in one validation script. When must that script run? How would separate files change this?
    - **A:** It has to run at the very end, after the duplicates are dropped and all the cleaning and filtering is done. With each check in its own file, you can run the duplicates check right after cleaning. Splitting gives you control over when each check runs. *(00:52:46)*

- **Q:** Your analysis takes a day to run, and someone may have loaded the small toy example dataset by mistake. Where do you put the check on rows and columns?
    - **A:** Right after the loading step. A check placed right after the step it checks fails quickly. Otherwise you wait for the whole analysis to finish before learning the data was wrong. *(00:53:59)*

- **Q:** Your group finds one file per check too many, but one file for everything too hard to share. What middle ground works?
    - **A:** Two scripts: one with the checks before data cleaning and one with the checks after. One file is easiest, but several people writing functions in it is hard. One file per check, each owned by one person, splits the work most cleanly. *(00:54:27)*

## 11. Saving intermediate objects ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*00:55:09–01:01:24*

- **Q:** Your scikit-learn model takes an hour to fit, and you notice a typo in a figure made from it. How should your scripts be set up so fixing the typo doesn't mean refitting?
    - **A:** The fitting script saves the model with `pickle` or `joblib` (the one scikit-learn's documentation shows). The figure script then loads the saved model. You don't want to wait an hour just to fix a typo. *(00:56:13)*

- **Q:** Your group's project is in R, and a fitted model needs to be used in a later script. How do you save and reload it?
    - **A:** Write it to an `.RDS` file with `saveRDS`, and read it back with `readRDS` in the later script. `.RDS` is R's own format for saving objects. *(01:00:58)*

- **Q:** Put these steps in order for a project whose model needs cleaned data: fit the model, read the raw CSV, write the clean CSV, clean the data, read the clean CSV.
    - **A:** Read the raw CSV, clean it, write the clean CSV, then (in the next step) read the clean CSV back in and fit the model. Saving after each big step means you never wait to re-clean the data just to redo a train/test split. *(00:56:47)*

- **Q:** You clean the data in Python but want to make the plot with ggplot2 in R. What format do you save the clean data in?
    - **A:** One both languages can read: CSV, or parquet, which works across languages; a database file also works. A pickle file is meant for Python, so it's the wrong choice here. *(00:58:18)*

- **Q:** Rerunning your cleaning script replaces its output file, and you'd rather keep the old one. What can you do?
    - **A:** Add an `if` check so the script doesn't overwrite the file when it already exists. Or put a date in the filename. *(00:59:16)*

- **Q:** One of your scripts writes five intermediate datasets. What should happen to them in Git?
    - **A:** Ignore them, so they stay only in your folder on your computer and not in the repository. Writing many intermediate files is fine: it keeps scripts small and lets them run in parallel. *(00:59:40)*

- **Q:** You want to fit a GLM and tree-based models at the same time. How do you arrange the code?
    - **A:** Put each in its own script, for example `glm.py` and `tree.py`. Each reads the saved dataset it needs, and you run them in two terminals at once. *(01:00:32)*

## 12. One script per figure or table, and choosing file formats ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:01:24–01:05:22*

- **Q:** You are writing a self-contained script that makes one of the report's figures. What must it do first?
    - **A:** Load the saved dataset needed for that figure. Everything the figure needs lives in that one file, so it never depends on running the rest of the analysis. *(01:01:56)*

- **Q:** A figure's font is too small, and the data hasn't changed. What do you edit and rerun?
    - **A:** Only that figure's script: fix the font size and regenerate the figure. You don't have to run the rest of the analysis, as long as the data hasn't changed. *(01:02:41)*

- **Q:** A teammate has to make a table follow a brand guideline, using hundreds of lines of `great_tables` theming code. How do you keep this from getting in everyone else's way?
    - **A:** Give that table its own script that reads in the clean dataset. Your teammate works only in that file, and the rest of the code isn't affected. *(01:03:14)*

- **Q:** Your text data contains commas, and you're worried they'll be read as extra fields when you save to CSV. What format do you use?
    - **A:** A tab-separated file, so commas in the text aren't mistaken for field separators. *(01:03:59)*

- **Q:** You save user-written comments to a CSV, and reading it back gives errors and extra rows. What caused this, and what's a workaround?
    - **A:** Some comments contain newline characters. A CSV treats each line as a new row, so these break the file. Save to an Excel file instead (even if you never open Excel): it keeps each value inside its cell. *(01:04:45)*

## 13. Configuration files ([42.4 Configuration files](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files))

*01:05:22–01:07:58*

- **Q:** You keep opening your model script just to change the maximum number of iterations, for example to 50. What change to your setup does this suggest?
    - **A:** Move such settings into a configuration file, for example `config.yml` with a max-iterations entry of 50. Editing a script just to tweak numbers is the cue for this. A config file makes values easy to change and makes it easy for others to see what's set. *(01:06:21)*

- **Q:** You're handing a project that fits five models over to someone else. How can you show them which models are fitted, with which parameters, without making them read the fitting code?
    - **A:** List the models in a configuration file: a short name for each (such as a tree model and a GLM) with its parameters. Your code reads the file and handles the rest. The config file is much friendlier to read than thousands of lines of fitting code. *(01:07:07)*

- **Q:** Your script needs the settings stored in `config.yml`. How does it get them?
    - **A:** Read the file with a YAML package and access its different parts in the code. In Python, the textbook section uses `yaml.safe_load()` to read the file into a dictionary. *(01:05:40)*

## 14. The report should only read saved outputs ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:07:58–01:11:48*

- **Q:** You fix a one-word typo in your refactored report and re-render. How long should this take, and why?
    - **A:** A few seconds. Very little code should run, because the report only reads in figures and tables the scripts already saved. If the analysis took an hour, you wouldn't want to wait an hour for a typo. *(01:09:52)*

- **Q:** Your report shows a confusion matrix. Should the report refit the model to produce it?
    - **A:** No. If fitting takes an hour, save that compute somewhere and have the report load just the results it needs. Refitting a model belongs outside the report. *(01:11:18)*

- **Q:** A sentence in your report needs an inline value computed from the data. Is it acceptable to load a dataset in the report?
    - **A:** Yes, loading a dataset for an inline calculation is fine. Keep the amount of data processing in the report as small as you can. *(01:10:36)*

- **Q:** Your script has saved a figure as an image, and the report needs to show it. How does the report include it?
    - **A:** Read the image in with regular Markdown image syntax, HTML syntax, or Quarto's image syntax. The code that made the image stays outside the report. *(01:09:13)*

- **Q:** You want your table to look polished. Can you write the `great_tables` code in the report instead of saving a PNG of the table?
    - **A:** Yes. Making a prettier table in the report is fine. What you avoid in the report is expensive work such as refitting a model. *(01:10:58)*

- **Q:** Your presentation slides include a computation that takes a long time. What do you do?
    - **A:** Separate the compute from the presentation, the same way you do for the report. Alternatively, make sure the computation in the slides runs fast. *(01:11:36)*

## 15. Table packages and updating the README

*01:11:48–01:16:24*

- **Q:** After the refactor, your README still says only to run `uv run quarto render` on the report. A teammate follows it on a fresh checkout. Predict the result.
    - **A:** The render fails. The code that produced the report's figures and tables has been pulled out into scripts, so nothing creates those files. The README has to be updated along with the code. *(01:13:19)*

- **Q:** Put your README run instructions in order: render the report, clean the data, get the data, analyze the data.
    - **A:** `uv run` the get-data script, then the clean-data script, then the analyze-data script, then `uv run quarto render` on the report. The report renders last because it reads what the scripts saved. *(01:15:10)*

- **Q:** How do you check that your README's run instructions actually work?
    - **A:** Make a fresh clone of the repository, then copy, paste and run each command from the README. The report should still render. *(01:15:24)*

- **Q:** You want to turn a data frame into a polished static table. Which package do you use in a Python project, and which in an R project?
    - **A:** In Python, Great Tables (installed as `great-tables`). In R, `gt` or `kable`. *(01:14:30)*

- **Q:** You've finished this week's refactor and rendered the report. How should it compare with last week's?
    - **A:** It should be essentially the same report, perhaps a little prettier. You only moved code into smaller pieces, so the output shouldn't change. If it does, something went wrong in the refactor. *(01:16:12)*

---

- prompt: prompt-recall-3-apply.md @ 65eb21c
- prompt-hash: 49276171f719
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ 899ee1ffe22b, links and section references removed, diagrams removed
