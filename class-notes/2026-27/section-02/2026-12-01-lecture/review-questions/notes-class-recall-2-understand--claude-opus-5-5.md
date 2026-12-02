# Non-interactive Python scripts with `click`: review questions, tier 2 — Understand

Date: 2026-12-01

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Review: creating the environment with `uv`

*00:06:45–00:09:57*

- **Q:** Why did Daniel call listing `click` without a version in `pyproject.toml` a shortcut, and what goes wrong if you leave the version off?
    - **A:** You could and should set the package's actual version. If you leave it off, `uv` takes whatever version is latest at the moment you run the code, so the version you get depends on when you install. *(00:08:08)*

- **Q:** Compare adding `click` by typing it into `pyproject.toml` by hand with running `uv add click`. What does `uv add` do that the manual edit does not?
    - **A:** Both end with `click` listed as a dependency. `uv add click` also looks up the current version number and writes it in; in the demo it wrote `click>=8.5.1`. It also created the virtual environment in the same step: the output showed `Creating virtual environment at: .venv`. *(00:08:50)*

- **Q:** When `uv add click` writes the version into `pyproject.toml`, how does the uv table explain whether it writes `>=` or `==`?
    - **A:** By default `uv add` wrote a lower bound, `>=`. If the uv table had been set to record explicit versions, it would have written `==` instead. Daniel called these "little nuances of doing essentially the same thing". *(00:09:02)*

- **Q:** If `uv add` already creates the virtual environment, why does Daniel still tell you to document `uv sync` in your README?
    - **A:** Steps don't all have to happen in the same order, but you should do them in a consistent order. `uv sync` is the command for starting over from the beginning, so it belongs in the README. It also gives you the `uv.lock` file, which helps make sure everything is behaving and loaded properly. *(00:09:13)*

## 2. Checking the active environment, and writing `sum.py`

*00:09:57–00:12:05*

- **Q:** After opening the new `2026-12-01-scripts` repository with `positron .`, why should you check the interpreter path that Positron shows?
    - **A:** In the demo, opening a new repository in Positron didn't turn on any environment by default. If the path doesn't point at the project's environment, the Python code you write doesn't run in the environment you think it runs in. Daniel called this one of many visual checks that things are running correctly. *(00:10:24)*

- **Q:** Why does every Python command Daniel types in the terminal begin with `uv`, as in `uv run sum.py`?
    - **A:** Starting each command with `uv` makes it run in the project's environment. This is the terminal version of checking Positron's interpreter path: either way, the goal is that the environment you created is the one your code actually uses. *(00:10:41)*

- **Q:** How does activating an environment in an R project differ from a Python project with `uv`, and what is the common rule behind both?
    - **A:** In R, the `.Rprofile` file lets the project activate its environment automatically when you run R code. No method is shared across languages; each has a slightly different system. In every case, make sure the environment you created is the one that gets loaded. *(00:10:58)*

## 3. Why pull code out of the Quarto report ([42.2.1 Why write scripts?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#why-write-scripts))

*00:12:09–00:14:55*

- **Q:** The project report only needs about one table and one figure. Why is moving its code into scripts a quality-of-life improvement for someone working on the text?
    - **A:** The report probably holds as much code and code comments as prose. Once the code is gone, the document is smaller, with less to scroll through, for anyone who only cares about the words. *(00:13:29)*

- **Q:** How does separating the code from the report make it easier to fix one figure or table?
    - **A:** When all the code is pulled out, the pieces are separated. If you know only one figure or table needs adjusting, you can find the code that makes that figure or table and change just that. *(00:13:52)*

- **Q:** A team has agreed out loud that one person edits the code and another edits the prose. Why can they still get merge conflicts while everything is in one Quarto file, and how do separate files help?
    - **A:** Someone may still add a new line, a comment or a typo fix in the other person's part, because it is right there and tempting. In separate files you have no reason to look at parts you don't need, so several people can work on different pieces at once. *(00:14:20)*

## 4. REPL versus scripts ([42.1 Read-eval-print-loop (REPL) framework versus scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#read-eval-print-loop-repl-framework-i.e.-interactive-mode-versus-scripts))

