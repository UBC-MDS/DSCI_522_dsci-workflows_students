# Non-interactive Python scripts with `click`

Date: 2026-12-01

Instructor: Daniel Chen

## Summary

This session introduced non-interactive scripts: Python files you run from the terminal from top to bottom, instead of stepping through code in a REPL or inside one large Quarto document. It began with a warm-up in a new demo repository, [`2026-12-01-scripts`](https://github.com/chendaniely/2026-12-01-scripts). The warm-up reviewed setting up a `uv` environment with the `click` package and writing a tiny `sum.py` module with a `sum(x, y)` function. That file then grew into a proper script. It got a `main()` function and an `if __name__ == "__main__":` guard, so the file can be imported without side effects. It also got `click` decorators, so values can be passed in from the command line, first as positional arguments and then as named options (`--num1=1 --num2=10`).

The motivation is this week's group-project work. Each group will take all the code out of its Quarto report and split it into separate scripts. The reasons given were a shorter report that is easier to read, a figure or table that is easy to trace back to the code that makes it, fewer merge conflicts when collaborating, and a report that re-renders in seconds because it only reads in saved figures and tables. Groups also write ten data validation checks this week. Separate scripts give you control over *when* each check runs, for example straight after cleaning rather than at the end of a long analysis.

The second half covered saving intermediate results between scripts. Topics were CSV, TSV, Excel and parquet for tables, `pickle`/`joblib` for Python model objects, and RDS in R. Other topics were one script per figure or table, YAML configuration files for many parameters, and keeping the report itself nearly free of computation. Your README must change too: rendering now takes several `uv run` commands in order. Check those instructions by following them from a fresh clone. The report itself should look the same at the end of the week, because this is a refactor.

## Knowledge Points

### 1. Setting up the project environment with `uv` (review from 521)

- **`uv init --bare`**: creates a project with only a `pyproject.toml` (fewer files than plain `uv init`). The instructor noted you probably don't need `--bare` in general.
- **Adding a dependency**: there are two equivalent routes.
  - Edit `pyproject.toml` by hand and add `"click"` to `dependencies`. Without a version, you get whatever is latest when you install.
  - Run `uv add click`. This edits `pyproject.toml` for you with the current version, written as `"click>=8.5.1"`. It also created the `.venv` virtual environment (here with CPython 3.14.3) in the same step.
- **Pin versions**: you *could and should* set explicit package versions. The instructor took a shortcut in class. A setting in the `[tool.uv]` table makes `uv add` write exact pins (`==`) instead of `>=`. The bracketed sections of a TOML file are called **tables**.
- **`uv sync`**: builds or refreshes the environment from the project files and creates `uv.lock`. This is the consistent "start from the beginning" step to document in your README. Steps can happen in different orders, but do them in a consistent order.
- **Check the IDE's interpreter**: in Positron, confirm the session is using the project's environment by checking its path. Opening a fresh repo did not turn it on automatically. If the path is wrong, your Python code is not running in the environment you think it is.
- **Prefix Python commands with `uv run`** in the terminal, so they use the project environment.
- **Other languages**: R projects auto-activate their environment through the `.Rprofile` file. Every language has its own virtual environment mechanism. Make sure the environment you created is the one that actually loads.

### 2. Why move code out of the Quarto report ([42.2 What is a script?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#what-is-a-script))

- **This week's refactor**: take your single Quarto document and pull all of its code out into separate scripts.
  - Keep your code fairly simple, because this is a large refactor during exam week.
- **Readability**: the report likely has as much code and code comments as prose, yet the outputs asked for are about one table and one figure. With the code removed, the report is shorter and easier to scroll through.
- **Traceability**: if one figure or table needs fixing, you can go straight to the code that makes it.
- **Collaboration**: even with an agreement about who edits what, a shared file still produces merge conflicts. Someone adds a newline, a comment or a typo fix. Separate files make it less tempting to touch code you don't need to.
- **Reusability**: blocks of code can become functions and grow more general. One example is a block that downloads a dataset through the Kaggle API, unzips it and saves it to the raw-data folder. A classmate with their own API key could reuse it.
  - Next week you will turn the code into functions. In DSCI 524 (Python packaging), functions like these could become a package, although 524 starts with fresh code.
- **Honest caveat**: much of the instructor's own analysis work just runs top to bottom, because the data flow is so specific to one dataset. Scripts with command-line inputs are still a skill worth having.

### 3. REPL versus scripts ([42.1](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#read-eval-print-loop-repl-framework-i.e.-interactive-mode-versus-scripts))

- **Read-eval-print loop (REPL)**: you send code to the interpreter (Shift/Ctrl/Cmd+Enter), it answers, and you keep going. This is good for exploring.
- **Script**: a file you call on its own, which runs from top to bottom. `uv run quarto render` works the same way for a report.
- **You must `print` in a script**: `sum(1, 10)` shows `11` in the REPL, but running `uv run sum.py` printed nothing until the call was wrapped in `print(...)`.

### 4. Anatomy of a Python script / module ([44.1](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

- **Module**: a single `.py` file that can be imported, a "package that's one file". A package is something larger that you install.
- **Typical layout, top to bottom**: documentation, then imports, then custom functions, then command-line argument definitions, then `main()`, then the `if __name__ == "__main__":` call. The exact order matters little. The instructor likes functions at the very top. With `click`, the decorators must sit directly above `main` (see section 6).
- **Import order (PEP 8 style guide)**: standard library first, then installed third-party packages, then your own project modules. Readers can then tell at a glance what needs installing and what lives only in this project.
- **Keep imports minimal**: an unused import misleads readers. For example, importing `polars` but never using it makes a reader hunt for where and why it's used.
  - IDE linters flag these with a squiggly underline, such as "imported but unused". This is why your VS Code/Positron *Problems* pane fills up. Static analysis checks, for example, whether `pd.` ever appears after `import pandas as pd`. Treat the warning as a cue to delete the import.

### 5. The `if __name__ == "__main__":` guard

- **Problem it solves**: a file can be both a set of importable functions and a runnable analysis.
  - In the demo, `test.py` contained `import sum`, and then `sum.sum(...)` was available. But while `sum.py` ended in a bare `print(sum(1, 10))`, importing it printed `11`. It would be strange if `import pandas as pd` just started doing work.
- **The guard**: code inside `if __name__ == "__main__":` runs only when the file is run directly, for example with `uv run sum.py`. It does not run when the file is imported.
  - After the guard was added, `import sum` printed nothing. `sum.main()` was still available to call explicitly.
- **`main`**: by convention, the guard calls a function named `main`. The name is a convention inherited from C.
- **Warning: re-importing doesn't pick up edits.** Within one Python session, importing an already-imported module again does *not* load your changes. Even a newly added `print("hello")` won't appear. This will bite you in DSCI 524 ("I fixed the bug, why is nothing different?").
  - Fix: use the **restart** button in Positron/VS Code to turn Python off and on again.
  - A built-in module exists for reloading, but it puts temporary code in your script. Just restart.

### 6. Command-line arguments with `click` ([44.2](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python), [44.3](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python))

- **Goal**: call `uv run sum.py 1 10` and get `11`, with the values coming from the user rather than hardcoded. A shell command like `cd something` works the same way, since `something` is a parameter.
  - In your project, the inputs will be things like a data file path, an output path or a column name.
- **[`click`](https://click.palletsprojects.com/)**: the Python package the course uses to parse command-line arguments. There are other options, but the course has settled on `click`.
- **Decorator (`@`)**: an ordinary Python function (technically a *callable*) that takes a function and returns a modified function.
  - `@click.command()` above `def main` is equivalent to wrapping it by hand, roughly `new_main = click.command()(main)`.
  - Memoization works the same way: a decorator wraps a function so that it caches inputs and outputs and looks up previous answers first.
  - Stacked decorators read top to bottom, outermost first. Like the pipe in R, this avoids reading nested calls inside-out.
- **Positional arguments**: `@click.argument('num1', type=int)`.
  - The first value on the command line becomes the variable `num1`, the second becomes `num2`.
  - Give a `type` so the value is parsed as an integer.
- **The function must accept the parameters**: `def main(num1, num2):`. `click` passes the values in as keyword arguments, so a parameterless `main()` fails (see *What went wrong live*).
- **Named options**: swap to `@click.option('--num1', type=int)` and run `uv run sum.py --num1=1 --num2=10`.
  - The instructor prefers options. Like writing Python calls with keyword arguments, they make each value self-describing, for example `--input=... --output=...`. This helps a teammate, or you a day later.
  - Once you switch to options, the positional form `1 10` stops working.
- **Final `sum.py`** ([view in the repo](https://github.com/chendaniely/2026-12-01-scripts/blob/main/sum.py)):

  ```python
  # docs

  # libraries
  import click

  # custom functions

  # command line arguments

  def sum(x, y):
      return x + y

  @click.command()
  @click.option('--num1', type=int)
  @click.option('--num2', type=int)
  def main(num1, num2):
      print(sum(num1, num2))

  if __name__ == "__main__":
      main()
  ```

- **Granularity for the homework**: you don't need one function per tiny step. A 50-line cleaning block can be a single function, as long as each block is one function. This is processing code, not a package.

### 7. Documenting long commands in the README

- **Line continuation with `\`**: a backslash at the end of a line tells Bash that the command continues on the next line. Normally a newline means "run this".
  - You'll see this often in READMEs and in long `docker run` commands.
  - Putting each option on its own line makes long file paths easy to scan.
  - Python has no equivalent in this context.
- **Copy-pasteable commands**: named options make README instructions explicit, so a reader can paste the whole command and run it.

### 8. Organising data validation checks

- **This week**: write ten data checks. Last week's data validation examples were updated for Python. `pandera` or `pointblank` are both fine, and you can mix packages as long as all the checks are covered.
- **The spectrum, from one script to one script per check**:
  - The provided example puts all checks in one validation script. That is valid, but it must run after everything it depends on (for example, after duplicates are dropped), so effectively at the end.
  - At the other extreme, one file per check lets you run each check immediately after the step it validates. Two scripts (before cleaning and after cleaning) sit in between.
- **Fail fast**: put a check right after the relevant step. If an analysis (say a neural net) takes a day, you don't want to learn at the end that you loaded the toy dataset or forgot to drop duplicates.
- **Collaboration**: splitting checks across files lets each person own their checks. Several people writing functions in one file is harder.
- **Loading the same data repeatedly is fine**: several scripts can each read the same raw dataset.

### 9. Saving intermediate results between scripts ([42.3](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts), [44.4](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#saving-model-objects))

- **Save after every milestone step** of the analysis (not a course milestone), and read the result back in at the next step.
  - Example: a script reads the raw CSV, cleans it and writes a clean CSV. The model script reads that clean CSV.
  - Reason: you don't want to wait 20 minutes to re-clean data, or an hour to refit a model, just to fix a typo in a figure.
- **Model objects**: Python uses `pickle`, or `joblib`, which the scikit-learn docs document. R uses RDS files (`saveRDS()` / `readRDS()`).
- **Table formats**:
  - **CSV**: the most flexible and common choice.
  - **Pickle**: faster to read and write from Python.
  - **Parquet**: tabular and works across languages.
  - **TSV**: useful when your text contains commas.
  - **Excel**: useful for user-generated text that contains newlines. A newline inside a field breaks a CSV, because each line is supposed to be a row. CSV parsing is genuinely complicated, which is why `read_csv` has so many options.
- **Crossing languages**: the instructor often saves clean data in Python and plots it in R with ggplot2.
- **Folder structure**: this is why Milestone 1 asked for `data/raw` (or original) and final folders. You may want an intermediate folder too.
- **Intermediate files**: generating many is fine, but they should generally be ignored by Git so they stay on your machine and out of the repository.
- **Flexibility**: you can write different datasets for different models (k-NN vs logistic regression). You can split work into files like `glm.py` and `tree.py` and run them at the same time in two terminals.
- **One script per figure or table**: each script loads the data it needs and produces one artifact.
  - Changing a font size or title then means editing one file, with no need to rerun the analysis.
  - Someone can polish a figure to brand guidelines without touching other code. Table theming alone can run to hundreds of lines.

### 10. Configuration files ([42.4](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files), [44.5](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#reading-configuration-files-in-python))

- **YAML config** (for example `config.yml`): put settings such as model hyperparameters (say, a maximum of 50 iterations) in a file and read them with the YAML package.
- **Cue to use one**: you keep editing a script just to tweak numbers.
- **Instructor's use**: a config file listing the models to fit, each with a short name and its parameters. A colleague reads that instead of thousands of lines of Python.
- **Optional**: few students have used these in recent years, but the option is there.

### 11. What the report should do now

- **Read in artifacts, not compute them**: scripts save every figure and table, and the report only loads them.
  - Include images with Markdown, HTML or Quarto syntax.
  - Code chunks can still carry `fig-cap` and a `label` for cross-references. Cross-referencing is covered next class.
- **Fast re-rendering**: fixing a typo in the report should take seconds, because little or no code runs. Disk space is cheap, so save things out.
- **Light work is fine**: loading data for an inline value, or building a pretty table directly in the report, is acceptable. Refitting a model to get a confusion matrix is not.
- **Presentations**: the same idea applies. Separate heavy computation from the presentation, or keep its computation fast.
- **Pretty tables**:
  - Python: the [Great Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/) package (`great_tables`; the textbook's older mention is out of date).
  - R: `gt` or `kable`.
  - These all turn a data frame into a polished static table.
- **README update**: `uv run quarto render ...` alone will no longer work, because the report depends on saved outputs. The instructions become a sequence along the lines of `uv run` the get-data script, `uv run` the clean-data script, `uv run` the analysis script, and finally `uv run quarto render` the report.
  - **Test it**: make a fresh clone, then copy, paste and run the README instructions, and confirm the report renders.
- **The output shouldn't change**: the report should be essentially the same as last week's. This is a refactor for collaboration and maintainability, and an unchanged output is the reproducibility check.

## Commands from class

### Set up the demo repository and environment

```bash
cd ~/git
git clone git@github.com:chendaniely/2026-12-01-scripts.git
cd 2026-12-01-scripts
uv init --bare          # only creates pyproject.toml
ls                      # LICENSE  pyproject.toml  README.md
positron .              # open the project in Positron; check the interpreter path
uv add click            # adds click>=8.5.1 to pyproject.toml AND creates .venv
uv sync                 # sync the environment; writes uv.lock
ls                      # LICENSE  pyproject.toml  README.md  uv.lock
```

`uv add click` reported:

```
Using CPython 3.14.3
Creating virtual environment at: .venv
...
 + click==8.5.1
```

### Run `sum.py` as a script

```bash
uv run sum.py           # runs top to bottom; prints 11 once the call is wrapped in print()
```

### Pass values on the command line with `click`

```bash
uv run sum.py 1 10                      # positional arguments (@click.argument) -> 11
uv run sum.py --num1=1 --num2=10        # named options (@click.option) -> 11
uv run sum.py \
        --num1=1 \
        --num2=10                       # same command split across lines with \
```

### What went wrong live

- **Running the script printed nothing**: the first `uv run sum.py` produced no output, because a script doesn't echo values the way the REPL does. Wrapping the call in `print(...)` fixed it, and the next run printed `11`.
- **`NameError` before `click` was wired up**: `main()` had been written as `print(sum(num1, num2))`, but nothing defined `num1`. Passing `1 10` on the command line didn't help yet:

  ```
  NameError: name 'num1' is not defined
  ```

  The fix was to add `import click`, `@click.command()` and the two argument decorators above `main`.
- **`main()` didn't accept the parameters**: with the decorators in place but `def main():` still parameterless, `click` tried to pass the values in and failed:

  ```
  TypeError: main() got an unexpected keyword argument 'num1'
  ```

  The fix was `def main(num1, num2):`. The decorators supply the values, but the function signature must accept them. After that, `uv run sum.py 1 10` printed `11`.
- **Positional values rejected after switching to options**: once `click.argument` became `click.option`, the old call broke:

  ```
  Usage: sum.py [OPTIONS]
  Try 'sum.py --help' for help.

  Error: Got unexpected extra arguments (1 10)
  ```

  With options you must name each value: `uv run sum.py --num1=1 --num2=10`.
- **Stray backslash**: while demonstrating line continuation, the instructor typed `uv run sum.py \--num1=1 --num2=10` on a single line. It still printed `11`, but the backslash did nothing useful there. The working version puts `\` at the *end* of each line, as in the block above.

## Questions

- **Q:** (asked during the break) When we refactor our code into scripts this week, can we also turn it into functions?
  **A:** Yes. Functions are what next week asks for anyway, so doing it now makes your life easier.
- **Q:** (asked during the break) The data validation example puts every check in one script, but you also mentioned one file per check. Which should we do?
  **A:** Either, or anything in between, such as two scripts for before and after cleaning. What changes is *when* you can run them. One script has to run after everything it checks, so effectively at the end of the analysis. Separate files let you validate right after each step and fail fast, instead of discovering after a day-long run that you loaded the toy dataset. Separate files also make it easier to split the checks among teammates.
- **Q:** Should our script save the final model as a pickle file and then load it back in?
  **A:** Yes. Save model objects with `pickle` or `joblib` (Python) or RDS (R), so that a later step, such as a confusion-matrix or ROC figure, doesn't need the model refit. In general, save the output of every major analysis step and read it back in at the next one.
- **Q:** (inferred from the answer) What happens if I rerun a script that writes a file that already exists?
  **A:** It overwrites the file. If you don't want that, add a check that skips writing when the file exists, or put a date in the filename.
- **Q:** (inferred from the answer) Is it a problem if a script generates several intermediate data files?
  **A:** No, that's fine and even useful, for example a different dataset per model so work can run in parallel. Keep those files ignored by Git so they live only on your computer, not in the repository.

## Assignments

- [ ] Group project, due this week (week of 2026-12-01): refactor all code out of your Quarto report into separate scripts that take their inputs (file paths, column names) as command-line arguments using `click` (or the R equivalent). Save every figure and table so the report only reads them in.
- [ ] Group project, due this week: write ten data validation checks, using `pandera`, `pointblank` or a mix, organised in one or several scripts.
- [ ] Group project, due this week: update the README with the new multi-step run instructions (each `uv run` script in order, then `uv run quarto render`). Verify them on a fresh clone. The rendered report should be essentially unchanged.

---

- prompt: prompt-notes-original.md @ 979670b
- prompt-hash: f78026c179ce
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md
- generated: 2026-12-02
