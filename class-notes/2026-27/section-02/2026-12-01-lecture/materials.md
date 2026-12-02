# Course materials: 2026-12-01 lecture

## Links

- Demo repository: <https://github.com/chendaniely/2026-12-01-scripts>
  - [`sum.py`](https://github.com/chendaniely/2026-12-01-scripts/blob/main/sum.py)
  - [`test.py`](https://github.com/chendaniely/2026-12-01-scripts/blob/main/test.py)
  - [`pyproject.toml`](https://github.com/chendaniely/2026-12-01-scripts/blob/main/pyproject.toml) and [`uv.lock`](https://github.com/chendaniely/2026-12-01-scripts/blob/main/uv.lock)
  - [Commits](https://github.com/chendaniely/2026-12-01-scripts/commits/main)
- click, the Python package for command-line arguments: <https://click.palletsprojects.com/>
- Textbook, *Reproducible and Trustworthy Workflows for Data Science*:
  <https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/>
  - [42 Non-interactive scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html)
    - [42.1 Read-eval-print-loop (REPL) framework versus scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#read-eval-print-loop-repl-framework-i.e.-interactive-mode-versus-scripts)
    - [42.2 What is a script?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#what-is-a-script)
    - [42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts)
    - [42.4 Configuration files](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files)
  - [44 Non-interactive scripts: Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html)
    - [44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization)
    - [44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python)
    - [44.3 Positional arguments vs options in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python)
    - [44.4 Saving model objects](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#saving-model-objects)
    - [44.5 Reading configuration files in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#reading-configuration-files-in-python)

## About these materials

What this lecture worked from: the class's demo repository, and textbook chapters from
*Reproducible and Trustworthy Workflows for Data Science*
(<https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/>),
as published on 2026-12-02. Each textbook heading links to its published section.

The syllabus lists chapter 42 (non-interactive scripts) for this lecture, which points on
to chapter 43 for R and chapter 44 for Python; this class used Python. The instructor
counts all of chapters 42 and 44 as covered by this lecture, so none of them is held back
for next class.

## Demo repository

The repository the class worked in: <https://github.com/chendaniely/2026-12-01-scripts>. As GitHub shows it on 2026-12-02, it has two
commits, "Initial commit" (`README.md`, `LICENSE` and `.gitignore`) and "code from
class" (`sum.py`, `test.py`, `pyproject.toml` and `uv.lock`), and no issues or pull
requests.

`sum.py`:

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

`test.py`:

```python
import sum
```

`pyproject.toml`:

```toml
[project]
name = "2026-12-01-scripts"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = [
    "click>=8.5.1",
]
```

## [42  Non-interactive scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html)

### [Learning Objectives](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#learning-objectives)

1.  Explain when it is optimal to work in a read-eval-print-loop (REPL) framework and when it is optimal to shift to using non-interactive scripts.
2.  Be able to create simple scripts in R that can take input and be executed from the command line.
3.  Decide when to move from using command-line arguments to pass variables into a script to passing variables in via a configuration file, and create scripts that can read configuration files.

### [42.1 Read-eval-print-loop (REPL) framework (*i.e.,* interactive mode) versus scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#read-eval-print-loop-repl-framework-i.e.-interactive-mode-versus-scripts)

- Up until now, we have primarily been using R and Python in a read-eval-print-loop (REPL) framework (*i.e.,* interactive mode)
- A read-eval-print-loop (REPL) framework (*i.e.,* interactive mode) is when we run our code in the console in R/Python, or in cells/chunks in the RStudio/Jupyter notebooks
- A read-eval-print-loop (REPL) framework (*i.e.,* interactive mode) is very useful for:
  - solving small problems
  - developing code that will be knit to an analytic report
  - developing code that will be run as a script (i.e., in “batch” mode)

### [42.2 What is a script?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#what-is-a-script)

An R/Python script is simply a plain-text file containing (almost) the same commands that you would enter into R/Python’s console or in cells/chunks in the RStudio/Jupyter notebooks. We often run these from top to bottom from the command line/Unix shell.

#### [42.2.1 Why write scripts?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#why-write-scripts)

- Efficiency!
- Automation!
- Reusable!
- Record of what you have done!

**It also makes your report files a lot cleaner!!!**

You can find the code repository for this lesson here: <https://github.com/DSCI-310/2024-02-13-scripts>

#### [42.2.2 A couple notes about scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#a-couple-notes-about-scripts)

- If you want something to be output to the command line/terminal/Git Bash, you **should** explicitly ask for it to be printed. *This is not an absolute requirement in R, but it is in Python!*
- Similarly, figures need to be saved! You will never see a figure created in a script unless you write it to a file.
- From a reproducibility perspective, if we want input from the user, usually we will design the scripts to take command-line arguments, and not use keyboard/user prompts.

### [42.3 Saving objects from scripts](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#saving-objects-from-scripts)

As mentioned already, it is important you save results from your scripts so that you can import them into your reports (or other data products).

#### [42.3.1 Tables](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#tables)

For data frame objects that will be presented as tables, writing the objects to a `.csv` file through `readr` (in R) or `pandas` (in Python) is great.

#### [42.3.2 Figures](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#figures)

For figures, saving images as `.png` is also a good choice, although the downstream usage of the figure can sometimes change this recommendation. For a brief but more thorough discussion of this topic, see the [“Saving the visualization” section](https://datasciencebook.ca/viz.html#saving-the-visualization) from *Data Science: A First Introduction* by Timbers, Campbell & Lee (2022).

#### [42.3.3 Model objects](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#model-objects)

Model objects that are trained/fit in one script and then need to be used again later in another script can and should be saved as binary files. In R, the format is `.RDS`, and we use the functions `saveRDS()` and `readRDS()` to do this. In Python, the format is `.pickle`, and we use the functions `pickle.dump()` and `pickle.load()` from the `pickle` module.

### [42.4 Configuration files](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#configuration-files)

As your analysis grows in complexity, you may find that the number of command-line arguments you need to pass to your scripts increases. If you are passing 5, 10, or even more arguments (e.g., hyperparameters for a machine learning model, multiple file paths, specific variable names), your command-line calls can become extremely long, messy, and prone to typing errors.

Furthermore, from a reproducibility standpoint, it is difficult to track exactly which parameters were used for a specific analysis run if they were just typed into a terminal session that has since been closed.

This is where **configuration files** come in. Instead of passing many individual arguments, we pass a single configuration file containing all the necessary parameters.

#### [42.4.1 When to use configuration files?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#when-to-use-configuration-files)

| Property | Command-Line Arguments | Configuration Files |
|:---|:---|:---|
| **Complexity** | Best for simple scripts with few inputs (1-3) | Best for complex pipelines with many parameters |
| **Frequency of Change** | Good for values that change every time you run the script | Good for values that remain static across many runs |
| **Reproducibility** | Harder to document exactly what was run later | The file serves as a record of settings |
| **Data Types** | Mostly limited to strings and numbers | Can handle lists, nested structures, and key-value pairs |

#### [42.4.2 The YAML format](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#the-yaml-format)

A common format for configuration files in data science is **YAML** (`.yaml` or `.yml`). It is human-readable and works well with both R and Python.

Here is an example of what a `config.yaml` file might look like for a script that cleans data and fits a model:

``` yaml
input_data: "data/raw/titanic.csv"
output_data: "data/processed/titanic_clean.csv"
model_settings:
  type: "random_forest"
  n_estimators: 100
  max_depth: 5
keep_cols:
  - "fare"
  - "age"
  - "pclass"
```

**Tip for reproducibility**

When using configuration files, it is a great practice to associate a `config.yaml` file with the result it generated, such as by copying it into your results directory alongside your output figures and tables. This way, you have a permanent snapshot of exactly which parameters generated those specific results!

### [42.5 Scripts in R and Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#scripts-in-r-and-python)

The next two chapters put these ideas into practice, one for each language. Read the one for the language your project uses:

- [Non-interactive scripts: R](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-r.html)
- [Non-interactive scripts: Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html)

## [44  Non-interactive scripts: Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html)

This chapter writes and runs scripts in Python, following the same ideas as the [R chapter](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-r.html).

### [44.1 Example Python script organization](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-python-script-organization)

``` python
# documentation comments

# import libraries/packages

# parse/define command line arguments here

# code for other functions

# define main function
def main():
    # code for "guts" of script goes here

# call main function
if __name__ == "__main__":
    main() # pass any command line args to main here
```

**Note**

You can see that R and Python scripts should have roughly the same style. There is the difference of `if __name__ == "__main__":` in Python scripts, and R does not really have an equivalent. The benefit of some control flow around `main`, as is done in Python, is so that you could import or source the other functions in the script without running the `main` function.

Another important note is that if you are using the `click` package for parsing command-line arguments in Python, this package uses decorators on the `main` function to do this. As a consequence, these decorators **need** to be positioned directly above the `main` function definition. So, in this case, the organization rules for “# parse/define command line arguments here” above are a little different.

**Tip**

It is still worthwhile, however, to have a `main` function in your R scripts, as it helps with organization and readability.

### [44.2 Using command-line arguments in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#using-command-line-arguments-in-python)

Although `docopt` for Python exists, it is not currently being supported by an active development community. Thus, we will use the [`click`](https://click.palletsprojects.com/en/8.1.x/) Python package instead. It is widely used, has a healthy and active development community, and has excellent functionality.

Below is an example of using `click` for a simple Python script:

``` python
import click

@click.command()
@click.argument('num1', type=int)
@click.argument('num2', type=int)
def main(num1, num2):
    """Simple program that adds two numbers."""
    result = num1 + num2
    click.echo(f"The sum of {num1} and {num2} is {result}")

if __name__ == '__main__':
    main()
```

Running this script via:

*Terminal*

``` bash
python sum.py 5 7
```

would result in:

*Terminal*

``` bash
The sum of 5 and 7 is 12
```

**Note**

We do not need to pass the variables into `main()`. The `click` decorators take care of that for us! How nice!!!

### [44.3 Positional arguments vs options in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#positional-arguments-vs-options-in-python)

If we instead wanted to use options in the script above, we swap the `argument` method for the `option` method and add `--` to the prefix of our options:

``` python
import click

@click.command()
@click.option('--num1', type=int)
@click.option('--num2', type=int)
def main(num1, num2):
    """Simple program that adds two numbers."""
    result = num1 + num2
    click.echo(f"The sum of {num1} and {num2} is {result}")

if __name__ == '__main__':
    main()
```

Running this script, we now add the names of the options as shown below via:

*Terminal*

``` bash
python sum.py --num1=5 --num2=7
```

would result in:

*Terminal*

``` bash
The sum of 5 and 7 is 12
```

### [44.4 Saving model objects](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#saving-model-objects)

In Python, we save model objects to `.pickle` files with `pickle.dump()` and load them again with `pickle.load()` (see [Model objects](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts.html#model-objects) in the introduction to scripts).

#### [44.4.1 Example of saving a model using `pickle.dump()`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-of-saving-a-model-using-pickle.dump)

How we call `pickle.dump()` depends on how complex the object is.

##### [For very simple objects (like preprocessor)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#for-very-simple-objects-like-preprocessor)

``` python
import pickle
pickle.dump(knn_preprocessor, open("knn_preprocessor.pickle", "wb"))
```

##### [For more complex objects (like a fit model)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#for-more-complex-objects-like-a-fit-model)

``` python
import pickle
with open("knn_fit.pickle", 'wb') as f:
    pickle.dump(knn_fit, f)
```

#### [44.4.2 Example of loading a saved model using `pickle.load()`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#example-of-loading-a-saved-model-using-pickle.load)

We load each kind of object the same way we saved it.

##### [For very simple objects (like preprocessor)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#for-very-simple-objects-like-preprocessor-1)

``` python
import pickle
knn_preprocessor = pickle.load(open("knn_preprocessor.pickle", "rb"))
```

##### [For more complex objects (like a fit model)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#for-more-complex-objects-like-a-fit-model-1)

``` python
import pickle
with open("knn_fit.pickle", 'rb') as f:
        knn_fit = pickle.load(f)
```

### [44.5 Reading configuration files in Python](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/scripts-python.html#reading-configuration-files-in-python)

In Python, we use the `PyYAML` package (imported as `yaml`). We typically use `yaml.safe_load()` to read the file into a Python dictionary.

Here is how you would structure the Python equivalent using `click`:

``` python
import click
import yaml
import pandas as pd

@click.command()
@click.option('--config', type=click.Path(exists=True))
def main(config):
    """
    Main function that loads config and runs analysis.
    """
    # Load the config file
    with open(config, "r") as f:
        config_dict = yaml.safe_load(f)

    # Access values from the dictionary
    input_path = config_dict['input_data']
    cols_to_keep = config_dict['keep_cols']

    # Read data
    raw_data = pd.read_csv(input_path)
    
    # Example usage of config variables
    clean_data = raw_data[cols_to_keep]
    
    print(f"Data loaded from {input_path}")
    print(f"Model type: {config_dict['model_settings']['type']}")

    # Save the cleaned data to the path specified in the config file
    clean_data.to_csv(config_dict['output_data'], index=False)

if __name__ == "__main__":
    main()
```

You would run this from the command line like this:

*Terminal*

``` bash
python clean_data.py --config=config.yaml
```