*00:14:55–00:19:26*

- **Q:** Explain the difference between working in a REPL and running a script.
    - **A:** In the read-eval-print loop you send a line with a key combination such as Shift+Enter, the interpreter responds, and you keep going in that loop. You could step through a script that way. Normally, though, you call a finished script on its own and it runs from top to bottom, the way `uv run quarto render` runs all of a report's code. *(00:15:26)*

- **Q:** In the REPL, `sum(1, 2)` displayed `3`. Why did the first `uv run sum.py` in the terminal show nothing until the call was changed?
    - **A:** Run from the terminal, the script computed the result but never printed it. Daniel had to wrap the call in a print. After that, `uv run sum.py` printed `11`. *(00:18:44)*

- **Q:** Once the report code has been split into scripts that can be called from the command line, how do those scripts feed the report?
    - **A:** You can call each piece of code in parallel or off to the side. Its output is just the table or image the report needs. The report then reads those outputs in directly. *(00:19:04)*

- **Q:** Why is project code hard to reuse as written, and how does turning it into functions change that?
    - **A:** The code is tied to your group's dataset, for example its column names, so another group's data probably wouldn't work with it. If the code is a function with inputs, you can make it more and more general until others can reuse it. Daniel's example was code that downloads a Kaggle dataset into the raw folder, maybe unzipping it; another group with an API key could reuse it. *(00:16:41)*

## 5. Where scripts meet this week's data validation

*00:19:26–00:21:51*

- **Q:** Why does writing data validation checks fit well with splitting an analysis into scripts?
    - **A:** Data checks don't all happen at once, whether at the start, after cleaning, or before or after model fitting. There are checks at almost every stage of the analysis. Putting checks in separate files, even one file per check, matches that. *(00:20:11)*

- **Q:** What do separate data-check scripts give you as "entry points"?
    - **A:** Each script can be run on its own. You can run them all in parallel, or in an order you choose. *(00:20:35)*

- **Q:** How do separate data-check scripts help a team that works on validation together?
    - **A:** Different people can work on different checks. That avoids a collision over who is responsible for what. *(00:20:46)*

## 6. Scripts that take inputs, and the link to DSCI 524

*00:21:51–00:23:23*

- **Q:** Daniel said he often doesn't write his own analyses as scripts that take inputs. Why not?
    - **A:** His data flow is usually so specific to one dataset that he just runs everything from top to bottom. He said that's okay. *(00:22:24)*

- **Q:** If scripts that take inputs don't always match real-world practice, why does the course teach them?
    - **A:** The course is also building other skills at the same time. Even if this isn't exactly how you'd work on every real project, the skill involved is very useful. *(00:22:24)*

- **Q:** How does refactoring report code into functions in DSCI 522 connect to DSCI 524?
    - **A:** The small functions refactored out of the report could in principle become a Python package, and packaging is the topic of 524. In 524 you start a new package instead of reusing this project's code, but the skills carry over. *(00:22:49)*

## 7. Anatomy of a Python script ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:23:23–00:27:26*

- **Q:** PEP 8 puts imports in a set order: built-in modules first, then installed packages, then the project's own modules. How does that order help someone reading your code?
    - **A:** A reader can quickly tell which packages don't need installing, which do, and which files exist only in this project. You don't have to follow the order, but following these conventions makes it easier to work out what is happening. *(00:24:05)*

- **Q:** Why is an unused import, such as importing `polars` alongside `pandas` but only using `pandas`, more than harmless clutter?
    - **A:** The import makes a reader expect `polars` to be used, perhaps for speed during a transition. When it never appears, they wonder whether they are reading the code wrong. Keeping the imports minimal helps other people read your code. *(00:24:50)*

- **Q:** When Daniel added `import json` to `sum.py`, how did the editor know to flag it as "imported but unused"?
    - **A:** IDEs run static analysis tools that read your code and look for patterns. For `import pandas as pd`, for example, they check whether `pd.` appears anywhere in the file, and warn you if it doesn't. The squiggly line is a cue to delete the import. *(00:26:12)*

