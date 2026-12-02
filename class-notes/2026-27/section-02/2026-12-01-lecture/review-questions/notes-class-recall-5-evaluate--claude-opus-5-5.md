# Non-interactive Python scripts with `click`: review questions, tier 5 — Evaluate

Date: 2026-12-01

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Review: creating the environment with `uv`

*00:06:45–00:09:57*

- **Q:** A teammate types `click` into the `dependencies` list of `pyproject.toml` with no version and calls the environment setup done. Judge whether that meets the standard the class set.
    - **A:** It works, but it falls short of the standard. Daniel said he was taking a shortcut here, and that you *could and should* set the actual version. Without a version you get whatever version is latest at the moment you run the code. *(00:08:08)*

- **Q:** A group's README tells a new teammate to run `uv init`, edit `pyproject.toml`, and run `uv add` for each package, in whatever order they like. Would you approve that as the setup instructions, or recommend something else?
    - **A:** Recommend a change. The steps can happen in different orders, but Daniel said you should do things in a consistent order. To start over from the beginning, the command to document in your README is `uv sync`, which also writes `uv.lock`. *(00:09:13, 00:09:29)*

## 2. Checking the active environment, and writing `sum.py`

*00:09:57–00:12:05*

- **Q:** A teammate opens the project in Positron and starts running Python without looking at which interpreter is active. In the terminal they run their scripts with plain `python` instead of `uv run`. Assess this habit.
    - **A:** It is risky. Positron did not turn on the project environment by default. If the interpreter path doesn't point to the project's environment, your code doesn't run in the environment you think it does. Daniel's safeguards were to check visually and to start every Python command in the terminal with `uv`. *(00:10:24, 00:10:41)*

## 3. Why pull code out of the Quarto report ([42.2 What is a script?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#what-is-a-script))

*00:12:09–00:14:55*

- **Q:** A group proposes keeping all their code in the single Quarto report. They agree verbally that one person edits only the code chunks and another edits only the prose. Is that agreement enough to replace separate script files?
    - **A:** No. Even with that agreement you can still get merge conflicts, because someone adds a newline, a comment or a typo fix in a part that is "right there". With separate files you have no reason to look at parts you don't need to touch. *(00:14:20, 00:14:35)*

## 4. Where scripts meet this week's data validation

*00:19:26–00:21:51*

- **Q:** A teammate rejects a pull request because three separate validation scripts each load the same raw dataset: one checks the row count, one checks the column names, one checks something else. They call this wasteful. Is the rejection justified?
    - **A:** No. Daniel said it is fine, and doesn't matter, to load the same dataset in several different scripts. Separate scripts give you different entry points that can run in any order or in parallel, and teammates can own different checks without colliding. *(00:20:35, 00:21:17)*

## 5. Anatomy of a Python script ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:23:23–00:27:26*

- **Q:** A pull request adds a script that imports both `pandas` and `polars`, but only `pandas` is ever used. The IDE underlines `polars` as imported but unused. Would you approve it as is?
    - **A:** No. Ask for the unused import to be deleted. An extra import makes a reader start hunting for where `polars` is used and wonder whether they are misreading the code. Keeping imports minimal helps other readers, and the linter's squiggle is a cue to delete it. *(00:24:43, 00:25:18)*

## 6. The `if __name__ == "__main__":` guard ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:29:17–00:35:44*

- **Q:** `sum.py` defines `sum(x, y)` and also has `print(sum(1, 11))` at the top level with no guard. Another file, `test.py`, only needs the function and does `import sum`. Critique this design.
    - **A:** It is poor design. Importing the file also runs the analysis, so `11` prints on import, which would be as strange as `import pandas as pd` suddenly doing work. Putting the call under `if __name__ == "__main__":` in `main()` means importing gives only the functions, while running the file directly still runs the code. *(00:30:37, 00:35:02)*

- **Q:** To pick up edits to `sum.py` without restarting, a teammate adds code to their script that forces Python to re-import the module. Recommend whether to keep this or do something else.
    - **A:** Do something else: click the interpreter's restart button in Positron or VS Code. A built-in module can force a reimport, but then you have temporary code in your script, and restarting is easier. Without either, a re-import in the same session won't load the edits, so a bug fix seems not to work. *(00:34:39)*

## 7. Positional arguments with `@click.argument` ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:41:52–00:45:19*

- **Q:** A teammate says the 50 lines of cleaning code have to be split into many tiny one-operation functions before the cleaning script can be merged this week. Defend or reject that requirement.
    - **A:** Reject it for this class. Daniel said you don't need to be so granular: a function can contain all of your cleaning code in one go, as long as each block is one function. You are writing cleaning and processing code here, not a package. *(00:44:43, 00:45:07)*

## 8. Named options and multi-line commands ([44.3 Positional arguments vs options in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python))

*00:45:19–00:50:26*

- **Q:** A cleaning script takes an input path and an output path. One draft uses `@click.argument` and is called with two bare paths. The other uses `@click.option` and is called with `--input=...` and `--output=...`. Which would you approve for the README, and why?
    - **A:** The `@click.option` version. Labelled options show at a glance what each value means, to a teammate and to you a day later, which helps you reorient quickly. Being explicit like this also makes the command easy to paste into a README as documentation. *(00:46:57, 00:47:08, 00:48:08)*

