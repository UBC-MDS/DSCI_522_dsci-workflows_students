# Course materials: 2026-12-03 lecture

## Links

- Demo repository: <https://github.com/chendaniely/2026-12-03-quarto-pipelines>
  - [`report.qmd`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/report.qmd) and [`intro.qmd`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/intro.qmd)
  - [`references.bib`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/references.bib)
  - [`_quarto.yml`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/_quarto.yml)
  - [`get_data.py`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/get_data.py) and [`clean_data.py`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/clean_data.py)
  - [`pyproject.toml`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/pyproject.toml) and [`uv.lock`](https://github.com/chendaniely/2026-12-03-quarto-pipelines/blob/main/uv.lock)
  - [Commits](https://github.com/chendaniely/2026-12-03-quarto-pipelines/commits/main)
- Textbook, *Reproducible and Trustworthy Workflows for Data Science*:
  <https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/>
  - [45 Reproducible reports: Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html)
    - [45.1 Reproducible reports vs What You See Is What You Get (WYSIWYG) editors](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#reproducible-reports-vs-what-you-see-is-what-you-get-wysiwyg-editors)
    - [45.2 Introduction to Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#introduction-to-quarto)
    - [45.3 Anatomy of a Quarto document](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#anatomy-of-a-quarto-document)
    - [45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents)
    - [45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter)
    - [45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies)
    - [45.7 Figures](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#figures)
    - [45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables)
    - [45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code)
    - [45.10 Code chunk execution options](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#code-chunk-execution-options)
    - [45.11 A helpful hint for successfully working with Quarto documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#a-helpful-hint-for-successfully-working-with-quarto-documents)
    - [45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories)
    - [45.13 Strategies for collaborative writing with Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#strategies-for-collaborative-writing-with-quarto)
  - [47 Data analysis pipelines with scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html)
    - [47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines) (its opening, up to the shell-script exercise)
- Not reached in class (next class; their text is in `materials-next-class.md`):
  - [47.1 Data analysis pipelines: the shell-script exercise](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#set-up-instructions) (`run_all.sh`)
  - [47.2 Discussion](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#discussion)
  - [48 Data analysis pipelines with GNU Make](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html)
    - [48.1 GNU Make as a data analysis pipeline tool](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#gnu-make-as-a-data-analysis-pipeline-tool)
    - [48.2 Makefile structure](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#makefile-structure)
    - [48.3 Structure if you have multiple targets from a scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#structure-if-you-have-multiple-targets-from-a-scripts)
    - [48.4 Finish off the Makefile!](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#finish-off-the-makefile)
    - [48.5 PHONY targets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#phony-targets)
    - [48.6 Improving the Makefile](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#improving-the-makefile)
    - [48.7 Pattern matching and variables in a Makefile](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html#pattern-matching-and-variables-in-a-makefile)

## About these materials

What this lecture worked from: the class's demo repository, and textbook chapters from
*Reproducible and Trustworthy Workflows for Data Science*
(<https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/>),
as published on 2026-12-04. Each textbook heading links to its published section.

The syllabus lists chapter 45 (reproducible reports with Quarto) for lecture 6, and
chapters 47 and 48 (data analysis pipelines with scripts, then with GNU Make) for
lecture 7. This lecture covered chapter 45, then started lecture 7's topic: the opening
of 47.1, moving a report's code into scripts that save what the report reads. The
instructor counts all of chapter 45 and that opening as covered. The class didn't reach
47.1's shell-script exercise, 47.2 or chapter 48; they are listed above under "Not
reached in class", titles and links only.

## Demo repository

The repository the class worked in: <https://github.com/chendaniely/2026-12-03-quarto-pipelines>,
a GitHub template repository that students copied into their own accounts. As GitHub
shows it on 2026-12-04, it has three commits and no issues or pull requests:

- "Initial commit": `README.md`, `LICENSE` and `.gitignore`.
- "add report and references": `report.qmd` and `references.bib`, the starting point
  students copied.
- "code from class": `pyproject.toml` and `uv.lock`, `_quarto.yml`, `intro.qmd`,
  `get_data.py` and `clean_data.py`, the changed `report.qmd` and `.gitignore`, and the
  files the commands made (`penguin.csv`, `clean.csv`, `report.html` and `report.pdf`).

`report.qmd` as students copied it, with all of its code inside the report:

````markdown
---
title: "Predicting penguin body mass from flipper length"
author: "DSCI 522"
format:
  html:
    toc: true
  typst:
    toc: true
    citeproc: true
number-sections: true
bibliography: references.bib
execute:
  echo: false
---

# Introduction {#sec-intro}

We ask whether a penguin's flipper length predicts its body mass,
using the Palmer penguins data [@gorman2014; @horst2020].

# Data {#sec-data}

```{python}
# load the data
from palmerpenguins import load_penguins

penguins = load_penguins()
```

```{python}
# clean the data
penguins = penguins.dropna()
```

```{python}
#| label: tbl-species
#| tbl-cap: "Number of penguins of each species, after dropping rows with missing values."
penguins["species"].value_counts().to_frame()
```

After dropping rows with missing values using pandas [@mckinney2010],
`{python} len(penguins)` penguins remain (@tbl-species).

# Methods {#sec-methods}

```{python}
# fit the model
from sklearn.linear_model import LinearRegression

X = penguins[["flipper_length_mm"]]
y = penguins["body_mass_g"]
model = LinearRegression().fit(X, y)
r2 = model.score(X, y)
```

We fit a linear regression of body mass on flipper length
to the data in @sec-data with scikit-learn [@pedregosa2011].

# Results {#sec-results}

```{python}
#| label: fig-fit
#| fig-cap: "Body mass against flipper length, with the fitted regression line."
# plot the fit
import matplotlib.pyplot as plt

plt.scatter(penguins["flipper_length_mm"], y, alpha=0.5)
plt.plot(penguins["flipper_length_mm"], model.predict(X), color="black")
plt.xlabel("Flipper length (mm)")
plt.ylabel("Body mass (g)")
plt.show()
```

The fitted line in @fig-fit has an $R^2$ of `{python} round(r2, 2)`.

# Discussion {#sec-discussion}

Flipper length alone predicts body mass well (@sec-results),
but the species in @tbl-species may differ, so a next model could add species.

# References {.unnumbered}

::: {#refs}
:::
````

`report.qmd` after class: the introduction moved to `intro.qmd`, and the loading and
cleaning code moved to scripts, so the report reads `clean.csv`:

````markdown
---
title: "Predicting penguin body mass from flipper length"
author: "DSCI 522"
format:
  html:
    toc: true
  typst:
    toc: true
    citeproc: true
number-sections: true
bibliography: references.bib
execute:
  echo: false
---

```{python}
#| include: false

import pandas as pd
penguins = pd.read_csv("clean.csv")
```

# Introduction {#sec-intro}

{{{< include intro.qmd >}}}

# Data {#sec-data}


```{python}
#| label: tbl-species
#| tbl-cap: "Number of penguins of each species, after dropping rows with missing values."
penguins["species"].value_counts().to_frame()
```

After dropping rows with missing values using pandas [@mckinney2010],
`{python} len(penguins)` penguins remain (@tbl-species).

# Methods {#sec-methods}

```{python}
# fit the model
from sklearn.linear_model import LinearRegression

X = penguins[["flipper_length_mm"]]
y = penguins["body_mass_g"]
model = LinearRegression().fit(X, y)
r2 = model.score(X, y)
```

We fit a linear regression of body mass on flipper length
to the data in @sec-data with scikit-learn [@pedregosa2011].

# Results {#sec-results}

```{python}
#| label: fig-fit
#| fig-cap: "Body mass against flipper length, with the fitted regression line."
# plot the fit
import matplotlib.pyplot as plt

plt.scatter(penguins["flipper_length_mm"], y, alpha=0.5)
plt.plot(penguins["flipper_length_mm"], model.predict(X), color="black")
plt.xlabel("Flipper length (mm)")
plt.ylabel("Body mass (g)")
plt.show()
```

The fitted line in @fig-fit has an $R^2$ of `{python} round(r2, 2)`.

# Discussion {#sec-discussion}

Flipper length alone predicts body mass well (@sec-results),
but the species in @tbl-species may differ, so a next model could add species.

# References {.unnumbered}

::: {#refs}
:::
````

`intro.qmd`:

```markdown
We ask whether a penguin's flipper length predicts its body mass,
using the Palmer penguins data [@gorman2014; @horst2020].
```

`_quarto.yml`:

```yaml
project:
  type: default
```

`get_data.py`:

```python
import click
# load the data
from palmerpenguins import load_penguins


@click.command()
@click.option("--output", required=True, help="where penguins gets saved")
def main(output):
    penguins = load_penguins()
    penguins.to_csv(output, index=False)


if __name__ == "__main__":
    main()
```

`clean_data.py`:

```python
import click
import pandas as pd


@click.command()
@click.option("--input")
@click.option("--output")
def main(input, output):
    df = pd.read_csv(input)
    penguins = df.dropna()
    penguins.to_csv(output, index=False)

if __name__ == "__main__":
    main()
```

The order the class ran them in, from the repository's root:

```bash
uv run get_data.py --output penguin.csv
uv run clean_data.py --input penguin.csv --output clean.csv
uv run quarto render report.qmd
```

`pyproject.toml`:

```toml
[project]
name = "2026-12-03-quarto-pipelines"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = [
    "click>=8.5.1",
    "jupyter>=1.1.1",
    "matplotlib>=3.11.2",
    "palmerpenguins>=0.1.6",
    "pandas>=3.1.2",
    "pointblank>=1.3.0",
    "scikit-learn>=1.9.1",
]
```

`references.bib`:

```bibtex
@article{gorman2014,
  author  = {Gorman, Kristen B. and Williams, Tony D. and Fraser, William R.},
  title   = {Ecological Sexual Dimorphism and Environmental Variability within a Community of {A}ntarctic Penguins ({G}enus {P}ygoscelis)},
  journal = {PLoS ONE},
  volume  = {9},
  number  = {3},
  pages   = {e90081},
  year    = {2014},
  doi     = {10.1371/journal.pone.0090081}
}

@manual{horst2020,
  author = {Horst, Allison Marie and Hill, Alison Presmanes and Gorman, Kristen B.},
  title  = {palmerpenguins: {P}almer Archipelago ({A}ntarctica) penguin data},
  year   = {2020},
  note   = {R package version 0.1.0},
  doi    = {10.5281/zenodo.3960218},
  url    = {https://allisonhorst.github.io/palmerpenguins/}
}

@inproceedings{mckinney2010,
  author    = {McKinney, Wes},
  title     = {Data Structures for Statistical Computing in {P}ython},
  booktitle = {Proceedings of the 9th {P}ython in {S}cience {C}onference},
  editor    = {van der Walt, St{\'e}fan and Millman, Jarrod},
  pages     = {56--61},
  year      = {2010},
  doi       = {10.25080/Majora-92bf1922-00a}
}

@article{pedregosa2011,
  author  = {Pedregosa, Fabian and Varoquaux, Ga{\"e}l and Gramfort, Alexandre and Michel, Vincent and Thirion, Bertrand and Grisel, Olivier and Blondel, Mathieu and Prettenhofer, Peter and Weiss, Ron and Dubourg, Vincent and Vanderplas, Jake and Passos, Alexandre and Cournapeau, David and Brucher, Matthieu and Perrot, Matthieu and Duchesnay, {\'E}douard},
  title   = {{Scikit-learn}: Machine Learning in {P}ython},
  journal = {Journal of Machine Learning Research},
  volume  = {12},
  pages   = {2825--2830},
  year    = {2011}
}

@article{hunter2007,
  author  = {Hunter, John D.},
  title   = {Matplotlib: A {2D} Graphics Environment},
  journal = {Computing in Science \& Engineering},
  volume  = {9},
  number  = {3},
  pages   = {90--95},
  year    = {2007},
  doi     = {10.1109/MCSE.2007.55}
}
```

Lines the class added to `.gitignore`:

```
**_files/*
report_files/

/.quarto/
**/*.quarto_ipynb
```

## [45  Reproducible reports: Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html)

### [Learning Objectives](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#learning-objectives)

1.  Discuss the advantages and disadvantages of using literate code documents (e.g., Quarto, Jupyter, R Markdown) for writing analytic reports compared to What You See Is What You Get (WYSIWYG) editors (e.g., Word, Pages)
2.  Convert `.ipynb` and `.Rmd` files to Quarto `.qmd` files
3.  Execute and render literate code documents
4.  Generate tables of contents, label and number figures and tables, and format bibliographies in a reproducible and automated manner

### [45.1 Reproducible reports vs What You See Is What You Get (WYSIWYG) editors](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#reproducible-reports-vs-what-you-see-is-what-you-get-wysiwyg-editors)

Reproducible reports are reports where automation is used to update a report when changes to data or data analysis methods lead to changes in data analysis artifacts (e.g., figures, tables, inline text values). This automation is usually specified and controlled by code. In the field of data science, the most common implementations of this are:

- Quarto
- R Markdown
- Jupyter
- LaTeX

**Note**

R Markdown and Jupyter are not completely separable from LaTeX, as they both wrap LaTeX when the desired output is PDF.

Most implementations of reproducible reports involve a process called rendering, where a document containing code and/or markup language used to specify the text formatting, document layout, figure and table placement and numbering, bibliography formatting, *etc.*, is converted to an output more suitable for consumption (e.g., a beautifully formatted PDF or HTML document) by some software.

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/render-report/render-report.png)

This contrasts with What You See Is What You Get (WYSIWYG) software or editors (e.g., Microsoft Word, Google Docs), where the document that is being edited looks exactly like the final document, and there is no rendering process. WYSIWYG reports are typically easier to get started with and use. However, they are usually quite limited in their ability to automatically update a report when changes to data or data analysis methods lead to changes in data analysis artifacts. This makes them less reproducible, and can lead to errors when repeated manual updating of data analysis artifacts is needed when analysis is iterated on during development.

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/word.png)

### [45.2 Introduction to Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#introduction-to-quarto)

Quarto is one implementation of a reproducible reporting tool. It is very user-friendly and has become very powerful, allowing a great deal of control over formatting with the ability to render to many different outputs, including:

- PDF
- HTML
- Word
- PowerPoint presentation
- many more!

It is a mix of Markdown primarily used for narrative text, and code chunks where code can be executed in an engine. It works very well with either R or Python as the coding engine. It has many more advanced features for customizing document outputs compared to Jupyter notebooks on their own, which is why we recommend shifting to this tool when the audience of your analysis moves beyond you and your data science team.

Quarto also can very easily convert between different kinds of reproducible report documents, making it easy to shift from working in a Jupyter notebook to this different reproducible report tool. For example,

*Terminal*

``` bash
quarto convert your_notebook.ipynb
```

There is a wonderful online guide for getting to know Quarto, and we link to it below. In these notes, we will generally introduce this tool, and demonstrate how to:

- Understand the anatomy of a Quarto document.
- Create document sections and a table of contents.
- Add citations and a bibliography.
- Format figures and figure captions, as well as automatically number them and cross-reference them in the narrative text.
- Format tables and table descriptions, as well as automatically number them and cross-reference them in the narrative text.
- Execute code inline in the report narrative, so that the text will be automatically updated with the correct value when the report is rendered.
- Set the global and local code chunk options so that no code is viewable in the rendered report, just the code outputs where needed (e.g., figures and tables).

Quarto can do all this and so much more, and so if you are interested in learning more, be sure to refer to the [Quarto Guide](https://quarto.org/docs/guide/).

**Exercise**

**Get to know Quarto**

Let’s get to know Quarto! Open RStudio and create a new Quarto document, choosing HTML as the output format. Look at the source document that is created. Where is the narrative text written? Where is the code written? How does this differ from Jupyter?

**Exercise**

**Render your first document**

There are two ways to render a document from the `qmd` source to the desired output. One is using a button in RStudio, the **“Render”** button, which looks like this:

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/render.png)

Try clicking that button and see what happens!

Another way you can do this is through code! Try running this in the terminal (replacing `your_report.qmd` with the file path to where you saved this Quarto document):

*Terminal*

``` bash
quarto render your_report.qmd --to html
```

**Exercise**

**Check out the new visual Markdown editor**

RStudio has implemented a new feature for working with Quarto to make it more similar to working with Jupyter, and it is called the visual Markdown editor. Check out this feature by clicking the visual Markdown editor button when you have a Quarto document open in the editor. The button looks like this:

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/viz-md-button.png)

#### [45.2.1 Quarto in VS Code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-in-vs-code)

You can also use Quarto in VS Code with R or Python. If you decide to use this editor, it is highly recommended that you use the [VS Code Quarto extension](https://marketplace.visualstudio.com/items?itemName=quarto.quarto). This will allow you to preview the rendered document, similar to how this can be done in RStudio. In VS Code, to preview the rendered document, you click “Preview” (instead of “Render” as in RStudio), which is located at the top right-hand side of the document you are working on.

### [45.3 Anatomy of a Quarto document](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#anatomy-of-a-quarto-document)

At a basic level, a Quarto document has three parts:

1.  YAML front matter

2.  Markdown text

3.  Code chunks

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/quarto-doc-anatomy.png)

#### [45.3.1 YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#yaml-front-matter)

The YAML front matter controls global settings for the report (document output types, code display defaults, table of contents presence and depth), as well as houses document metadata (e.g., author, date). Below is an example YAML front matter which sets the:

- Title
- Author
- Date of report rendering
- Document render format to HTML
- Document to have a references section and the source file for the references
- Source code to be hidden in the rendered report
- RStudio editor to show the visual Markdown view instead of the source code view

``` yaml
---
title: "Historical Horse Population in Canada"
author: "Tiffany Timbers"
date: today
format: html
bibliography: references.bib
execute:
  echo: false
editor: visual
---
```

#### [45.3.2 Markdown text](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#markdown-text)

Following the YAML front matter section, by default, the rest of the document is considered Markdown text. If no Markdown syntax is used, the text will be rendered as unformatted text. Here is a table of very common Markdown formatting that you might find useful:

| Description | Markdown syntax | Output |
|----|----|----|
| Bold text | `**Bold text**` | **Bold text** |
| Italic text | `*Italic text*` | *Italic text* |
| Bold Italic text | `***Bold Italic text***` | ***Bold Italic text*** |
| Verbatim code (not executed) | \`verbatim code\` | `verbatim code` |
| Inline math | `$E = mc^{2}$` | \\E = mc^{2}\\ |
| Display math | `$$E = mc^{2}$$` | \\E = mc^{2}\\ |

See the Quarto Markdown docs for additional formatting that you might need to do:

- [Quarto Markdown basics](https://quarto.org/docs/authoring/markdown-basics.html)

#### [45.3.3 Code chunks](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#code-chunks)

Just like Jupyter notebooks, Quarto has code cells, although they’re more commonly referred to as code “chunks” or “blocks”. These are based on fenced Markdown code blocks and always start and end with three backticks (\`\`\`), just like in Markdown. Unlike in plain Markdown, the leading three backticks are followed by curly braces containing the language engine you want to run, which for R looks like this, `{r}`. For Python, they would look like `{python}`. Additional metadata can be included, for example, a name to reference the code chunk:

```` markdown
```{r my-first-code-chunk}
x <- 5
x
```
````

All code cells are run when you render the entire document (like pressing “Run all” in JupyterLab). By default, the code in the chunk and the code output will be included in your rendered document. You can also run the code by clicking the green play button on the right-hand side of the code chunk.

### [45.4 Document sections and a table of contents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#document-sections-and-a-table-of-contents)

By using Markdown-formatted headers, we can create document sections that we can link to, as well as easily create a linkable table of contents. This is especially important in longer documents, which are hard to navigate without such features.

Markdown headers are specified by starting the line with one or more `#` characters.

A single `#` results in a first-level header, two `#`’s result in a second-level header, three `#`’s result in a third-level header, and so on.

For example:

``` markdown
# First level header
## Second level header
```

We can have up to header level 6, `######`.

For example, we can have H3 and H4 tags, which will render like this:

``` markdown
### Header 3 markdown
#### Header 4 Markdown
```

#### [45.4.1 Header 3 markdown](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#header-3-markdown)

##### [Header 4 Markdown](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#header-4-markdown)

**Note**

We are rendering the H3 and H4 tags because this book is written in Quarto, and having it render the H1 and H2 tags will interfere with the book’s rendering and table of contents.

We’ve also disabled numbering for this book beyond H4.

### [45.5 Specifying the table of contents in the YAML front matter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#specifying-the-table-of-contents-in-the-yaml-front-matter)

Once the headers have been created in the document, the YAML front matter can be edited to specify that you would like a table of contents, and to what depth of header level you would like to include in it. This is done by setting the `toc` key to `true`, and the header depth to the level you want it to use in the table of contents using the `toc-depth` key (e.g., setting that to `2` would include first- and second-level headers in the table of contents).

These need to be set under each document type you want to render to. For example, to create a table of contents with depth 3 for HTML documents, you would add this to the YAML front matter:

``` yaml
format:
  html:
    toc: true
    toc-depth: 3
```

You can render more than one document type from a `.qmd` file. Below is an example of YAML front matter for a `.qmd` file that renders to both HTML and PDF and sets the table of contents depth to 2 for both of these:

``` yaml
---
title: "Historical Horse Population in Canada"
author: "Tiffany Timbers"
date: today
format:
  html:
    toc: true
    toc-depth: 2
  pdf:
    toc: true
    toc-depth: 2
editor: visual
---
```

### [45.6 Citations and a bibliographies](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#citations-and-a-bibliographies)

DO NOT format references by hand. You will drive yourself nuts, especially the more references you collect! Instead, use Quarto’s bibliography/citation functionality. Below is a brief introduction, with the full docs [here](https://quarto.org/docs/authoring/citations.html).

##### [Steps to citing in Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#steps-to-citing-in-quarto)

1.  Add `bibliography: FILENAME.bib` to the YAML front matter.

2.  At the very end of the `.qmd` file, add a header with the word “References” (e.g., `## References`).

3.  Create `FILENAME.bib` (this is a plain-text file) and place citations in there using BibTeX citation format (see examples [here](https://www.economics.utoronto.ca/osborne/latex/BIBTEX.HTM)).

4.  In the `.qmd` Markdown text, use `@label` (corresponds to the first string inside the `{}` in the `.bib` file for the reference of interest) to do an in-text citation.

##### [Getting BibTeX citations](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#getting-bibtex-citations)

BibTeX citations for code (R & Python programming languages and their respective packages) can be obtained from the following sources:

- `citation()` function in R (no argument will give you the citation for R; adding a package name as a string to the function call will give you the citation for that package)
- For Python, I have found I have had to do this somewhat manually from package GitHub repos or docs pages (some packages exist to do this, but none seem to work flawlessly out of the box). See my demo `.bib` file here for an example: https://github.com/ttimbers/breast_cancer_predictor/blob/master/doc/breast_cancer_refs.bib

BibTeX citations for papers can usually be found via Google Scholar:

##### [1. Search for the paper on Google Scholar](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#search-for-the-paper-on-google-scholar)

- Visit https://scholar.google.com/

##### [2. Use Google Scholar to get the citation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#use-google-scholar-to-get-the-citation)

- Click on the quotation icon under the paper:

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/google_scholar_step_1.png)

- Click on the BibTeX link in the pop-up box:

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/google_scholar_step_2.png)

- Copy the BibTeX citation to your .bib file

``` bibtex
@article{ahmad2007k,
  title={A k-mean clustering algorithm for mixed numeric and categorical data},
  author={Ahmad, Amir and Dey, Lipika},
  journal={Data \& Knowledge Engineering},
  volume={63},
  number={2},
  pages={503--527},
  year={2007},
  publisher={Elsevier}
}
```

### [45.7 Figures](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#figures)

Figures can be added by using Markdown figure syntax in the Markdown section of the Quarto documents. For example, the syntax shown below `![](../img/banff.png)` will embed the figure in the rendered document:

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/banff.png)

Usually, we want to do a few things to our figures in reports to make them more understandable and easier to refer to and discuss. These include:

- adding figure captions
- giving them figure numbers so we can cross-reference them in the text
- adjusting their size so they are just big enough to understand, but also small enough to read the surrounding report text

In particular, when assigning figure numbers, we want to do this in an automated way so that if you change the order that figures show up in your report during the editing process, you do not have to manually renumber them.

The syntax below takes our Markdown figure and gives it a caption (via adding the caption between the `[ ]`), gives it a label so that Quarto will do automated numbering of the figure and so you can cross-reference it in the text (via `#fig-some-name`), and specifies the size of the figure to be 50% (via `width=50%`).

``` markdown
![The Banff International Research Station campus in February 2024.](../img/banff.png){#fig-banff width=50%}
```

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/banff.png)

Figure 45.1: The Banff International Research Station campus in February 2024.

To cross-reference the figure in the narrative of the report, we write `@fig-banff` when we want to refer to it. That will change to Figure 1 in the rendered report, if the figure named `fig-banff` is the first figure embedded in the report. This works in both R and Python.

### [45.8 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#tables)

There are several ways to add tables to Quarto documents, but the most consistent way that works across many data set sizes is to use code from the programming language you are working with to load your data into the Quarto document as a data frame object and then use the appropriate functions from your programming language to display it as a nicely formatted table. This should happen within a code chunk, specifying the code engine you are using (either R or Python). In R, that combination is usually a function from the `readr` package in combination with the `knitr::kable` function. In Python, that combination is usually a data-reading method from the `pandas` package (e.g., `pd.read_csv`) in combination with the `Markdown` function from the `IPython` package.

R example:

```` markdown
```{r}
table_to_display <- readr::read_csv("my_data.csv")
knitr::kable( table_to_display)
```
````

Python example:

```` markdown
```{python}
from IPython.display import Markdown
import pandas as pd
table_to_display = pd.read_csv("my_data.csv")
Markdown(table_to_display.to_markdown(index = False))
```
````

As with figures, with tables we usually want to do a few things to our tables in reports to make them more understandable and easier to refer to and discuss. These include:

- adding table descriptions
- giving them table numbers so we can cross-reference them in the text

As with assigning figure numbers, when assigning table numbers, we want to do this in an automated way so that if you change the order that tables show up in your report during the editing process, you do not have to manually renumber them.

Since we loaded the table data into the report using R or Python code in a code chunk, we will this time use code chunk formatting options to add the table descriptions and to give them a label so that Quarto will do automated numbering of the tables and allow us to cross-reference them in the text (via `#| label: tbl-some-name`).

R example:

```` markdown
```{r}
#| label: tbl-my-data
#| tbl-cap: Some relevant description about the data in my table.

table_to_display <- readr::read_csv("my_data.csv")
knitr::kable( table_to_display)
```
````

> Note that we only showed the example in one language because the code chunk options for this are the same in both R and Python.

To cross-reference the table in the narrative of the report, we write `@tbl-my-data` when we want to refer to it. That will change to Table 1 in the rendered report, if the table named `tbl-my-data` is the first table embedded in the report. This works in both R and Python.

### [45.9 Inline code](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#inline-code)

If you are wanting to include a value your code calculates in the narrative of your Quarto report, you ideally should not hard-code this value, as it may change if you change something in your analysis. Instead, you want to use inline code to embed the appropriate value when you render your document.

You can refer to values stored in code inside your Markdown text using the `{language_engine} code_object` surrounded by backticks. For example, in R you would include this in your narrative text to embed the sample mean inside the report:

```` markdown
```{r}
sample_mean = 5
```

The sample mean is `{r} sample_mean`
````

In Python, you would replace the `r` with `python`:

```` markdown
```{python}
sample_mean = 5
```

The sample mean is `{python} sample_mean`
````

**Note**

The value for this must be a vector of length one in R, or a scalar in Python.

### [45.10 Code chunk execution options](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#code-chunk-execution-options)

There are many code chunk options that you can set. These options let you customize chunk behavior, including whether a chunk is evaluated, whether to include the output in the rendered document, etc.

A short list of code chunk options is shown below, but you can find an extensive list in the Quarto docs:

- [Quarto Execution Options](https://quarto.org/docs/computations/execution-options.html)

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/quarto-execute-options.png)

*Source: <https://quarto.org/docs/computations/execution-options.html#output-options>*

You can set the chunk options at either a global level (once set they will be applied to all code chunks in the `.qmd` file) or locally for a specific chunk (these will override the global chunk options if they are contradictory).

Global options are set in the YAML front matter at the top of the document. Setting the code chunk options so that the source code (`echo`) is hidden in the rendered document and that warnings (`warning`) are suppressed looks like this:

``` yaml
execute:
  echo: false
  warning: false
```

Local chunk options are set by adding the options at the top of the code chunk. To not display warnings in a single code chunk, we would use the `warning: false` code chunk option as follows:

```` markdown
```{r}
#| warning: false

cor( c( 1 , 1 ), c( 2 , 3 ) )
```
````

### [45.11 A helpful hint for successfully working with Quarto documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#a-helpful-hint-for-successfully-working-with-quarto-documents)

Given that you need to render the entire document to see your Markdown and LaTeX rendered, it is important to render often as you make changes. If you make an error in a LaTeX equation, for example, it will stop the rendering process and you will not get to see the rendered document. So by rendering often you will know where the last changes you made are and then will be able to easily identify and fix your errors.

### [45.12 Quarto reports in subdirectories](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#quarto-reports-in-subdirectories)

When working with a more complex project, it is a good practice to split our files up into subdirectories. This means that our Quarto documents often end up in a directory called `reports` or `analysis` or something similar. This best practice can lead to headaches when rendering the document, as the relative paths for loading in data artifacts (figures and tables) can change depending on where the document is executed from.

In this course, we will adopt the strategy that Quarto documents will be executed from the subdirectory they live in (e.g., `reports` or `analysis` or something similar). This is actually Quarto’s default when using the `quarto render ...` command. To ensure that the preview works correctly with this setup, however, we need to add an empty `_quarto.yml` file to our project root directory. This can be done by running `touch _quarto.yml` in the terminal in your project root. This document can be used to set many kinds of Quarto configurations (see all [here](https://quarto.org/docs/projects/quarto-projects.html#project-metadata)), including saving the rendered documents to different directories (which can be useful if you plan to serve up your report as a nice, human-readable HTML document on the web as [documented here](https://quarto.org/docs/publishing/github-pages.html)).

### [45.13 Strategies for collaborative writing with Quarto](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#strategies-for-collaborative-writing-with-quarto)

Although Quarto is wonderful for incorporating code and code-generated research artifacts in a reproducible manner, it is not as user-friendly for collaborative writing as other tools (e.g., Google Docs). In particular, the lack of real-time collaboration and possibilities for merge conflicts that cannot be automatically resolved are the greatest challenges. Thus, to make collaborative writing efficient and effective with Quarto, we need to take a thoughtful approach to using it for this purpose. Clear communication helps, in particular with avoiding merge conflicts. However, we can do more than that to make this work even better. We outline below two strategies we can incorporate, which function to help reduce the number of merge conflicts that cannot be automatically resolved, and create a cohesive document, even with multiple authors.

#### [45.13.1 Child documents](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#child-documents)

When multiple authors are editing a Quarto document at the same time in collaborative writing, there ends up being a good chance that a merge conflict will occur, and potentially one that cannot be automatically resolved. One way to avoid this is using communication to assign different authors to work on different sections of the document, reducing the chance that they will be editing the same lines at the same time. With this strategy, however, this still can happen with sections that are adjacent to each other, as Git uses the line numbers, not section headers, to decide which changes are overlapping changes.

Thus, an even better strategy is the use of child documents. Child documents are documents that are sourced into the main (parent) document when the document is rendered (you get one single document rendered, which includes all the content from the parent and child documents). A good idea in collaborative writing is to split each section into a separate child document. That way, each person working on a section is working on a separate document, greatly minimizing the number of potential merge conflicts.

The [Includes syntax](https://quarto.org/docs/authoring/includes.html) is the way to incorporate a child document into a parent document in Quarto. Below we show an example parent document (`breast_cancer_predictor_report.qmd`) which uses child documents to split the sections of the report into separate documents.

``` markdown
---
title: "Predicting breast cancer from digitized images of breast mass"
author: "Tiffany A. Timbers, Joel Ostblom & Melissa Lee"
format:
  pdf:
    toc: true
    toc-depth: 2
bibliography: references.bib
execute:
  echo: false
  warning: false
---

## Abstract

{{{< include _abstract.qmd >}}}

## Introduction

{{{< include _introduction.qmd >}}}

## Methods

{{{< include _methods.qmd >}}}

## Results & Discussion

{{{< include _results-and-discussion.qmd >}}}

## References
```

This document would live in a project structure something like this (only zooming in on the reports subdirectory):

    project/
    ├── data/
    ├── reports/
    │   ├── _abstract.qmd
    │   ├── _introduction.qmd
    │   ├── _methods.qmd
    │   ├── _results-and-discussion.qmd
    │   └── breast_cancer_predictor_report.qmd
    ├── src/
    ├── doc/
    ├── README.md
    └── Dockerfile

And when rendered (by running `quarto render reports/breast_cancer_predictor_report.qmd`), a single PDF document would be rendered from the 5 separate `.qmd` files.

#### [45.13.2 Smoothing](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#smoothing)

One downside to splitting collaborative writing into sections is that the resulting document reads like it was written by several authors (because it was)! Additionally, the transitions between different sections of the report are often quite disjoint and abrupt (Stoudt, 2022). This is really undesirable as it makes it more difficult for the reader to understand the report. To counteract this effect of drafting a manuscript collaboratively by sections, we need to employ a smoothing process to blend the writing styles from the various authors, so that in the end, it will read as one consistently styled document, similar to documents written by a single author (Stoudt, 2022).

Smoothing is a step, after the initial draft is generated by separate authors, where the authors trade section assignments and edit and revise a different section than the one they initially drafted. It is also advisable, after this step of smoothing, to do another step, where the entire manuscript is read by at least 2-3 authors where they pay particular attention to section transitions. This extra work results in a more cohesive, clear, and easy-to-read document, and should be used in any collaborative writing project (Stoudt, 2022).

### [45.14 References](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/reproducible-reports-quarto.html#references)

Sara Stoudt (2022) Collaborative Writing Workflows in the Data-Driven Classroom: A Conversation Starter, Journal of Statistics and Data Science Education, 30:3, 282-288, DOI: 10.1080/26939169.2022.2082602

## [47  Data analysis pipelines with scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html)

### [Learning Objectives](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#learning-objectives)

1.  Justify why analysis pipelines should be used over a single long script in data analysis projects, specifically in regard to how this affects reproducibility, maintainability, and future derivatives of the work.

### [47.1 Data analysis pipelines](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-scripts.html#data-analysis-pipelines)

- As analysis grows in length and complexity, one literate code document generally is not enough

- To improve code report readability (and code reproducibility and modularity), it is better to abstract at least parts of the code away (e.g., to scripts)

- These scripts save figures and tables that will be imported into the final report

![](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/scripts.png)