## 8. Command-line arguments and modules ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:27:26–00:29:17*

- **Q:** How does the shell command `cd something` illustrate what a command-line argument to a Python script is?
    - **A:** In `cd something`, `something` is a parameter passed into the bash command `cd`, which changes directory. A Python file can take arbitrary inputs from the command line in the same way. *(00:27:35)*

- **Q:** Give the example Daniel used of a command-line script that is useful outside a course project, and explain how such tools are run.
    - **A:** He keeps a file-renamer script whose input is a folder of GoPro footage. It splits each file name at the dash and swaps the two pieces so the files sort properly. You can keep tools like this in a scripts repository on your computer and run them with `uv run python` plus the script name and whatever inputs it takes. *(00:28:01)*

- **Q:** What is the difference between a Python module and a package?
    - **A:** A module is a single `.py` file, like `sum.py`; think of it as a package that is one file. A package is something you install, and it's a bigger thing. *(00:28:42)*

## 9. The `if __name__ == "__main__":` guard ([44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization))

*00:29:17–00:35:44*

- **Q:** Before `sum.py` had the guard, `test.py` ran `import sum` and `11` was printed. Why is that a problem?
    - **A:** Importing a file should give you access to its functions, not do work. Daniel compared it to running `import pandas as pd` and having pandas suddenly start doing things. That isn't something you want. *(00:30:37)*

- **Q:** Explain how the `if __name__ == "__main__":` guard separates importing a file from running it.
    - **A:** It distinguishes running the file as its own script, top to bottom with `uv run python sum.py`, from importing it. Code under the guard runs only when the file is run directly. When it is imported, that code is skipped and you just get the functions. *(00:31:36)*

- **Q:** Why do some Python files have dual purposes, and how does the guard support both?
    - **A:** A file can hold functions you want to import and also run your analysis when called. The guard keeps the importable functions separate from the code that runs when you call the file directly. That is why you see this pattern in Python code. *(00:32:35)*

- **Q:** After the guard was added, `import sum` in `test.py` no longer printed `11`. Is `main` still available from the imported module, and what changed?
    - **A:** Yes. `main` is still there, and you can call it explicitly as `sum.main()`. It just doesn't run as soon as the module is imported. In most cases you want importing to give you only access to the functions. *(00:35:07)*

- **Q:** Why might a bug fix in a module you are importing seem to have no effect, even a new `print` statement you just added?
    - **A:** In a single Python session, once a library has been imported, importing it again does not pick up your edits. Your fix or new `print` simply isn't loaded. Daniel warned that you will run into this a lot in DSCI 524. *(00:34:13)*

- **Q:** Why does Daniel recommend the restart button in Positron or VS Code over a built-in way to reimport a module?
    - **A:** Restarting turns Python off and back on, so the next import gets the new version of your functions. A built-in Python module can reimport something, but then your script ends up holding temporary code, which gets weird. Clicking restart is easier. *(00:34:39)*

## 10. `click` and Python decorators ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:35:44–00:41:52*

- **Q:** Why does `sum.py` need a package such as `click` before you can run `uv run sum.py 1 10`?
    - **A:** You need a mechanism that reads the values typed on the command line and hands them to your code. `click` is a Python package that parses command-line arguments. There are many ways to do this, but the course has settled on `click`. *(00:37:01)*

- **Q:** Why are the command-line values passed into `main` and not into `sum` in `sum.py`?
    - **A:** `main` is the function that runs when the file is called from the terminal, so `main` is what needs the values; they shouldn't be hardcoded. `sum` stays a plain function that anyone can import and use however they like. The name `main` is a convention from C, and it is also the function the guard calls. *(00:37:57)*

- **Q:** What is a Python decorator such as `@click.command()`, and how else could the same thing be written?
    - **A:** A decorator is a regular Python function (technically a callable) that takes a function as input and returns a modified version of it. Writing `@click.command()` above `main` does the same as assigning `new_main` the result of passing `main` to `click.command`. *(00:39:46)*

