[](plaud://image?type=summaryCard&id=c_01a24320cc817777a80d7aecc258d069)

[](plaud://highlight-card?title=Highlight%20Summary&detail=Detail)

**A class lecture by Daniel Chen for students** used a Quarto report to demonstrate how to build, render, and refactor a reproducible analysis. The central lesson was to separate costly computations into smaller steps and make their inputs, outputs, and execution order clear.

## Repository template and first render — start with a deliberately incomplete project

The repository in Slack is the starting point for group projects or individual assignments. Its Quarto file is a placeholder, and the first exercise was to copy the template, clone it locally, and try to render the report.

- **Template, not fork**: Daniel created the repository from his GitHub account using the “use as template” option. A template can pre-populate a folder structure and can be used with one’s own repositories; a fork is generally for collaborative software development.
- **Initial project state**: The repository is sparse and is not yet configured as a Python project. The report is intentionally incomplete, so the first render fails with missing packages, including Jupyter.
- **First render attempt**: The command shown was `uv run quarto render report.qmd`. A Python project may need `uv run`, unlike some R-based projects, where `quarto render` may be enough.

## Python environment setup — declare dependencies before rendering

The failed render showed that the repository needed an environment definition and its dependencies. Daniel set it up with UV, while noting that the appropriate environment manager can depend on the workplace.

- **Environment tools**: The class uses UV for Python. Conda, Pyenv, and Pixi are other tools for managing Python installations and environments; UV is not the only option.
- **Project configuration**: Initializing the project with UV creates `pyproject.toml`. Running `uv sync` before listing dependencies is not enough: the project must declare the packages its report needs.
- **Dependencies**: The example uses Palmer Penguins. Depending on the analysis, a project might use pandas, a data-validation package, and a machine-learning library. Daniel said scikit-learn appeared to be common in the class, while statsmodels could serve for the example as well.
- **Version constraints and lock file**: The dependency setup includes a Python version and package requirements. Daniel noted that the default `>=` constraint has implications, which students would study more formally in course 524. After dependencies are added, `uv sync` creates a lock file and installs packages from it. The lock file records the full dependency chain, not only the packages listed directly.
- **Local and container environments**: The virtual environment is created locally, but Docker installs packages in a different location because of environment-variable handling during the build. Daniel pointed students to the notes for the reason behind that choice.
- **Rendered output**: With the environment set up, the report rendered to both PDF and HTML. The output settings in the document can specify default formats; passing a format flag on the command line overrides that setting. A table of contents can also be enabled for the PDF.

## Quarto publishing features — control styling, references, and citations

The report demonstrated features for presenting technical work and linking readers to its sections, figures, tables, and sources. Daniel described Quarto as a technical publishing platform.

### Output styling and cross-references

- **Brand settings**: A `brand.yaml` file can specify colors, logos, and fonts, applying them to much of a Quarto document. It can reflect personal or company brand guidelines.
- **Section labels**: Cross-reference labels for sections must use `sec-`, not `sec_`. The label lets Quarto generate section numbers and references automatically, so adding material earlier does not require manually renumbering later sections.
- **Label syntax**: Cross-references use `@` followed by the label. The required prefixes include `sec-` for sections, `fig-` for figures, and `tbl-` for tables. Daniel also noted that equations can use `eq-` in some courses.
- **Spaces in labels**: A section label can be written explicitly, but spaces can break it. The exact prefix and label structure matter to Quarto.
- **HTML anchors**: Section labels also create anchors in HTML. A link to an anchor can open the page at the specified section rather than only at the top.
- **Figure and table references**: A code chunk needs a label as well as a caption. The `fig-` or `tbl-` prefix tells Quarto which kind of reference to generate. Quarto supplies the number; the author supplies any surrounding wording or parentheses.
- **Clickable references**: HTML references can link to the referenced part of the document. Some HTML output also shows a preview when a reader hovers over a reference.

### Bibliography and citation format

The example bibliography included sources for the Palmer Penguins dataset, pandas, matplotlib, and scikit-learn. Daniel said students did not need to cite every package; the examples showed how the system works.

- **BibTeX entries**: The reference file uses BibTeX entries, which begin with a type such as `article` or `web`. Google Scholar can provide a BibTeX citation to copy, and missing metadata can be filled in.
- **Citation keys**: Each entry has a key, which must match the key used after `@` in the report.
- **Bibliography placement**: The document identifies its bibliography file and includes a reference section where the citations should appear. Explicit placement gives more control when a report has appendices or other material after its main text.
- **Citation styles**: Quarto can apply styles such as MLA or Chicago from the BibTeX source instead of requiring manual edits to each citation. The rendered form can vary to meet a publication’s rules, including author-year or numbered citations.

## Inline code and saved results — keep report values tied to computation

Hard-coding a result can leave a report out of date when the data changes. Quarto can instead run code inline and insert its output into a sentence.

- **Inline code**: Single backticks mark code in Markdown. With a language specified in curly braces, Quarto can run inline R or Python code, as well as Observable JavaScript or other configured languages.
- **Formatted values**: A report can insert a result such as an AUC score directly from code and format it, for example, to two decimal places. Python can use an f-string for this purpose.
- **Reusable variables**: A report runs from top to bottom, so values needed early in the document may need to be computed beforehand and loaded. Daniel described saving and loading variables, including with pickle, as one way to make those values available.
- **Use saved results selectively**: The class takes this approach further than practice may require. Daniel cautioned against saving trivial values that can be calculated easily and against putting expensive work, such as full cross-validation, in the report itself.
- **Large data**: A report may need summary tables rather than a very large dataset. A separate script can create and save a summary table for the report to load.
- **Faster revisions**: Separating the analysis from the report means a small edit, such as fixing a typo, need not rerun a long computation. A report should render from the results it needs, not repeat costly work unnecessarily.

## Child documents and includes — split text and reuse it

Quarto includes let authors divide a large document into smaller files or reuse the same text in multiple places. Daniel said his own approaches to headers were not always consistent, so whether to put a header in an included file is a matter of preference.

- **Why split a document**: Smaller files can make a long report easier to navigate and can help collaborators avoid merge conflicts. They also let people focus on one section rather than editing a large file.
- **Include behavior**: A Quarto include inserts the contents of another file into the main document. If text is moved into an introduction file, for example, the main report can include that file so the rendered report still contains the introduction.
- **Working directory and paths**: An included file is copied into the main document before rendering; Quarto does not render that file independently and then insert its output. Relative paths in included code therefore resolve from the main document’s working directory, not from the included file’s folder. A complicated folder structure can make paths harder to manage.
- **YAML headers**: An included file’s YAML header is copied into the main document too. Daniel cautioned that the result can vary when the main document already has its own YAML settings.
- **Reused text**: The same include mechanism can keep a README and a website’s front page identical. It can also keep a schedule consistent across a slide deck and website pages: edit the schedule in one file, and the included versions update when rendered.

## Project root and working directory — run commands from a consistent location

Once scripts and reports live in different folders, the team needs a shared understanding of where commands run. Daniel recommended using the project root as the standard starting point.

- **Working-directory risk**: Running a report from its own folder may work while everything is contained there. Once files are spread across folders, changing directories for every command can make paths and execution harder to track.
- **IDE and notebook behavior**: IDE buttons may guess the working directory, and a Jupyter notebook can use the folder where its file sits. Moving files into a new structure can then affect paths.
- **Command-line execution**: Running commands from the terminal provides a consistent working directory. A notebook can be rendered to PDF or HTML from the command line without changing file paths to match where the notebook is stored.
- **Quarto project file**: An `_quarto.yml` file marks the project root. Quarto then treats that location as the starting point for commands and file paths, even when materials are in subfolders. For this example, a project configuration with a default project type—or an empty Quarto YAML file—can be enough.
- **Render controls**: Render and preview buttons can be convenient, but they may fail in more complex folder structures or behave differently from command-line runs. Daniel recommended documenting the commands and running them from the repository root.
- **Project continuity**: A project’s consistent working directory matters because scripts will save and load files. It gives everyone the same basis for locating those files.
- **Optional website setup**: A bonus exercise in milestone four could turn the project into a website rather than a single document.

## Analysis scripts and data pipeline — connect each step’s inputs and outputs

Daniel used the report to demonstrate how to move analysis code into smaller scripts. The report’s final content can stay the same even as the work that produces it becomes modular.

### Script structure and pipeline order

- **Analysis stages**: A project may retrieve data, clean it, visualize it, fit a model, and report results such as R-squared. The demonstration model did not use a train-test split; Daniel said he kept it simple to reduce the code.
- **Separate scripts**: One script can retrieve data and another can clean it. An exploratory-data-analysis script can hold exploratory work that may be useful later, even if it does not feed directly into the final report.
- **Command-line interface**: The example used Click to define a command with an output option. The main function receives that output path and writes the result. The CSV export sets `index=False` to avoid an unwanted index column.
- **Input and output handoff**: A script reads its input, performs its step, and saves an output for the next script. The example retrieves a penguins CSV, then has a cleaning script read that file and write a cleaned CSV.
- **Run order**: Once the penguins code is removed from the report, rendering it directly fails because the `penguins` variable is no longer defined. The data-retrieval command must run first, the cleaning command next, and the report after that.
- **Pipeline flexibility**: A step can have one input and several outputs, such as figures. Outputs can be individual files or an output directory. Some exploratory work may only generate a report and need no saved data output.
- **Cleaning scope**: A cleaning script can drop missing values or retain only needed columns. Complicated cleaning can stay in one script, with a raw dataset as input and a cleaned dataset as output.
- **Different analysis branches**: A project may create one cleaned dataset for exploratory analysis and another for model preprocessing. Later changes to the cleaning code can regenerate the dataset needed downstream.

### Naming, documentation, and report inputs

- **Execution order in filenames**: Numbered scripts, such as `01 get data` and `02 clean data`, make the intended order easier to see. The README should also document the order in which commands run.
- **Shell completion**: Numbering can make tab completion faster. Daniel said typing a short prefix such as `01` and pressing Tab can fill in the rest of a filename.
- **Report inputs**: The report should load only the data it needs, such as a precomputed smaller table, rather than repeat all of the analysis. Simple calculations, such as value counts, may be fine to run in the report.
- **Debugging and collaboration**: Smaller scripts make it easier to find code, test it interactively, and ask a collaborator to work on one file. That can reduce merge conflicts when people are editing different parts.
- **Separate reports**: A project can use the same cleaned or pre-cleaned data for a main report and a separate report, such as one focused on missing data.

### Storage choices and computation costs

- **File formats**: The class examples use CSV, but other projects may use Parquet for large files, pickle for some data such as dictionary-valued columns, or pickle/joblib objects for fitted models.
- **Intermediate data**: A project may keep original, working, and final data in separate folders, with an intermediate folder when useful. Names and folder structures can vary. Intermediate outputs used only to save time can be deleted and recreated.
- **Database option**: Flat files can be replaced with database tables. A project might use temporary or intermediate database tables, while retaining fully cleaned data in a database for the model.
- **Downstream reruns**: A computational pipeline makes dependencies clearer. If the model changes, the model step and later steps can run again without repeating data cleaning. In a monolithic report, a small model edit may rerun all earlier work.
- **Iteration time**: Separating costly work can help even when a step takes only about 30 seconds, because repeated waits slow experimentation. Saved intermediate results act as a cache or precomputed version.
- **Small, focused units**: Daniel compared this approach to splitting Git’s older `checkout` command into `switch` for branches and `restore` for files. The principle is to give each function or script a clear, limited job.

## Data validation and computational graphs — check stages and run independent work

Breaking analysis into steps also makes it possible to validate data at different points and to identify work that can run independently. Daniel linked this to workflow platforms and to directed acyclic graphs, or DAGs.

- **Checks at each stage**: A project can check the retrieved data before cleaning, then check the processed data afterward. Daniel gave row-count checks—“334 or 344 rows”—as an example, followed by a check that no missing values remain after cleaning.
- **Parallel work**: Separate scripts can run in different terminals. For example, data-validation checks could run while a model is fitting. Workflow tools can automate this kind of parallel execution.
- **Graph structure**: A computational graph shows which step follows another and where work branches. If one node changes, only the downstream code needs to rerun; independent branches may run in parallel.
- **Analogy to Git**: Git branches represent parallel lines of work; in an analysis graph, branches can represent parallel computations. DAGs also appear in Git’s file history, though the lecture focused on their use in analysis.
- **Final command guidance**: Because the project now needs several commands to prepare data before rendering, the README must describe the sequence rather than give only a single render command. The commands should run from the repository root; moving between folders with `cd` can lead to different commands and working directories.
- **Trade-off**: More commands are needed when work is split across files, but each piece is smaller and easier to revise. Daniel said the lecture had not yet covered the details of folders and subfolders, making a shared understanding of the root directory especially important.