- **Q:** A README documents a script call with several long folder paths, all on one very long line. Would you recommend splitting it with trailing backslashes, as in `uv run sum.py \` followed by `--num1=1 \` and `--num2=10`?
    - **A:** Yes. A trailing backslash tells Bash that the command continues on the next line. With one parameter per line, long paths are easier for a human to scan, which is why you see this in READMEs and long `docker run` commands. *(00:48:47, 00:49:31)*

## 9. How to split up the data validation checks

*00:51:31–00:55:09*

- **Q:** A group's analysis includes a model that takes a day to fit. They put all their validation checks, including "no duplicate rows", in one script that runs at the very end. Assess this plan.
    - **A:** One script is valid, but for a day-long analysis it is a poor fit. If the checks only run at the end, you find out a day later that duplicates weren't dropped or the toy dataset was loaded. Splitting the checks lets you run each one right after the step it checks, so failures show up quickly. *(00:53:37, 00:53:59)*

- **Q:** A four-person group puts all ten data checks in one file that everyone edits. Is that acceptable?
    - **A:** It is acceptable and probably easiest, but it makes collaboration harder. Writing many functions in one shared file is hard. Splitting the work so each person owns their own checks in their own file avoids that. *(00:54:44)*

## 10. Saving intermediate objects ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*00:55:09–01:01:24*

- **Q:** A script that draws a confusion-matrix figure refits the scikit-learn model every time it runs, and the fit takes an hour. Would you approve it, or require the model to be saved?
    - **A:** Require saving it, for example with `pickle` or `joblib`. You don't want to rerun and wait an hour just to fix a typo in a figure. A good habit is to save the output of every major step in the analysis and have the next step read it back in. *(00:56:13, 00:56:38)*

- **Q:** A pull request commits the five intermediate datasets that a script writes on each run into the repository. Should it be approved?
    - **A:** No. Writing intermediate files is fine and even desirable, but you should probably ignore them, so they stay in the folder on your computer and are not in the repository. *(00:59:40)*

## 11. One script per figure or table, and choosing file formats ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:01:24–01:05:22*

- **Q:** A teammate proposes one `analyze.py` that cleans the data, fits the models and draws every figure. Making a figure title bigger would then mean rerunning the whole file. Critique this compared with one script per figure.
    - **A:** One script per big figure is better here. Each self-contained script loads the saved data and builds its artifact, so a font size or title fix happens in one file without rerunning the analysis. It also lets a teammate polish a figure without touching the rest of the code. *(01:02:09, 01:02:41, 01:03:14)*

- **Q:** A project's data includes free-text user comments, some of which contain line breaks. The plan is to pass the cleaned data between scripts as CSV. Judge whether that is a sound choice.
    - **A:** It is risky. A newline character inside the text breaks a CSV file, because each line is read as a new row, and that causes read problems. Daniel has used tab-separated or Excel files in such cases, because Excel keeps the contents inside a cell. Choose the format to suit your data. *(01:04:35, 01:05:14)*

## 12. Configuration files ([42.4 Configuration files](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files))

*01:05:22–01:07:58*

- **Q:** A teammate keeps opening the model-fitting script to change the max-iterations value between runs. Would you recommend moving such settings into a `config.yml` file?
    - **A:** Yes. Daniel said that editing a script just to tweak numbers is usually a cue to use a configuration file. It makes values easier to change, and it lets others see the settings in a file that is friendlier to read than the fitting code. *(01:06:21, 01:07:37)*

## 13. The report should only read saved outputs ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:07:58–01:11:48*

- **Q:** After the refactor, a group's Quarto report still refits the classifier in a code chunk to produce its confusion matrix. Re-rendering after a typo fix therefore takes a long time. Does this meet the standard the class set?
    - **A:** No. You don't want to refit a model in the report to get the confusion matrix. Save the compute somewhere and only load the results you need. Fixing a typo and re-rendering should take seconds, because little or no code runs. *(01:09:52, 01:10:58, 01:11:18)*

- **Q:** A report loads a saved table and uses `great_tables` code in a chunk to style it, instead of reading a saved PNG of the table. Is that acceptable?
    - **A:** Yes. Loading data for an inline calculation, or writing table-prettifying code in the report, is fine. The rule is to minimize data processing in the report, not to forbid all code. *(01:10:36, 01:10:58)*

## 14. Table packages and updating the README

*01:11:48–01:16:24*

- **Q:** After moving all code into scripts, a group leaves its README's run instructions as the single `uv run quarto render` command. They checked that the report renders on their own machines. Is the README acceptable?
    - **A:** No. With the code pulled out, `uv run quarto render` on its own will not work. The README must list every script in order (get data, clean, analyze), then the render step. The way to check it is to make a fresh clone, copy and paste the README commands, and confirm the report still renders. *(01:13:19, 01:14:58, 01:15:24)*

- **Q:** A refactoring pull request moves the code into scripts, and the rendered report now shows different results from last week. Would you approve it as a refactor?
    - **A:** No. At the end of the week the report should be essentially the same, perhaps prettier. You are only moving pieces around. For reproducibility, the output should not change when you refactor code. *(01:15:42, 01:16:12)*

---

- prompt: prompt-recall-5-evaluate.md @ 65eb21c
- prompt-hash: 6b82591e2f8e
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ 899ee1ffe22b, links and section references removed, diagrams removed