- **Q:** How does the memoization example show what a decorator does?
    - **A:** A memoization decorator turns your function into a special version that saves every input and output, like a cache. Before running, it checks whether it has seen those inputs and, if so, returns the saved answer. In the same way, `click` modifies `main`, so it takes command-line arguments without you writing the parsing code. *(00:40:48)*

- **Q:** How should you read stacked decorators, and how does Daniel compare this with R's pipe?
    - **A:** You read them from top to bottom: the top decorator is the outermost and the ones below are further in. R's pipe is nicer to read than nested calls that you read from the inside out. Decorators help in the same way, so you don't have to jump around the page. *(00:41:39)*

## 11. Positional arguments with `@click.argument` ([44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python))

*00:41:52–00:45:19*

- **Q:** Before `click` was added, `uv run sum.py` and `uv run sum.py 1 10` both failed with `NameError: name 'num1' is not defined`. What does this error mean?
    - **A:** `main` called `sum(num1, num2)`, but nothing had defined `num1` yet. The `1 10` typed on the command line didn't help, because nothing read those values in. Daniel noted the mechanism "doesn't exist" yet, and that was `click`'s job. *(00:36:14)*

- **Q:** How does `click.argument` connect what the user types on the command line to variables inside `main`?
    - **A:** Each argument declares an input and names the internal variable it becomes, such as `num1` and then `num2`. Position decides which is which: the first value becomes `num1` and the second `num2`, like taking items `[0]` and `[1]` from the command-line arguments. `click` sets those variables for you. *(00:42:16)*

- **Q:** Why give each argument `type=int`?
    - **A:** The type tells `click` what kind of value to expect from the user. With `type=int`, it knows each input should be an integer. *(00:42:27)*

- **Q:** With the decorators in place, `uv run sum.py 1 10` failed with `TypeError: main() got an unexpected keyword argument 'num1'`. What does the error mean, and what fixed it?
    - **A:** `click` was trying to pass `num1` into `main`, but `main` had been defined without parameters. That part is normal Python: the function itself has to take the parameters it is given. Defining `main(num1, num2)` fixed it, and the command printed `11`. *(00:43:39)*

- **Q:** For this week's project scripts, why is it acceptable for 50 lines of cleaning code to be a single function?
    - **A:** You don't have to break the code down to one function per operation. Here you are writing cleaning and processing code, not a package. Just make sure each block is one function. *(00:44:43)*

## 12. Named options and multi-line commands ([44.3 Positional arguments vs options in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python))

*00:45:19–00:50:26*

- **Q:** Compare named options with Python keyword arguments. Why does Daniel often prefer options for his own scripts?
    - **A:** Some people write every Python call with keyword arguments so it's clear what each piece means. Daniel does this himself. Options do the same for a command: there is no way he'll remember what each position means. *(00:45:42)*

- **Q:** Why are labelled inputs such as an input path and an output path easier to work with than bare positional values?
    - **A:** You probably know what each value means while you're writing the script. Your teammate, or you a day later, may not. The labels are hints that help you read the command quickly and reorient yourself. *(00:47:08)*

- **Q:** After `sum.py` switched from `click.argument` to `click.option('--num1', type=int)`, the old `uv run sum.py 1 10` failed with "Got unexpected extra arguments (1 10)". What does this mean?
    - **A:** The script now expects named options, so `click` doesn't know where to put two bare values. The inputs have to be named on the command line, as in `uv run sum.py --num1=1 --num2=10`, which returned `11`. Daniel noted that the switch "is going to break" the old call. *(00:47:54)*

- **Q:** How does a backslash at the end of a line change what Bash does?
    - **A:** Normally Bash treats a new line like the REPL does: here's the code, run it. A trailing backslash says the command continues on the next line despite the new line. Python has no equivalent. *(00:49:10)*

- **Q:** Why might a README write `uv run sum.py --num1=1 --num2=10` across several lines with backslashes?
    - **A:** Inputs such as folder paths can be really long. One parameter per line is easier for a human to scan: here's the file, here's the first parameter, here's the second. You'll see this often in READMEs and long `docker run` commands. *(00:49:31)*

