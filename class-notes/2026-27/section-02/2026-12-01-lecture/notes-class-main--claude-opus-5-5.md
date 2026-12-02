# Non-Interactive Python Scripts with `click`

Date: 2026-12-01

Instructor: Daniel Chen

Demo repository: [2026-12-01-scripts](https://github.com/chendaniely/2026-12-01-scripts)

## Summary

This session started with a short warm-up that also served as review. Students made a new repository, set up a `uv` virtual environment with the `click` package, and wrote a tiny Python module, `sum.py`, with one `sum` function. Daniel used the warm-up to review `uv init --bare`, `uv add`, `uv sync` and `uv.lock`, and to stress checking that Positron is using the project's environment. He then explained this week's project work. The code currently inside one large Quarto report gets pulled out into separate scripts. The report shrinks to text plus the figures and tables those scripts save. Each group also writes ten data validation checks.

Most of the session built `sum.py` into a proper command-line script. Daniel covered the conventional layout of a Python script, including the PEP 8 order for imports and why unused imports confuse readers. He explained the `if __name__ == "__main__":` guard, which lets a file be imported for its functions without running its analysis. He then introduced `click`. Decorators such as `@click.command()`, `@click.argument()` and `@click.option()` turn command-line input into arguments of `main`. The live demo hit several errors along the way: `NameError`, `TypeError`, and "unexpected extra arguments". Each one showed how arguments and options must line up with the function signature. Daniel also showed how a backslash splits a long command over several lines in a README.

After the break, Daniel answered questions on refactoring and on how many files the data checks should use. He then explained why scripts should save intermediate artifacts: cleaned CSVs, pickled or `joblib` models, R `.RDS` files, figures and tables. Saving them means an expensive step never has to be rerun just to fix a typo. He covered file-format tradeoffs (CSV pitfalls, parquet, Excel for messy text), YAML configuration files, and the rule that the Quarto report should mostly just read saved outputs. He closed with table packages (`great_tables`, `gt`) and a reminder: the README's run instructions must now list every script in order. The rendered report should come out the same as before.

## Key takeaways

- A script runs top to bottom from the command line (`uv run sum.py ...`), and output appears only if you explicitly `print` it.
- The `if __name__ == "__main__":` guard lets a file be imported for its functions without running its analysis code.
- A `click` decorator is a function that takes a function and returns a modified one. `@click.command()` plus `@click.argument`/`@click.option` pass command-line values into `main`, whose signature must accept them.
- Positional arguments (`uv run sum.py 1 10`) and named options (`uv run sum.py --num1=1 --num2=10`) are not interchangeable. Options are more self-documenting, especially in a README.
- After any expensive milestone step, save its output (CSV, parquet, pickle/`joblib`, `.RDS`, PNG) so later steps, and the report, only read results.
- In a Python session, re-importing an edited module does not pick up changes, so restart the interpreter.
- This week the report should render identically, but the README must now list every script command in order. Test it from a fresh clone.

## Knowledge Points

### 1. Warm-up: a new repository with `click` and `sum.py`

*00:02:30–00:06:45*

- **The task**: Students had a few minutes to create a repository called `2026-12-01-scripts`. In it they created a Python virtual environment with the `click` package installed, and wrote a file `sum.py` containing a simple `sum` function.
- **Purpose**: The warm-up reviewed skills students should already have. The tiny file then became the running example for the rest of the class.
- **Python module**: Daniel noted that the technical term for a single `.py` file holding functions is a *Python module*.
- **Starting point**: He cloned the new repository into his `git` folder with `git clone` and moved into it with `cd` before building the environment.

### 2. Review: creating the environment with `uv`

*00:06:45–00:09:57*

- **`uv init --bare`**: This is the 521 way to start a project. The `--bare` flag creates fewer files; here it created only `pyproject.toml`. Daniel said you probably don't need `--bare` in general.
- **Adding a dependency by editing `pyproject.toml`**: You can type `click` directly into the `dependencies` list.
  - Daniel admitted he was taking a shortcut. You *could and should* pin the actual version. Without a version, you get whatever is latest at the moment you install.
  - The bracketed sections in `pyproject.toml` are called **tables**. A setting in the `[tool.uv]` table can make `uv` record explicit versions by default.
- **`uv add click`**: This edits `pyproject.toml` for you and looks up the current version. It wrote `click>=8.5.1`. With the `[tool.uv]` setting, it would have written `==` instead of `>=`.
- **`uv add` also creates the environment**: The output showed `Creating virtual environment at: .venv`. Steps don't have to happen in a fixed order, but you should do them in a consistent order.
- **`uv sync`**: This is the command to document in your README for starting from scratch. It creates `uv.lock` and makes sure everything is installed and loaded properly.

### 3. Checking the active environment, and writing `sum.py`

*00:09:57–00:12:05*

- **Positron doesn't always pick the environment**: Daniel opened the fresh repository with `positron .`, and no interpreter was turned on by default.
- **Visual check**: Make sure the interpreter path Positron shows points at the project's environment. If it doesn't, the Python you run is not running where you think it is.
- **Prefix commands with `uv`**: In the terminal, every Python command starts with `uv` (`uv run ...`) so it always uses the project environment.
- **R projects**: For the two groups using R, the `.Rprofile` file auto-activates the environment when R starts. Every language has *some* virtual-environment system, each slightly different. Whatever you use, make sure the environment you created is the one that loads.
- **`sum.py`**: The file defines `sum(x, y)`, which returns `x + y`.

### 4. Why pull code out of the Quarto report ([42.2 What is a script?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#what-is-a-script))

*00:12:09–00:14:55*

- **This week's refactor**: Right now each group has one large Quarto document with prose and code mixed together. This week you rip all the code out into separate scripts.
  - Daniel reminded the class they had been told to keep the code simple because of this refactor. If your code is complicated, the refactor during exam week is harder.
- **Smaller report**: The report probably has as much code (and comments) as prose, yet it only needs about one table and one figure. Without the code, the document is shorter and easier to work in.
- **Easier fixes**: If a single figure or table needs adjusting, you go straight to the code that makes it.
- **Fewer merge conflicts**: Even with a verbal agreement ("I do the code, you do the words"), people in one file still collide. Someone adds a newline, a comment or a typo fix. Separate files mean you don't even look at parts you don't need to touch.

### 5. REPL versus scripts ([42.1 Read-eval-print-loop (REPL) framework versus scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#read-eval-print-loop-repl-framework-i.e.-interactive-mode-versus-scripts))

*00:14:55–00:19:26*

- **REPL (read-eval-print loop)**: This is how you have been exploring. You send a line with Shift/Ctrl/Cmd+Enter, the interpreter responds, and you repeat.
- **Scripts**: You *can* step through a script interactively. Normally, though, you call the whole script and it runs top to bottom, like `uv run quarto render` does for the report.
- **Demo**: In the REPL, `sum(1, 2)` returned `3`, the same way students call functions in their PrairieLearn exams. Running `uv run sum.py` in the terminal printed nothing until Daniel wrapped the call in `print()`. After that it printed `11` for `sum(1, 10)`.
- **The goal**: Every piece of report code becomes callable from the command line, either alongside other steps or off to the side. Each piece outputs just the table or image the report reads in.
- **Reusability**: Next week the code becomes functions. Project code is tied to your dataset's column names, but functions can gradually be made more general.
  - Example: code that downloads a Kaggle dataset into the raw folder, maybe unzipping it, could become a function another group with an API key could reuse.

### 6. Where scripts meet this week's data validation

*00:19:26–00:21:51*

- **This week's work**: Pull the code out of Quarto *and* write ten data checks. Daniel has updated all the Python examples for data validation.
- **One file per check is possible**: Checks happen at many points in an analysis: after loading, after cleaning, before and after model fitting. They don't all happen at once.
- **Separate scripts give entry points**: You can run them in any order, in parallel, or at the point in the pipeline where each belongs.
- **Collaboration**: Teammates can own different checks without colliding over who is responsible for what.
- **Reloading data is fine**: Loading the same raw dataset in three different scripts (one checking the row count, one checking column names, and so on) is perfectly acceptable.

### 7. Scripts that take inputs, and the link to DSCI 524

*00:21:51–00:23:23*

- **Target**: A Python script you call directly from the command line and pass real inputs to.
- **Honest caveat**: Daniel's own analyses are often so dataset-specific that he just runs everything top to bottom. Some of today's material may not match how you'd work on every real project. The skill itself is still very useful.
- **Bridge to 524**: The functions you refactor out of your report could in principle become a Python package. 524 (Python packaging) starts a fresh package rather than reusing this project, but the skills carry over.

### 8. Anatomy of a Python script ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:23:23–00:27:26*

- **Layout**: General documentation comes first, then imports, then custom functions, then command-line argument handling. The `sum.py` skeleton has comment headers `# docs`, `# libraries`, `# custom functions`, `# command line arguments`.
  - Daniel likes his functions at the very top. The textbook's ordering of these parts doesn't matter much.
- **Import order (PEP 8)**: Built-in standard-library modules come first, then installed third-party packages, then your own project modules. You don't *have* to follow it. When you do, a reader can tell at a glance what needs installing and what lives only in the project.
- **Keep imports minimal**: An unused import misleads readers. If both `pandas` and `polars` are imported but only `pandas` is used, a reader starts hunting for why `polars` is there and wonders if they're misreading the code.
- **Linters flag unused imports**: Daniel added `import json` to show this. The IDE underlined it as "imported but unused". That is why VS Code's Problems pane fills up. Static analysis tools check things like "is `pd.` used anywhere?" Treat the squiggle as a cue to delete the import.

### 9. Command-line arguments and modules

*00:27:26–00:29:17*

- **Familiar idea**: In `cd something`, `something` is a parameter passed to the shell command `cd`. You can now write Python files that take arbitrary inputs the same way.
- **Personal tooling example**: Daniel keeps a file-renamer script that takes a folder of GoPro footage, splits each name on the dash and swaps the pieces so files sort properly.
- **A scripts repository**: You can keep a repository of small personal tools on your computer and run them with `uv run` plus whatever inputs they take. This is useful outside the course too.
- **Module vs package**: A module is like a package that is a single `.py` file. A package is the bigger thing you install. Daniel wasn't sure of the library/package distinction and didn't commit to it.

### 10. The `if __name__ == "__main__":` guard ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:29:17–00:35:44*

- **The pattern**: Cleaned-up Python and command-line tools end with `if __name__ == "__main__":` calling a function named `main()`, so the file also needs a `def main():`.
- **Why it exists**: A `.py` file can be both a script you run and a module of functions you import. Daniel made [`test.py`](https://github.com/chendaniely/2026-12-01-scripts/blob/main/test.py) containing `import sum`. Before the guard, importing it printed `11`. It would be bizarre if `import pandas as pd` started doing work.
- **What the guard does**: It separates "run as a script" (`uv run sum.py`, top to bottom) from "imported". Code under the guard runs only when the file is run directly. On import you just get the functions, and you can still call `sum.main()` explicitly.
- **Dual-purpose files**: One file can offer functions for import *and* run an analysis when called directly.
- **Restarting Python**: After an edit, re-running `import` in the same session does **not** load the new code. Use Positron's or VS Code's restart button to turn the interpreter off and on.
  - A built-in module can force a reimport, but it leaves temporary code in your script. Clicking restart is easier.

> [!WARNING]
>
> Once a module is imported in a Python session, importing it again does not pick up your edits. Your bug fix appears not to work, and even a new `print` won't show. Restart the interpreter. You will hit this a lot in DSCI 524.

### 11. `click` and Python decorators ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:35:44–00:41:52*

- **Goal**: Run `uv run sum.py 1 10` and get `11`. In the project, the inputs will be things like a data path, a column name or an output location.
- **`click`**: This is the package for parsing command-line arguments. There are many alternatives, but the course has settled on [click](https://click.palletsprojects.com/). It's imported with `import click`, which works because it's in the environment.
- **Why `main`**: `main` is what runs when the file is called from the terminal, so it receives the inputs instead of hardcoded values. The `sum` function stays importable and reusable. The name `main` is a convention from C.
- **Decorator (`@`)**: `@click.command()` is a decorator. A decorator is an ordinary Python function (technically a callable) that takes a function as input and returns a modified version of it.
  - Writing `@click.command()` above `def main` is equivalent to `new_main = click.command()(main)`.
  - You don't need to know *how* it modifies `main`. Someone has already written the command-line parsing for you.
  - Memoization works the same way: a decorator wraps a function so it caches inputs and outputs, and looks up repeat calls instead of recomputing.
- **Reading order**: Stacked decorators read top (outermost) to bottom. As with R's pipe versus nested calls, you don't have to read inside out.

### 12. Positional arguments with `@click.argument`

*00:41:52–00:45:19*

- **Declaring inputs**: Under `@click.command()`, add `@click.argument('num1', type=int)` and `@click.argument('num2', type=int)`. Each one maps a user input to an internal variable name.
- **`type=int`**: This tells `click` to expect an integer.
- **Position matters**: The first value on the command line becomes `num1` and the second `num2`, like indexing `[0]` and `[1]` into the argument list.
- **The function must take the parameters**: The demo failed with `TypeError: main() got an unexpected keyword argument 'num1'` until `def main(num1, num2):` accepted them. After that, `uv run sum.py 1 10` printed `11`.
- **Project application**: One script might download the data from a fixed URL. The next might take the path to the raw file and clean it.
- **Granularity**: You don't need one tiny function per operation. A block of 50 lines of cleaning code can be one function in this class. Just make each block one function. You aren't writing a package here.

### 13. Named options and multi-line commands ([44.3 Positional arguments vs options in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python))

*00:45:19–00:50:26*

- **Options are like kwargs**: Some people write every Python call with keyword arguments for clarity. Daniel does this himself, and prefers named command-line options for his own scripts.
- **Switching**: Replace `click.argument` with `click.option` and add a `--` prefix: `@click.option('--num1', type=int)`. Everything else stays the same. See the final [`sum.py`](https://github.com/chendaniely/2026-12-01-scripts/blob/main/sum.py).
- **Calling it**: `uv run sum.py --num1=1 --num2=10` returns `11`. The old positional call now fails with "Got unexpected extra arguments".
- **Why labels help**: With several paths, `--input=...` and `--output=...` tell a teammate (or you, a day later) what each value is. Named commands are easy to paste into a README.
- **Backslash line continuation**: Normally Bash runs a command at each newline. A trailing `\` says the command continues on the next line. This is common in READMEs and long `docker run` commands, with one parameter per line so long paths stay readable. Python has no equivalent.
- **This week's bulk**: Using `click.argument`/`click.option` is the main part of this week's work.

### 14. How to split up the data validation checks

*00:51:31–00:55:09*

- **Functions now**: You may turn your scripts into functions this week. Next week asks for that anyway.
- **A spectrum**: Options range from one validation script doing everything (as in the given example), to a few scripts, to one file per check. All are valid.
- **What changes is when checks can run**: Suppose you know there are duplicates and you drop them during cleaning. A single all-in-one script must run after the whole analysis. Separate files let you run each check right after the step it checks.
- **Fail fast**: If an analysis takes a day (a neural net, say), you don't want to discover at the end that duplicates weren't dropped, or that the toy example dataset was loaded. You'll appreciate this in capstone.
- **Middle ground**: Two files, one before cleaning and one after, works. One file is easiest, but harder to collaborate on. One file per person per check splits the work cleanly.

### 15. Saving intermediate objects ([44.4 Saving model objects](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#saving-model-objects))

*00:55:09–01:01:24*

- **Save after each milestone step**: Here "milestone" means a step in the analysis, not a course milestone. Save the result, and have the next step read it back in. If a model takes an hour to fit, you don't want to refit it to fix a typo in a figure.
- **Model objects**: Save scikit-learn models with `pickle`, or with `joblib` (documented by scikit-learn). In R, use `.RDS` files with `saveRDS`/`readRDS`. These are language-specific object formats.
- **Tabular data**: In this class you'll likely read a CSV, clean it, write a clean CSV, and read that back before fitting. CSV is the most flexible format for tables. Pickle is faster in Python. Parquet is fast and works across languages.
- **Cross-language workflows**: Daniel thinks in `ggplot2`. He often cleans data in one language, saves it as CSV, a database or parquet, and loads it in R just for plotting.
- **Folder structure**: This is why milestone 1 asked for `data/raw` (or original) and final folders. Add an intermediate folder if needed.
- **Rerunning overwrites**: Rerunning a script rewrites its output file. If that's a problem, check whether the file exists first, or add a date to the name. Intermediate files should usually be git-ignored so they stay on your computer.
- **Parallel work**: Separate outputs let separate scripts run at the same time, for example a `glm.py` and a `tree.py` in two terminals reading the data each model needs.

### 16. One script per figure or table, and choosing file formats ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:01:24–01:05:22*

- **Self-contained artifact scripts**: Daniel gives each big figure or table its own script. That script first loads the saved data it needs, then builds the artifact.
- **Easy edits**: A font that's too small or a title that must change after new findings is fixed in one file, without rerunning the analysis (assuming the data hasn't changed).
- **Parallel teamwork**: Someone can polish a figure to match a colour or brand guideline without touching other code. Table theming code, such as `great_tables`, can easily run to hundreds of lines.
- **CSV pitfalls**: Text containing commas can be misread as extra fields, so Daniel has used tab-separated files. User-generated text with newlines breaks CSVs, because each line is supposed to be a row. CSV parsing is hard, which is why `read_csv` has so many options.
- **Excel as a workaround**: Daniel has saved messy human text to Excel files he never opens in Excel, because Excel keeps contents inside a cell. Choose the format to suit the data.

> [!WARNING]
>
> CSV is common but fragile. Embedded commas or newline characters in text can split rows and cause read problems. Consider tab-separated, Excel or other formats for user-generated text.

### 17. Configuration files ([42.4 Configuration files](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files))

*01:05:22–01:07:58*

- **Idea**: Put a project's settings in your own `config.yml` and read them in with a YAML package. See also [44.5 Reading configuration files in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#reading-configuration-files-in-python).
- **Typical use**: Model hyperparameters, such as setting max iterations to 50.
- **The cue**: If you find yourself editing a script just to tweak numbers, you probably want a configuration file. It makes values easy to change and easy for others to see, much like settings in a Quarto YAML file.
- **Daniel's example**: He has used a config file to list the models to fit, for example a `tree` entry with tree parameters and a `glm` entry with GLM parameters. The code handles the rest. A colleague reads the config instead of thousands of lines of fitting code.
- **Optional**: Daniel hasn't seen a group use one in recent years. It's available if it suits your project, not required.

### 18. The report should only read saved outputs

*01:07:58–01:11:48*

- **Review**: In 521 you added figures and inline code to Quarto. Code chunks may use `fig-cap` for captions and a `label` for cross-references. Cross-references come next class.
- **After refactoring**: Your scripts save every figure and table. The report includes images with Markdown, HTML or Quarto image syntax, and contains no analysis code.
- **Fast re-renders**: Fixing a typo should take seconds to re-render because little or no code runs. If the analysis took an hour, you wouldn't want to wait an hour for a typo. Disk space is cheap, so save things.
- **Allowed exceptions**: Loading a dataset for an inline calculation is fine. Writing table-prettifying code such as `great_tables` in the report is fine. Refitting a model to get a confusion matrix is not.
- **Presentations too**: Separate heavy computation from slides, or keep the computation in them fast.

### 19. Table packages and updating the README

*01:11:48–01:16:24*

- **Table packages**: In Python, `great_tables` (installed as `great-tables`). In R, `gt` or `kable`. They turn a data frame into a polished static table. Daniel noted the textbook's table material is out of date.
  - Aside: Rich, who wrote `gt`, topped Hacker News when Great Tables for Python came out, thanks to a long essay on the history and philosophy of tables.
- **This week's checklist**: Do the data validation work from last week's lecture. Pandera, Pointblank or any mix of packages is fine, as long as all the checks are covered, in one file or many.
- **README must change**: A single `uv run quarto render ...` will no longer work, because the code that produced the report's inputs has moved. Instructions become a sequence: `uv run get_data.py`, `uv run clean_data.py`, `uv run analyze_data.py`, then `uv run quarto render` on the report.
- **How to test it**: Make a fresh clone, copy and paste the README commands, and confirm the report still renders.
- **The output shouldn't change**: The report should be essentially the same as before, perhaps prettier. You're only refactoring, for collaboration, smaller fixes and reproducibility.

> [!WARNING]
>
> Once your code moves out of the report, `uv run quarto render` on its own will fail. Keep the README's run instructions current, and verify them from a fresh clone.

## Commands from class

### Cloning the demo repository and building the environment

```bash
git clone git@github.com:chendaniely/2026-12-01-scripts.git
cd 2026-12-01-scripts
uv init --bare        # creates only pyproject.toml
ls                    # LICENSE  pyproject.toml  README.md
positron .            # open the project in Positron
uv add click          # adds click to pyproject.toml, creates .venv
uv sync               # sync the environment; writes uv.lock
ls                    # now also uv.lock
```

`uv add click` reported `Creating virtual environment at: .venv` and `+ click==8.5.1`, and wrote `click>=8.5.1` into [`pyproject.toml`](https://github.com/chendaniely/2026-12-01-scripts/blob/main/pyproject.toml).

### Running `sum.py` as a script

```bash
uv run sum.py         # no output: the result wasn't printed
uv run sum.py         # 11, after wrapping the call in print()
```

### Positional arguments with `click.argument`

```bash
uv run sum.py 1 10    # 11, once main(num1, num2) took the parameters
```

### Named options with `click.option`, over several lines

```bash
uv run sum.py --num1=1 --num2=10
uv run sum.py \
    --num1=1 \
    --num2=10         # same command split with backslashes; prints 11
```

The final code is in [`sum.py`](https://github.com/chendaniely/2026-12-01-scripts/blob/main/sum.py), committed as "code from class" ([commits](https://github.com/chendaniely/2026-12-01-scripts/commits/main)).

### What went wrong live

- **Nothing printed**: The first `uv run sum.py` produced no output because a script only shows what it explicitly prints. Wrapping the call in `print()` gave `11`.
- **`NameError` before `click` was wired up**: `main` used `num1` before anything defined it, both with and without command-line values:

  ```
      print(sum(num1, num2))
                ^^^^
  NameError: name 'num1' is not defined
  ```

  Adding the `click` decorators addressed where the values come from.
- **`TypeError` from `click`**: With the decorators in place but `main` still taking no parameters, `click` couldn't pass the values in:

  ```
  TypeError: main() got an unexpected keyword argument 'num1'
  ```

  Changing the definition to `def main(num1, num2):` fixed it, and `uv run sum.py 1 10` printed `11`.
- **Positional call after switching to options**: Once the arguments became `--num1`/`--num2` options, the old call failed:

  ```
  Usage: sum.py [OPTIONS]
  Try 'sum.py --help' for help.

  Error: Got unexpected extra arguments (1 10)
  ```

  Options must be named on the command line: `uv run sum.py --num1=1 --num2=10`.
- **Stray backslash**: The first attempt at a multi-line command came out as `uv run sum.py \--num1=1 --num2=10` on one line. It still printed `11`, and the next attempt put each option on its own line.

## Questions

- **Q:** While refactoring the report code into scripts this week, can we already turn it into functions?
  **A:** Yes. That's what next week asks for anyway, so doing it now makes your life easier.
- **Q:** For data validation, should every check be in its own file, as suggested last lecture, when the example puts everything in one script?
  **A:** Anything on the spectrum is fine. The difference is when checks can run. One script must run after all the cleaning. Separate files let you run a check right after the step it checks, so failures show up fast. Two files (before and after cleaning) are a reasonable middle. One file per check per person makes collaboration easier.
- **Q:** Should our script save the final model as a pickle file and load it later?
  **A:** Yes. Save a scikit-learn model with `pickle` or `joblib` (`.RDS` in R) after any expensive step, so a later figure or table script can load it instead of refitting.
- **Q:** (question inaudible) What happens to a saved file when the script is rerun?
  **A:** It gets overwritten. If that's a problem, check whether the file exists before writing, or put a date in the filename.
- **Q:** (question inaudible) Is it a problem if scripts generate lots of intermediate files?
  **A:** No, that's what you want. Git-ignore them so they stay local. Separate intermediate datasets, such as one for k-nearest neighbours and one for logistic regression, let scripts run in parallel and stay small.

## Assignments

- [ ] This week's project work (see the [student repository](https://github.com/UBC-MDS/DSCI_522_dsci-workflows_students)): refactor all code out of the Quarto report into scripts that take command-line arguments or options with `click`, and save their figures and tables for the report to read.
- [ ] Write ten data validation checks (Pandera, Pointblank or any mix), in one file or several.
- [ ] Update the README with every command, in order, needed to run the scripts and render the report, and check it from a fresh clone.

---

- prompt: prompt-notes.md @ 420acc6
- prompt-hash: 7e4c2b128a1b
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md
- generated: 2026-12-02
