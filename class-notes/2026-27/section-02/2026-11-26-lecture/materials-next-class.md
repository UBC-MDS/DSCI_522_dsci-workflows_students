# Not reached in class: 2026-11-26 lecture (next class)

Sections of this lecture's readings the class didn't reach, as published on 2026-12-02,
each heading linked to its published section. No script sends this file to a model: a
model given readings the class didn't reach can teach them as class content.

### [34.2 When it does not connect](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#when-it-does-not-connect)

These are the problems the docker-uv-renv README lists, and their fixes:

- `~/.ssh/id_ed25519.pub` is a folder. Docker made it because the key did not exist when the container started. Run `docker compose down`, delete the folder, make the key, and run `docker compose up --detach` again.

- Your key has a different name. Change the key’s path in `docker-compose.yml`.

- Positron or `ssh` says the remote host identification has changed. The container’s ssh server has its own keys, which the image made when `apt-get` installed `openssh-server`. Rebuilding that step makes new ones, so your computer no longer recognizes the container. Forget the old key, then connect again:

  *Terminal*

  ``` bash
  ssh-keygen -R "[localhost]:2222"
  ```

- On a Linux computer, the ssh server refuses the mounted key, because the file belongs to you, not to `root`. Uncomment the `StrictModes no` line in the `Dockerfile` and run `docker compose build`.

### [34.3 An optional ssh shortcut](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#an-optional-ssh-shortcut)

To type `ssh docker-uv-renv` instead of `ssh -p 2222 root@localhost`, and to pick `docker-uv-renv` from a list in Positron, add this to `~/.ssh/config` on your computer:

    Host docker-uv-renv
      HostName localhost
      Port 2222
      User root
      StrictHostKeyChecking no
      UserKnownHostsFile /dev/null

The last two lines skip the host key check, so that a rebuilt image does not cause the host key error above.

### [35.2 Build for both kinds on your computer](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#build-for-both-kinds-on-your-computer)

`--platform` builds the image for each platform you list. Here are the steps of building `hello-cowsay` for both:

*Terminal*

``` bash
docker build --platform linux/amd64,linux/arm64 --tag hello-cowsay .
```

*Output*

``` out
[+] Building 65.7s (9/9) FINISHED                                              docker:desktop-linux
 => [linux/arm64 internal] load metadata for docker.io/rocker/r-ver:4.6.2                      0.1s
 => [linux/amd64 internal] load metadata for docker.io/rocker/r-ver:4.6.2                      1.4s
 => [linux/amd64 1/2] FROM docker.io/rocker/r-ver:4.6.2@sha256:8739c76d2d9316698a7145b032601  51.0s
 => [linux/arm64 1/2] FROM docker.io/rocker/r-ver:4.6.2@sha256:8739c76d2d9316698a7145b032601f  0.0s
 => CACHED [linux/arm64 2/2] RUN Rscript -e "install.packages('cowsay')"                       0.0s
 => [linux/amd64 2/2] RUN Rscript -e "install.packages('cowsay')"                             12.7s
```

The `arm64` steps were already cached. For `amd64`, Docker downloaded the `amd64` version of `rocker/r-ver:4.6.2`, and ran the `RUN` step by emulating an Intel processor, which is slower than running it on one. `docker image ls --tree` shows that the one tag now has both:

*Terminal*

``` bash
docker image ls --tree hello-cowsay
```

*Output*

``` out
IMAGE                 ID             DISK USAGE   CONTENT SIZE   EXTRA
hello-cowsay:latest   fcb420e64e33       1.86GB          800MB        
├─ linux/amd64        7f260b562e1c        410MB          410MB        
└─ linux/arm64        f2d1c5ab15c8       1.45GB          390MB        
```

`--platform` on `docker run` picks which one to run, and `uname -m` prints the processor the container sees:

*Terminal*

``` bash
docker run --rm --platform linux/amd64 hello-cowsay uname -m
docker run --rm --platform linux/arm64 hello-cowsay uname -m
```

*Output*

``` out
x86_64
aarch64
```