## 13. How to split up the data validation checks

*00:51:31–00:55:09*

- **Q:** Why is it fine to turn your scripts into functions while refactoring this week?
    - **A:** Next week's work asks for functions anyway. Doing it now can make the refactor a little easier. *(00:51:35)*

- **Q:** Compare one data validation script that does every check with separate files for each type of check. When can the checks run in each case?
    - **A:** With everything in one script, the whole script has to run at the end, after the duplicates are dropped, the data filtered and any pre-processing done. With separate files, you can run a check right after the step it checks, for example straight after cleaning. More pieces give you more control over when and where checks run. *(00:52:46)*

- **Q:** Why do you want a data check to run right after its step instead of at the end of a long analysis?
    - **A:** If something fails, you find out quickly. You don't want an analysis that takes a day, such as a neural net, to finish before you learn you forgot to drop duplicates. Or that you loaded the toy example dataset with the wrong number of rows and columns. *(00:53:59)*

- **Q:** Summarize the options between one validation file and one file per check, and what each trades off.
    - **A:** One file is valid and probably easier. It is harder to collaborate on, and writing five functions in one file is also hard. Two files, one before data cleaning and one after, is a middle ground. One file per check lets each person take care of their own checks. *(00:54:44)*

## 14. Saving intermediate objects ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*00:55:09–01:01:24*

- **Q:** Why save a fitted scikit-learn model with `pickle` or `joblib` instead of refitting it in each script that needs it?
    - **A:** If the model takes an hour to fit, you don't want to rerun it and wait an hour just to fix a typo in a figure. Saving it means later steps load the model and don't refit it. *(00:56:13)*

- **Q:** Writing a cleaned CSV only to read it straight back in before model fitting can seem odd. Why is it a good habit?
    - **A:** After any milestone step in the analysis, save its output so the next step reads it back in. Analyses take time, and you don't want to wait 20 minutes to re-clean the data just to redo a train/test split. Here "milestone" means a step in the analysis, not a course milestone. *(00:56:47)*

- **Q:** Compare CSV, pickle and parquet as formats for saving tabular data.
    - **A:** CSV is probably the most flexible format for a table. Pickle can be read and written a bit faster in Python. Parquet is another tabular format that also works across languages. *(00:57:30)*

- **Q:** How does saving a cleaned dataset let Daniel use more than one language in an analysis?
    - **A:** He thinks in `ggplot2` and can't think in other plotting libraries. He saves the clean data as a CSV, a database file or parquet, then loads it in R just to make the figure. *(00:58:07)*

- **Q:** How does writing intermediate objects explain the `data/raw` and final folders that milestone 1 asked for?
    - **A:** Saving intermediate objects is why the project has that folder structure. You might add a folder in the middle for intermediate files saved during the analysis. The structure is flexible enough to be as modular as your project needs. *(00:58:32)*

- **Q:** Why is it fine for a script to generate several intermediate datasets, and where should they live?
    - **A:** Those files should usually be ignored, so they stay on your computer and not in the repository. Separate outputs, such as one dataset for k-nearest neighbours and one for logistic regression, let the analysis run in parallel. Scripts such as `glm.py` and `tree.py` can run at the same time in two terminals, and each stays smaller. *(00:59:40)*

## 15. One script per figure or table, and choosing file formats ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:01:24–01:05:22*

- **Q:** Daniel gives each big figure or table its own script. Why must that script start by loading a saved dataset?
    - **A:** The script is self-contained: all its code exists to generate that one figure or table. Its first job is to load the data relevant to that artifact. This only works if the earlier milestone step saved its output somewhere. *(01:01:56)*

- **Q:** How does a separate figure script make it easier to change the figure?
    - **A:** If the font is too small, or new findings mean the title must change, you go straight to that one file and regenerate the figure. You don't have to rerun the rest of the analysis, assuming the data hasn't changed. *(01:02:41)*

- **Q:** How do separate figure and table scripts help a team split its work?
    - **A:** One person can make a figure as pretty as possible, or match a colour or brand guideline, by working in that one file without affecting the rest of the code. Table theming, for example with `great_tables`, can run to hundreds of lines. Keeping it in its own script compartmentalizes that work. *(01:03:04)*

