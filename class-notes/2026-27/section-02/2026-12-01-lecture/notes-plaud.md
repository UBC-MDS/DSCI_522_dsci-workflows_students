[](plaud://image?type=summaryCard&id=c_01a232bf3b7f7c248574c69ae0c36765)

[](plaud://highlight-card?title=Highlight%20Summary&detail=Detail)

**A programming-class lecture by Daniel Chen, with student questions** covered Python modules, command-line tools, data validation, and how scripts connect to Quarto reports. The week’s work applies those skills to students’ existing analyses.

## Python environment and starter module — set up `sum.py`

The opening example used a small Python module to review virtual environments and package installation.

- **Repository setup**: Clone the repository and open its folder. The first task was to create a Python virtual environment, install Click, and make a `sum.py` file with a function that returns `x + y`.
- **Project initialization**: `uv init --bare` creates fewer files and, in this example, only creates `pyproject.toml`. The `--bare` flag is not needed in every project.
- **Adding Click**: Click can be added by editing `pyproject.toml` or by running `uv add click`. The command edits the file, finds the current package version, and creates the virtual environment. Leaving a package version blank can select the latest version when the command runs; specifying a version gives more control.
- **Locking dependencies**: `uv sync` is the documented way to start from the beginning. It also creates a `uv.lock` file, helping ensure the project’s dependencies are loaded consistently.
- **Environment selection**: Check that Positron is using the project’s environment. Opening an empty repository does not necessarily activate it; if the displayed path is wrong, Python code may run in a different environment than expected. The demonstrated terminal commands begin with `uv`.
- **Different languages**: R can use its `.Rprofile` file to activate an environment automatically. Languages handle virtual environments differently, so check which environment is active.

## Quarto refactor — separate analysis code from the report

The weekly assignment is to move code out of the single Quarto document and into scripts. The report should remain essentially the same; the code is being reorganized into smaller pieces.

- **Why reduce the report**: A quarterly report may contain nearly as much code and code comments as prose, even if its requested output is only a table and a figure. Removing code makes the document easier to navigate when readers only need the report text.
- **Easier maintenance**: Separate the code that generates a table or figure from the report. If that output needs a change, its code is easier to find and adjust without searching through the whole document.
- **Fewer collaboration collisions**: Keeping code and prose in separate files makes it easier for multiple people to work on different parts. Even an informal division of work can lead to merge conflicts if someone adds a line, comment, or typo fix in the same document.
- **REPL and scripts**: In a REPL, code is sent to the interpreter a piece at a time, such as with Shift-Enter or Control-Enter. A script usually runs from top to bottom when called, much like rendering a report runs its code from top to bottom.
- **Reusable functions**: Code written for one group’s dataset may depend on that dataset’s column names and may not work on another dataset. Turning a block of work into a function makes it possible to generalize it by supplying inputs. For example, a function could download a Kaggle dataset into a raw-data folder, with an API key supplied separately; the download may also require unzipping a file.
- **Keep the scope practical**: Scripts can be called from the command line and can take inputs such as a dataframe name, column name, or dataset path. Daniel noted that he often runs a specific analysis from top to bottom instead, but described scripting as a useful skill and preparation for Python packaging in class 524. Students do not have to use the same project in that class.

## Python modules and imports — separate reusable code from execution

A module is a single `.py` file that can be imported into another script. A file can also run as a script, so the code that should execute on a direct run needs to be separated from its reusable functions.

- **Module layout**: General documentation can come first, followed by imports. The PEP 8 convention is to list Python built-ins first, installed packages next, and project-specific modules last. Following that order helps readers see which dependencies are built in, installed, or local to the project.
- **Unused imports**: Keep the import list minimal. An unused import can make readers wonder whether code is missing; IDE linters can flag imports that are not used, such as a package name that never appears in the file.
- **`main` and the guard**: A `main` function can hold the code to run when the file is invoked directly. A guard distinguishes that direct run from an import: importing the file exposes its functions without automatically running the analysis. The same file can therefore serve as both an importable module and a script.
- **Import behavior**: In a running Python session, importing a file again does not necessarily load edits made to it. Restart the Python session in Positron or VS Code before importing the updated code. Daniel advised using the restart button rather than relying on a built-in reimport mechanism that can leave temporary code in the script.
- **Small command-line tools**: A scripts repository can hold useful tools for a computer. Daniel described a file-renaming script for GoPro footage that rearranges parts of filenames so they sort properly; such a tool can be called with `uv run python script` and the required inputs.

## Click command-line inputs — pass values to `main`

Click provides a way to parse command-line arguments and pass them into a Python function. The lesson’s `sum.py` example showed how the same function could be used from a REPL, imported by another file, or run from the terminal.

**From REPL to command line.** The `sum(x, y)` function can be called interactively, such as with `1` and `2`. To run it from the terminal, the script must print the result. The eventual goal is to call the report’s analysis code separately and have it write the table or image that the report then reads in.

- **Click decorator**: `@click.command` modifies a function so Click can handle command-line inputs. Daniel described a decorator as a regular function that takes a function as input and returns a modified function. Decorators are read from the outside in; Python uses them to apply behavior without requiring users to write their own callable.
- **Arguments and types**: For the sum example, Click needs two integer inputs, mapped to variables such as `num_one` and `num_two`. The function itself must accept those parameters. Click passes the first command-line value to the first variable and the second value to the second variable.
- **Assignment examples**: A script might accept a path to raw data, or a first script might download a dataset from a fixed URL and a later one might accept the path to that downloaded file. A cleaning function may contain a substantial block of code; for this class, each block should be one function, but it does not need to be split into one tiny function per operation.
- **Named options**: Click options make inputs explicit in a command, which can help users understand commands with multiple file paths. For example, labeling an input path and an output path can make a command easier to read later or for a teammate to understand.
- **Documenting long commands**: A backslash at the end of a Bash line tells the shell that the command continues on the next line. This can make long commands easier to read in a README, especially when paths are long. The same convention is useful in lengthy commands such as `docker run`.
- **This week’s Click work**: Click’s `argument` and `option` patterns make up most of the command-line work for the week. Students can turn scripts into functions during the refactor, which will also prepare them for next week’s work.

## Data validation — choose when checks run

Students will write **ten data checks this week**. The checks can live in one script or several; the number of files determines how much control there is over when and where the checks run.

**One file or several.** A student asked during the break whether to use one file per check or put everything in one validation script. Daniel said both approaches are acceptable. One file is simpler, while separate scripts can make it easier to run a check immediately after the step it tests.

- **One validation script**: With all checks in one file, the whole script may need to run at the end of the analysis. This can mean cleaning or filtering the data before running checks for duplicates.
- **Multiple scripts**: Separate checks allow a team to run a check at a specific point, such as immediately after cleaning. A split could have checks before and after cleaning, or another grouping that fits the analysis.
- **Why check early**: If an analysis takes a long time, checking only at the end can waste that time. A check run soon after a relevant step can expose problems quickly, such as failing to drop duplicates or loading a toy dataset with the wrong number of rows and columns.
- **Team division**: Separate files can help multiple people share the work. Writing five functions in one file may also be difficult to coordinate, so teammates can divide checks by file if that works for them.
- **Repeated data loading**: The same raw dataset can be loaded in several scripts. For example, separate scripts can check the number of rows and whether the columns match a list; loading the same data more than once is acceptable.
- **Validation packages**: Students may use Pandera, Point Blank, or a mix of packages, provided their work covers the required checks.

## Intermediate files and analysis outputs — save costly steps

A student asked whether a script should save a final model as a pickle file and load it later. Daniel said saving intermediate objects can avoid repeating expensive work, and the appropriate format depends on the object and the project.

- **Model objects**: Pickle and joblib can save scikit-learn objects; joblib is also documented in scikit-learn’s documentation. Saving a model is useful when fitting it takes a long time and a later change only affects a figure.
- **Data between steps**: A typical class workflow may read a CSV, clean it, save the clean data as another CSV, and read that file before fitting a model. This avoids repeating time-consuming cleaning when only a later step needs to be rerun.
- **Formats**: CSV is flexible and common for tables. Pickle can be faster for Python to read and write; Parquet can store tabular data across languages. R objects can be saved as RDS files using `saveRDS` and loaded with `readRDS`.
- **CSV limitations**: CSV parsing has many options because it can be complicated. Commas in text can cause trouble, and newlines in user-generated text can break row handling. A tab-separated file may help when text contains commas; Excel can be useful when human-entered text contains newlines.
- **Intermediate files**: The project’s raw/original and final data folders provide places for data at different stages. A project may also have intermediate files that are temporary products of the analysis. Daniel said those files can be ignored by version control so they remain local to a user’s computer.
- **Avoid accidental overwrites**: A script may overwrite an output file. An `if` statement can prevent rewriting an existing file, or a date can be added to the filename.
- **Parallel work**: Saving different intermediate datasets can support separate analyses, such as data prepared for k-nearest neighbors and logistic regression. Tree-based and GLM analyses can also use separate scripts and run in separate Python terminals, with either different or shared input datasets.
- **Separate figure and table scripts**: A script for a particular figure or table should load the relevant dataset and contain the code needed to create that output. Then a change to a title, font size, findings, or styling can be made without rerunning unrelated analysis, assuming the data has not changed.
- **Table rendering**: Tables can be styled with code in a report, but styling alone can require hundreds of lines. Python has Great Tables; R has GT and `kable`. The packages turn a dataframe into a formatted table.

## Configuration files — keep changeable settings visible

A YAML configuration file can hold project settings that code reads through a YAML package. Daniel presented this as an available approach, not a class requirement.

- **Model settings**: A configuration file can list model names and parameters, such as a tree model and a GLM, so readers can see which models are being fit without searching through a large Python script.
- **When it helps**: If someone repeatedly edits a script just to change values, a configuration file may make those values easier to adjust and understand. It can also help keep high-level settings organized, as with settings in a Quarto YAML file.
- **Optional tool**: Daniel said he had not seen students use configuration files in recent years, but noted they are available for projects that benefit from them.

## Quarto reports and README — render saved outputs

Once analysis code is outside the report, the report should read saved images and tables rather than rerun costly processing. Students also need to update the instructions for running the project.

- **Report outputs**: Analysis scripts should save figures and tables, and the report should read them in through Markdown, HTML, or Quarto image syntax. A report may still load data for an inline calculation or build a table, but it should minimize data processing.
- **Faster rerendering**: If a report change is only a typo, rendering should take seconds rather than rerunning an analysis that could take an hour. Save expensive results and load only what the report needs.
- **Presentations**: The same separation can apply to presentations: keep expensive computation separate from the presentation, unless the computation runs quickly.
- **README commands**: Update the README because rendering the report alone will no longer run all the analysis. The instructions may first run scripts to get, clean, and analyze data, then render the report with `uv run quarto render` and the report path.
- **Check from a fresh clone**: Clone the repository into a fresh location, follow the README commands, and check that the report renders. At the end of the week, the report’s content should be essentially unchanged, though students may improve its appearance. The refactor is intended to make collaboration easier and leave the output reproducible.

## Action Items

**@students (students)**

- [ ] Move the Quarto document’s code into scripts, with each code block organized as a function [](plaud://source?type=summary&fileId=f_b647a7b396984d2cac16bf2d51113d73&start_time=747360&end_time=773580&displayLabel=1&transcriptType=polish), this week.
- [ ] Write ten data checks and organize them in one or more scripts [](plaud://source?type=summary&fileId=f_b647a7b396984d2cac16bf2d51113d73&start_time=1190060&end_time=1200220&displayLabel=2&transcriptType=polish), this week.
- [ ] Update the README with the commands needed to run the scripts and render the report, this week.
- [ ] Test the README instructions from a fresh repository clone and check that the report renders, this week.