Docker’s guide to [multi-platform builds](https://docs.docker.com/build/building/multi-platform/) has the details, including what your Docker needs to build them.

### [35.3 Push both to Docker Hub](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#push-both-to-docker-hub)

To share the image, push it to a container registry such as [Docker Hub](https://hub.docker.com/), where you need a free account. The image’s name must start with your Docker Hub username, so replace `USERNAME` below with yours:

*Terminal*

``` bash
docker login
docker tag hello-cowsay USERNAME/hello-cowsay:0.1
docker push USERNAME/hello-cowsay:0.1
```

- `docker login` signs you in to Docker Hub.
- `docker tag` gives the image a second name, with your username and a version, `0.1`.
- `docker push` uploads it. Because the image has both platforms, it uploads both, under the one tag.

**Signing in with `docker login`**

`docker login` signs you in through your web browser. It prints a one-time code and opens Docker’s sign-in page, where you confirm the code and sign in, so you never type your password in the terminal.

`docker login -u USERNAME` asks for a password in the terminal instead. Your Docker Hub password works there, unless you have turned on two-factor authentication. Then Docker Hub refuses your password, and you paste a personal access token at the prompt instead. [GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets) shows how to make one.

Anyone can then run `docker pull USERNAME/hello-cowsay:0.1`, and Docker downloads the version for their computer. To list the platforms an image in a registry has:

*Terminal*

``` bash
docker buildx imagetools inspect USERNAME/hello-cowsay:0.1
```

### [41.3 Checking missing values](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-missing-values)

The second validation checks for missing values. `col_vals_not_null()` checks that a column has no missing values, and `rows_complete()` checks that no row has a missing value in any column:

``` python
missing = (
    pb.Validate(
        data=penguins,
        label="Penguin missing values",
        thresholds=(0.01, 0.05, 0.10),  # warning, error, critical
    )
    .col_vals_not_null(columns=["bill_length_mm", "sex"])
    .rows_complete()
    .interrogate()
)
missing
```

[TABLE]

Giving `col_vals_not_null()` two columns creates one step for each column, so this validation has three steps. The thresholds turn these checks into a rule about how much missingness we accept, which is the “missingness not beyond expected threshold” item from the checklist in [Data validation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html).

### [41.5 Flagging every row](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#flagging-every-row)

`get_row_flags()` returns every row of the data, with a column for each step that is `True` where the row failed that step, the number of steps the row failed, and the fraction of steps it passed:

``` python
values.get_row_flags()  # every row, with the checks it failed
```

|  | species | island | bill_length_mm | bill_depth_mm | flipper_length_mm | body_mass_g | sex | year | pb_failed_1\_ | pb_failed_2\_ | pb_failed_3\_ | pb_failed_4\_ | pb_failed_5\_ | pb_n_failed\_ | pb_row_score\_ |
|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|
| 0 | Adelie | Torgersen | 39.1 | 18.7 | 181.0 | 3750.0 | male | 2007 | False | False | False | True | False | 1 | 0.8 |
| 1 | Adelie | Torgersen | 39.5 | 17.4 | 186.0 | 3800.0 | female | 2007 | False | False | False | False | False | 0 | 1.0 |
| 2 | Adelie | Torgersen | 40.3 | 18.0 | 195.0 | 3250.0 | female | 2007 | False | False | False | False | False | 0 | 1.0 |
| 3 | Adelie | Torgersen | NaN | NaN | NaN | NaN | NaN | 2007 | False | False | False | False | False | 0 | 1.0 |
| 4 | Adelie | Torgersen | 36.7 | 19.3 | 193.0 | 3450.0 | female | 2007 | False | False | False | False | False | 0 | 1.0 |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| 339 | Chinstrap | Dream | 55.8 | 19.8 | 207.0 | 4000.0 | male | 2009 | False | False | False | False | False | 0 | 1.0 |
| 340 | Chinstrap | Dream | 43.5 | 18.1 | 202.0 | 3400.0 | female | 2009 | False | False | False | False | False | 0 | 1.0 |
| 341 | Chinstrap | Dream | 49.6 | 18.2 | 193.0 | 3775.0 | male | 2009 | False | False | False | False | False | 0 | 1.0 |
| 342 | Chinstrap | Dream | 50.8 | 19.0 | 210.0 | 4100.0 | male | 2009 | False | False | False | False | False | 0 | 1.0 |
| 343 | Chinstrap | Dream | 50.2 | 18.7 | 198.0 | 3775.0 | female | 2009 | False | False | False | False | False | 0 | 1.0 |

344 rows × 15 columns

### [41.6 Checking column names and types](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-column-names-and-types)

`col_exists()` checks that a column is there, with one step for each column we give it. `col_schema_match()` checks the names and the types of every column at once, against a `pb.Schema` that lists each column with the type we expect. `pb.Schema(tbl=penguins)` prints the types a data frame has, which is a quick way to start writing one:

``` python
schema = pb.Schema(
    columns=[
        ("species", "str"),
        ("island", "str"),
        ("bill_length_mm", "float64"),
        ("bill_depth_mm", "float64"),
        ("flipper_length_mm", "float64"),
        ("body_mass_g", "float64"),
        ("sex", "str"),
        ("year", "int64"),
    ]
)

columns = (
    pb.Validate(data=penguins, label="Penguin columns")
    .col_exists(columns=["species", "bill_length_mm", "sex"])
    .col_schema_match(schema=schema)
    .interrogate()
)
columns
```

[TABLE]

### [41.7 Checking for empty rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-for-empty-rows)

`rows_complete()` fails every row that has a missing value. To find only the rows where every value is missing, we write the check ourselves with `specially()`. It takes a function that receives the data frame and returns `True` or `False` for each row:

``` python
empty = (
    pb.Validate(data=penguins, label="Penguin empty rows")
    .specially(
        expr=lambda df: (~df.isna().all(axis="columns")).tolist(),
        brief="No row is empty.",
    )
    .interrogate()
)
empty
```

[TABLE]

### [41.8 The rest of the checklist](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#rest-of-checklist)

Three more items on the checklist in [Data validation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html) look at the data as a whole: the distribution of the target, and the two kinds of correlation. pointblank has no ready-made steps for these, so we compute each one with a line of pandas inside `specially()`. For a check on the whole data frame, the function returns a list with a single `True` or `False`.

Say we want to predict the `sex` of a penguin from its measurements, so `sex` is our target. The correlation checks must only look at the training data (see [Data validation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html)), so we split the data first. To keep the example short, we drop the rows with missing values and take a random 75% of the rest as the training data. Then we write a function for each check:

``` python
import numpy as np

train = penguins.dropna().sample(frac=0.75, random_state=522)


def target_shares_ok(df):
    """Each class of the target is at least 40% of the rows."""
    return df["sex"].value_counts(normalize=True).min() >= 0.4


def max_feature_target_corr(df):
    """The largest correlation between a numeric column and the target."""
    is_male = df["sex"].eq("male").astype(int)  # .corr() only works on numbers
    return df.select_dtypes("number").corrwith(is_male).abs().max()


def max_feature_feature_corr(df):
    """The largest correlation between two numeric columns."""
    corr = df.select_dtypes("number").corr().abs()
    return corr.mask(np.eye(len(corr), dtype=bool)).max().max()  # skip each column with itself
```

The threshold of 0.9 is a choice we make, and so is what happens when a check fails. A feature that predicts the target almost perfectly may have been made from the target, which is an error. Two features that say the same thing are not wrong data, but they are worth a look, so we give that step its own `thresholds` with only a warning level. To see it fail, we add a copy of body mass in kilograms:

``` python
train_with_copy = train.assign(body_mass_kg=train["body_mass_g"] / 1000)

across = (
    pb.Validate(
        data=train_with_copy,
        label="Penguin target and correlations",
        thresholds=(0.01, 0.05, 0.10),  # warning, error, critical
    )
    .specially(
        expr=lambda df: [bool(target_shares_ok(df))],
        brief="Each class of the target is at least 40% of the rows.",
    )
    .specially(
        expr=lambda df: [bool(max_feature_target_corr(df) < 0.9)],
        brief="No feature has a correlation of 0.9 or more with the target.",
    )
    .specially(
        expr=lambda df: [bool(max_feature_feature_corr(df) < 0.9)],
        brief="No two features have a correlation of 0.9 or more.",
        thresholds=pb.Thresholds(warning=0.01),  # warn, never error
    )
    .interrogate()
)
across
```

[TABLE]

For a numeric target, check the values you expect for its range or its mean instead. If you know the share of each class to expect, a chi-square goodness-of-fit test (`scipy.stats.chisquare()`) is a stricter version of the target check.

The last item is the file format. pointblank checks a data frame, so a few lines of plain Python check the file before pandas reads it:

``` python
from pathlib import Path

import pandas as pd

data_file = Path("data/raw/penguins.csv")
if data_file.suffix != ".csv":
    raise ValueError(f"{data_file} is not a CSV file.")
penguins = pd.read_csv(data_file)  # raises an error if pandas can't read it
```

### [41.9 Stopping a script when a check fails](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#stopping-a-script)

A validation only reports its results. In a script, the code after `interrogate()` carries on as if every check had passed. To stop the script, call `assert_below_threshold()` after `interrogate()`. It raises an `AssertionError` if any step reached the level we give it, here `"error"`, and the message lists those steps. Our first validation has two steps at the error level:

``` python
values.assert_below_threshold(level="error")
```

    ---------------------------------------------------------------------------
    AssertionError                            Traceback (most recent call last)
    Cell In[13], line 1
    ----> 1 values.assert_below_threshold(level="error")

    File ~/work/reproducible-and-trustworthy-workflows-for-data-science/reproducible-and-trustworthy-workflows-for-data-science/.venv/lib/python3.14/site-packages/pointblank/validate.py:21303, in Validate.assert_below_threshold(self, level, i, message)
      21299             else:
      21300                 msg = f"The following steps exceeded the {level} threshold level:\n" + "\n".join(
      21301                     failures
      21302                 )
    > 21303             raise AssertionError(msg)

    AssertionError: The following steps exceeded the error threshold level:
    Step 3: Expect that values in `body_mass_g` should be between `3000` and `5500`.
    Step 4: Expect that values in `flipper_length_mm` should be >= `185`.

The `across` validation has one failing step, but only at the warning level, so `assert_below_threshold()` lets the script carry on. `above_threshold()` returns `True` or `False` instead of raising an error, so we can use it to print a warning:

``` python
across.assert_below_threshold(level="error")  # no step reached "error": the script carries on

if across.above_threshold(level="warning"):
    print("Warning: a check reached its warning level. See the validation report.")
```

    Warning: a check reached its warning level. See the validation report.

`assert_passing()` is the strictest: it raises an `AssertionError` if any step has any failure at all, whatever the thresholds.