- **Q:** Why can CSV files be a problem for text data, even though they are the most common format?
    - **A:** Commas inside the text can be read as separate items, which is why Daniel has sometimes used tab-separated files. User-generated text can contain line breaks. Since each line of a CSV is supposed to be a new row, those breaks split rows and cause read problems. CSV parsing is complicated, which is why `read_csv` has so many options. *(01:04:45)*

- **Q:** Why has Daniel saved data as Excel files when he never planned to open them in Excel?
    - **A:** When the data contains user-generated text, Excel knows how to keep each value inside its cell. That saves him from dealing with messy human input. The data format you choose will depend on the data you work with. *(01:05:14)*

## 16. Configuration files ([42.4 Configuration files](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files))

*01:05:22–01:07:58*

- **Q:** What habit suggests that your project should use a configuration file?
    - **A:** If you find yourself editing a script just to tweak numbers, such as setting max iterations to 50, that usually means you should have a configuration file. You can put model hyperparameters in your own `config.yml` and read them with a YAML package. *(01:06:21)*

- **Q:** How does a configuration file help both you and other people working on the project?
    - **A:** It makes values easier to change, and it makes it easier for others to know what's happening. Daniel compared it to a Quarto YAML file: managing each setting in its own file would be messy, so top-level configuration files are a useful way to set things. *(01:06:39)*

- **Q:** Daniel once listed the models he was fitting, such as a tree model and a GLM, in a configuration file. Why was that easier to hand to someone else?
    - **A:** The configuration file documented each model's short name and parameters, and the code handled the rest. Someone new could read that file, which is far friendlier than a five-thousand-line Python file that fits all the models. *(01:07:37)*

## 17. The report should only read saved outputs ([42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts))

*01:07:58–01:11:48*

- **Q:** Once your scripts save the figures and tables, why should fixing a typo in the report take only a few seconds to re-render?
    - **A:** The report only reads saved images and tables back in, so little or no code runs when you render it. You don't have to run the whole analysis again. If the analysis took an hour, you don't want to wait an hour after a small typo fix. *(01:09:52)*

- **Q:** Why is it fine to save so many outputs just so the report can read them?
    - **A:** Disk space is relatively cheap. All the report should do is read things in: here's where the image is, here's where the table is. *(01:10:22)*

- **Q:** Which kinds of code are still acceptable inside the report, and which are not?
    - **A:** Loading a dataset for an inline calculation is fine. So is writing `great_tables` code in the report to make a prettier table. Refitting a model to get a confusion matrix is not: if it takes an hour, save the results and load only what you need. *(01:11:18)*

- **Q:** How does the idea of reading saved outputs apply to presentations?
    - **A:** If a presentation involves heavy computation, separate the computation from the presentation. Otherwise, make sure the computation it does is fast. *(01:11:36)*

## 18. Table packages and updating the README

*01:11:48–01:16:24*

- **Q:** Why does a README that only says `uv run quarto render` stop working after this week's refactor?
    - **A:** The code that produced the report's figures and tables has moved into scripts. Rendering alone won't work, because those outputs have to be created first. The instructions become a sequence: run the scripts, such as `get_data.py`, `clean_data.py` and `analyze_data.py`, with `uv run`, then render the report. *(01:13:19)*

- **Q:** How can you check that your README's run instructions are actually correct?
    - **A:** Make a fresh clone of the repository. Copy and paste the README's commands and run them, and check that the report still renders. *(01:15:24)*

- **Q:** If the report should look essentially the same after this week, what is the point of the refactor?
    - **A:** You're only moving pieces around into smaller files. That helps collaboration: a fix is a fix in a smaller file, and the work is easier to split between people. For reproducibility, the output shouldn't change, because you're only refactoring code. *(01:15:42)*

---

- prompt: prompt-recall-2-understand.md @ 65eb21c
- prompt-hash: 17df43f38e78
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ 899ee1ffe22b, links and section references removed
