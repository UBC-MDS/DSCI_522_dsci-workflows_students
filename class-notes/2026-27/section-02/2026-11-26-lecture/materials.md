# Course materials: 2026-11-26 lecture

## Links

- Demo repository: <https://github.com/chendaniely/2026-11-25-docker-hub>
  - [`Dockerfile`](https://github.com/chendaniely/2026-11-25-docker-hub/blob/main/Dockerfile)
  - [`docker-compose.yml`](https://github.com/chendaniely/2026-11-25-docker-hub/blob/main/docker-compose.yml)
  - [`.github/workflows/publish-dockerhub.yml`](https://github.com/chendaniely/2026-11-25-docker-hub/blob/main/.github/workflows/publish-dockerhub.yml)
  - [`reports/report-python.qmd`](https://github.com/chendaniely/2026-11-25-docker-hub/blob/main/reports/report-python.qmd) and [`reports/report-r.qmd`](https://github.com/chendaniely/2026-11-25-docker-hub/blob/main/reports/report-r.qmd)
  - [Actions](https://github.com/chendaniely/2026-11-25-docker-hub/actions)
  - [Commits](https://github.com/chendaniely/2026-11-25-docker-hub/commits/main)
- The template the demo repository was made from, the textbook's example project with Python and R in one image: <https://github.com/chendaniely/docker-uv-renv>
- Docker Hub: <https://hub.docker.com/>
- pointblank for Python: <https://posit-dev.github.io/pointblank/>
- Textbook, *Reproducible and Trustworthy Workflows for Data Science*:
  <https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/>
  - [32 Python and R in one image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)
  - [34 Working in a container over ssh with Positron](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html)
    - [34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works)
  - [35 Building images for several platforms](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html)
    - [35.1 One image, one kind of processor](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor)
    - [35.4 On GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions)
  - [64.2 Storing and using GitHub Actions credentials safely via GitHub Secrets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets)
  - [37 Data validation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html)
  - [41 Data validation: Python (pointblank)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html)
    - [41.1 Where are the missing values?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#where-are-the-missing-values)
    - [41.2 Checking values](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-values)
    - [41.4 Splitting the passing and failing rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows)
- Not reached in class (next class; their text is in `materials-next-class.md`):
  - [34.2 When it does not connect](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#when-it-does-not-connect)
  - [34.3 An optional ssh shortcut](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#an-optional-ssh-shortcut)
  - [35.2 Build for both kinds on your computer](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#build-for-both-kinds-on-your-computer)
  - [35.3 Push both to Docker Hub](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#push-both-to-docker-hub)
  - [41.3 Checking missing values](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-missing-values)
  - [41.5 Flagging every row](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#flagging-every-row)
  - [41.6 Checking column names and types](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-column-names-and-types)
  - [41.7 Checking for empty rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-for-empty-rows)
  - [41.8 The rest of the checklist](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#rest-of-checklist)
  - [41.9 Stopping a script when a check fails](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#stopping-a-script)

## About these materials

What this lecture worked from: the class's demo repository, and textbook chapters from
*Reproducible and Trustworthy Workflows for Data Science*
(<https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/>),
as published on 2026-12-02. Each textbook heading links to its published section.

The syllabus lists, for lectures 3 and 4, chapters 29-35 on building and publishing
images, and chapter 37 on data validation; the GitHub Secrets section of chapter 64 is
optional reading. The 2026-11-24 lecture had already covered chapters 29 and 33. This
lecture built the project from the template with Python and R in one image (chapter 32),
worked in its container over ssh (chapter 34), published the image from GitHub Actions
for both kinds of processor (chapter 35 and the secrets in 64.2), and introduced data
validation with pointblank (chapters 37 and 41). The sections of chapters 34, 35 and 41
it didn't reach are listed above under "Not reached in class", titles and links only.

## Demo repository

The repository the class worked in: <https://github.com/chendaniely/2026-11-25-docker-hub>, made from the template
<https://github.com/chendaniely/docker-uv-renv>. As GitHub shows it on 2026-12-02, it has
two commits, "Initial commit" (the template's files) and "delete comments" (comments
deleted from `docker-compose.yml` and `.github/workflows/publish-dockerhub.yml`), and no
issues or pull requests. Its `Dockerfile` is the template's, the same as in 32.2 below.

`docker-compose.yml`, after the class deleted its comments:

```yaml
services:
  analysis-env:
    build: .
    image: chendaniely/docker-uv-renv
    stdin_open: true
    tty: true

    ports:
      - "2222:22"

    volumes:
      - .:/workspace
      - ~/.ssh/id_ed25519.pub:/root/.ssh/authorized_keys:ro
```

`.github/workflows/publish-dockerhub.yml`, after the class deleted some of its comments:

```yaml
name: Publish image to Docker Hub
on:
  workflow_dispatch:

  push:
    branches:
      - '**'
    paths:
      - Dockerfile
      - pyproject.toml
      - uv.lock
      - .python-version
      - renv.lock
      - .Rprofile
      - renv/activate.R
      - .github/workflows/publish-dockerhub.yml

env:
  IMAGE_NAME: ${{ secrets.DOCKER_USERNAME }}/${{ github.event.repository.name }}

jobs:
  build:
    strategy:
      matrix:
        include:
          - runner: ubuntu-latest     ## Intel/AMD
            arch: amd64
          - runner: ubuntu-24.04-arm  ## ARM
            arch: arm64
    runs-on: ${{ matrix.runner }}

    steps:
      - name: 1. Make the image name lowercase (see env at the top)
        run: echo "IMAGE_NAME_LOWER=$(echo "$IMAGE_NAME" | tr '[:upper:]' '[:lower:]')" >> "$GITHUB_ENV"

      - name: 2. Check out the repository
        uses: actions/checkout@v7

      - name: 3. Log in to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ secrets.DOCKER_USERNAME }}
          password: ${{ secrets.DOCKER_PASSWORD }}

      ## tag: sha- + first 7 characters of the commit + chip, e.g. sha-1a2b3c4-arm64
      - name: 4. Build the image
        run: docker build --tag "$IMAGE_NAME_LOWER:sha-${GITHUB_SHA::7}-${{ matrix.arch }}" .

      - name: 5. Push the image
        run: docker push "$IMAGE_NAME_LOWER:sha-${GITHUB_SHA::7}-${{ matrix.arch }}"

  ## Job 2: after both builds finish, tag the two images together,
  ## so each computer pulls the one for its chip
  combine:
    needs: build
    runs-on: ubuntu-latest

    steps:
      - name: Make the image name lowercase (see env at the top)
        run: echo "IMAGE_NAME_LOWER=$(echo "$IMAGE_NAME" | tr '[:upper:]' '[:lower:]')" >> "$GITHUB_ENV"

      ## TODO: same as step 3 above (issue #68)
      - name: Log in to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ secrets.DOCKER_USERNAME }}
          password: ${{ secrets.DOCKER_PASSWORD }}

      ## latest is handy, but it's the last build from any branch, not just main.
      ## careful: if you don't explicitly re-tag latest, it stays on an old image.
      - name: Combine the two images
        run: |
          ## builds nothing (no QEMU): points the latest and sha- tags at the two images
          docker buildx imagetools create \
            --tag "$IMAGE_NAME_LOWER:latest" \
            --tag "$IMAGE_NAME_LOWER:sha-${GITHUB_SHA::7}" \
            "$IMAGE_NAME_LOWER:sha-${GITHUB_SHA::7}-amd64" \
            "$IMAGE_NAME_LOWER:sha-${GITHUB_SHA::7}-arm64"

  ## Job 3: write the new tag into docker-compose.yml and commit it
  ## to the branch you pushed, so your team only has to git pull
  update-compose:
    needs: combine
    runs-on: ubuntu-latest
    ## lets this job push a commit to your repository
    permissions:
      contents: write

    steps:
      - name: Make the image name lowercase (see env at the top)
        run: echo "IMAGE_NAME_LOWER=$(echo "$IMAGE_NAME" | tr '[:upper:]' '[:lower:]')" >> "$GITHUB_ENV"

      - name: Check out the repository
        uses: actions/checkout@v7

      ## finds the image: line with your Docker Hub name (commented out or not)
      ## and swaps its tag; the local image: line is left alone
      - name: Put the new tag in docker-compose.yml
        ## skip if there's no docker-compose.yml
        if: hashFiles('docker-compose.yml') != ''
        run: |
          sed -i "s|\(image: $IMAGE_NAME_LOWER:\).*|\1sha-${GITHUB_SHA::7}|" docker-compose.yml

      ## $GITHUB_REF_NAME is the branch you pushed, e.g. main or your PR's branch
      - name: Commit and push docker-compose.yml
        ## skip if there's no docker-compose.yml
        if: hashFiles('docker-compose.yml') != ''
        run: |
          ## commit as GitHub's bot
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add docker-compose.yml
          ## no change (e.g. a re-run): stop here
          git diff --cached --quiet && exit 0
          git commit -m "Use image tag sha-${GITHUB_SHA::7} in docker-compose.yml"
          ## get commits pushed while the image was building
          git pull --rebase origin "$GITHUB_REF_NAME"
          git push origin "$GITHUB_REF_NAME"
```

## [32  Python and R in one image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)

### [Learning Objectives](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#learning-objectives)

1.  Combine the uv and renv parts of a `Dockerfile` into one image that has Python and R
2.  Install software that is not a Python or R package, such as Quarto, in an image
3.  Run Python, R and Quarto in one container to render reports in both languages

### [Download the images before you start](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#download-the-images-before-you-start)

The image in this chapter builds on the two images from [Python packages with uv in an image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv.html) and [R packages with renv in an image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-renv.html). Start Docker first (on macOS and Windows, open Docker Desktop), then download (pull) them before you start:

*Terminal*

``` bash
docker pull rocker/r-ver:4.6.2
docker pull ghcr.io/astral-sh/uv:0.13.7
```

### [32.1 The example project](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-example-project)

Many data analyses use Python and R together, for example a Python script that cleans the data and an R script that fits a model. This chapter builds one image with both, from [docker-uv-renv](https://github.com/chendaniely/docker-uv-renv), the example project that the rest of this part of the book uses. Get a copy of it with Git:

*Terminal*

``` bash
git clone https://github.com/chendaniely/docker-uv-renv.git
cd docker-uv-renv
```

Its Python packages are listed in `pyproject.toml` and locked in `uv.lock`, as in the uv chapter:

``` toml
[project]
name = "docker-uv-renv"
version = "2026.11.13"
requires-python = ">=3.14"
dependencies = [
    "altair==6.3.0",
    "pandas==3.1.1",
    # Altair charts as images, for PDFs
    "vl-convert-python==1.9.0.post1",
    # Quarto needs these to run Python code
    "ipykernel==7.4.0",
    "nbclient==0.11.0",
    "pyyaml==6.0.3",
]

[tool.uv]
# `uv add` writes an exact version (==)
add-bounds = "exact"
```

Its R packages are listed in `DESCRIPTION` and locked in `renv.lock`, as in the renv chapter:

``` yaml
Type: project
Version: 2026.11.13
Description: The R packages this project uses. renv.lock locks them.
Depends:
    dplyr (== 1.2.1),
    ggplot2 (== 4.0.3),
    knitr (== 1.52),
    rmarkdown (== 2.32)
```

Its `reports/` folder has two Quarto reports that make the same table and chart, `report-python.qmd` with pandas and Altair, and `report-r.qmd` with dplyr and ggplot2.

### [32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile)

Here is the project’s whole `Dockerfile`. In this file, and in the project’s other files, `##` starts a comment, and a single `#` switches off a line of code, which you can switch on by deleting the `#`:

``` dockerfile
## Ubuntu with R. Other versions:
## https://rocker-project.org/images/versioned/r-ver.html
## This base image alone: about 400 MB to download (compressed), 1.4 GB on disk.
FROM rocker/r-ver:4.6.2

## Python only, no R: plain Ubuntu (the version rocker uses) is much smaller,
## about 40 MB to download (compressed), 180 MB on disk.
## Swap the two FROM lines, and delete libuv1-dev and the R packages section below.
# FROM ubuntu:26.04

## libuv1-dev: the fs R package needs it (see renv::sysreqs())
RUN apt-get update && apt-get install --yes \
    curl \
    git \
    less \
    libuv1-dev \
    make \
    nano \
    openssh-server

## install quarto
## quarto comes with Typst for PDFs, so no LaTeX.
## dpkg --print-architecture: amd64 or arm64, to match your computer.
RUN curl --location --output quarto.deb \
    https://github.com/quarto-dev/quarto-cli/releases/download/v1.11.9/quarto-1.11.9-linux-$(dpkg --print-architecture).deb \
  && apt-get install --yes ./quarto.deb \
  && rm quarto.deb

## install python uv
## https://docs.astral.sh/uv/guides/integration/docker/#installing-uv
COPY --from=ghcr.io/astral-sh/uv:0.13.7 /uv /uvx /usr/local/bin/

## The project is mounted over /workspace, so the packages go in /opt
WORKDIR /workspace

## python packages in /opt/venv
ENV UV_PROJECT_ENVIRONMENT=/opt/venv
## ssh logins don't see ENV, only /etc/environment
RUN echo "UV_PROJECT_ENVIRONMENT=$UV_PROJECT_ENVIRONMENT" >> /etc/environment
COPY pyproject.toml uv.lock .python-version ./
## --locked: stop if uv.lock doesn't match pyproject.toml
RUN uv sync --locked

## R packages in /opt/renv/library
RUN echo "RENV_PATHS_LIBRARY=/opt/renv/library" >> /usr/local/lib/R/etc/Renviron.site
COPY renv.lock .Rprofile ./
COPY renv/activate.R renv/
RUN Rscript -e "renv::restore()"

## For linux laptops:
## StrictModes no: sshd wants root to own the key file,
## but on Linux the mounted one is yours
# RUN echo "StrictModes no" > /etc/ssh/sshd_config.d/container.conf

## -D: stay in the foreground, so the container keeps running
CMD ["/usr/sbin/sshd", "-D"]
```

Most of it comes from the two previous chapters. It starts from the R image, because `rocker/r-ver` has no Python:

*Terminal*

``` bash
docker run --rm rocker/r-ver:4.6.2 bash -c 'command -v python3 || echo "no python3"'
```

*Output*

``` out
no python3
```

That does not matter, because uv installs the Python version in `.python-version`, as it did on top of Ubuntu. So the uv lines can be added to the R image unchanged:

- `FROM rocker/r-ver:4.6.2`, the `RENV_PATHS_LIBRARY` line, the two `COPY` lines for renv and `renv::restore()` are the lines from [R packages with renv in an image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-renv.html).
- `COPY --from=ghcr.io/astral-sh/uv:0.13.7`, `ENV UV_PROJECT_ENVIRONMENT=/opt/venv`, the `COPY` line for uv and `uv sync --locked` are the lines from [Python packages with uv in an image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv.html).
- `WORKDIR /workspace` is in both.

The rest is new:

- The `apt-get` line installs `curl` and `libuv1-dev`, as in the renv chapter. This project needs `libuv1-dev` because rmarkdown needs fs, through the packages bslib and sass. `git`, `less` and `nano` let you use Git, read files and edit files inside the container, `make` runs a `Makefile` (see [Data analysis pipelines with GNU Make](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/pipelines-make.html)), and `openssh-server` lets you log in to the container over ssh.
- The Quarto `RUN` line downloads Quarto 1.11.9 for your computer’s processor, installs it, and deletes the download. `$(dpkg --print-architecture)` runs `dpkg --print-architecture` and puts what it prints, `amd64` or `arm64`, into the download address. Deleting the download in the same `RUN` line keeps it out of the image’s layers (see [Building images](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-building.html)). Quarto makes PDFs with [Typst](https://quarto.org/docs/output-formats/typst.html), which comes with it, so the image does not need LaTeX.
- The line that adds `UV_PROJECT_ENVIRONMENT` to `/etc/environment` is for ssh. `ENV` applies to the commands Docker starts in a container, but a session that logs in over ssh reads `/etc/environment` instead.
- `CMD ["/usr/sbin/sshd", "-D"]` makes a container run an ssh server when it starts, and `-D` keeps the server in the foreground, so the container keeps running. As in the earlier chapters, a command after the image name in `docker run` replaces it. [Docker Compose](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-docker-compose.html) starts this server, and a later chapter logs in to it.
- The commented-out `StrictModes no` line is for Linux computers, where the ssh server refuses a key file that the mount makes yours, not `root`’s.

The order follows [Building images](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-building.html). The steps that rarely change, such as installing software, come first, and the files that list packages are copied last, so that adding a package rebuilds only the steps after its `COPY`.

**Exercise**

**Demonstration of container images being built from layers**

Let’s follow the images that the docker-uv-renv image is built on:

- [docker-uv-renv’s Dockerfile](https://github.com/chendaniely/docker-uv-renv/blob/main/Dockerfile)
- [rocker/r-ver:4.6.2’s Dockerfile](https://github.com/rocker-org/rocker-versioned2/blob/master/dockerfiles/r-ver_4.6.2.Dockerfile)
- [The Ubuntu image on Docker Hub](https://hub.docker.com/_/ubuntu)

Questions:

1.  What image does it build off?
2.  What image does that build off?
3.  And then the next one?

### [32.3 Build the image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#build-the-image)

From the project folder:

*Terminal*

``` bash
docker build --tag docker-uv-renv .
```

On a computer that has not built the image before, every step runs. To show that here, the build below added `--no-cache`, which runs every step again instead of reusing its layer. The `FROM` steps still say `CACHED`, because `--no-cache` does not download the base images again:

*Terminal*

``` bash
docker build --no-cache --tag docker-uv-renv .
```

*Output*

``` out
[+] Building 143.8s (19/19) FINISHED                                           docker:desktop-linux
 => [internal] load build definition from Dockerfile                                           0.0s
 => => transferring dockerfile: 1.77kB                                                         0.0s
 => [internal] load metadata for docker.io/rocker/r-ver:4.6.2                                  0.1s
 => [internal] load metadata for ghcr.io/astral-sh/uv:0.13.7                                   0.9s
 => [internal] load .dockerignore                                                              0.0s
 => => transferring context: 2B                                                                0.0s
 => CACHED [stage-0  1/12] FROM docker.io/rocker/r-ver:4.6.2@sha256:8739c76d2d9316698a7145b03  0.0s
 => => resolve docker.io/rocker/r-ver:4.6.2@sha256:8739c76d2d9316698a7145b032601f1e82249fdee3  0.0s
 => CACHED FROM ghcr.io/astral-sh/uv:0.13.7@sha256:96f40d3904aad8d0bd010539001d36c8e2188b981e  0.0s
 => => resolve ghcr.io/astral-sh/uv:0.13.7@sha256:96f40d3904aad8d0bd010539001d36c8e2188b981e1  0.0s
 => [internal] load build context                                                              0.0s
 => => transferring context: 320.25kB                                                          0.0s
 => [stage-0  2/12] RUN apt-get update && apt-get install --yes     curl     git     less     22.1s
 => [stage-0  3/12] RUN curl --location --output quarto.deb     https://github.com/quarto-de  24.4s
 => [stage-0  4/12] COPY --from=ghcr.io/astral-sh/uv:0.13.7 /uv /uvx /usr/local/bin/           0.2s
 => [stage-0  5/12] WORKDIR /workspace                                                         0.0s
 => [stage-0  6/12] RUN echo "UV_PROJECT_ENVIRONMENT=/opt/venv" >> /etc/environment            0.1s
 => [stage-0  7/12] COPY pyproject.toml uv.lock .python-version ./                             0.0s
 => [stage-0  8/12] RUN uv sync --locked                                                      15.4s
 => [stage-0  9/12] RUN echo "RENV_PATHS_LIBRARY=/opt/renv/library" >> /usr/local/lib/R/etc/R  0.4s
 => [stage-0 10/12] COPY renv.lock .Rprofile ./                                                0.1s
 => [stage-0 11/12] COPY renv/activate.R renv/                                                 0.0s
 => [stage-0 12/12] RUN Rscript -e "renv::restore()"                                          53.4s
 => exporting to image                                                                        26.4s
 => => exporting layers                                                                       14.5s
 => => exporting manifest sha256:0f8447d08dc66aa1be883ab5e8bbf3ba35b66f630bc48f254d4258b54a89  0.0s
 => => exporting config sha256:c8db613a6eef3b72df13c615e421cf573d7b4547a158605a1aee8ff8f30688  0.0s
 => => exporting attestation manifest sha256:599b12f91bf84cb1b7ecf5f05593f5f1e9b13af508ca5101  0.0s
 => => exporting manifest list sha256:80dad0100177d131842bfcbe5d8e751c6f0b4ca58044338a5cf61fe  0.0s
 => => naming to docker.io/library/docker-uv-renv:latest                                       0.0s
 => => unpacking to docker.io/library/docker-uv-renv:latest                                   11.8s
```

The build took a little over two minutes. `renv::restore()` took longest, then installing Quarto and the `apt-get` packages. After this, a change to `pyproject.toml` or `renv.lock` reruns only the steps from its `COPY` down. The image is about 3 GB:

*Terminal*

``` bash
docker image ls docker-uv-renv
```

*Output*

``` out
IMAGE                   ID             DISK USAGE   CONTENT SIZE   EXTRA
docker-uv-renv:latest   80dad0100177       2.98GB          794MB        
```

### [32.4 Use Python and R in one container](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#use-python-and-r-in-one-container)

With the project folder mounted at `/workspace`, the same container runs Python with uv:

- [macOS and Linux](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)
- [Windows (Git Bash)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)
- [Windows (PowerShell)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)

*Terminal*

``` bash
docker run --rm -v "$(pwd):/workspace" docker-uv-renv uv run python --version
```

*Terminal*

``` bash
docker run --rm -v "/$(pwd):/workspace" docker-uv-renv uv run python --version
```

``` powershell
docker run --rm -v "${PWD}:/workspace" docker-uv-renv uv run python --version
```

*Output*

``` out
Python 3.14.4
```

and R:

- [macOS and Linux](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)
- [Windows (Git Bash)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)
- [Windows (PowerShell)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)

*Terminal*

``` bash
docker run --rm -v "$(pwd):/workspace" docker-uv-renv Rscript -e 'R.version.string'
```

*Terminal*

``` bash
docker run --rm -v "/$(pwd):/workspace" docker-uv-renv Rscript -e 'R.version.string'
```

``` powershell
docker run --rm -v "${PWD}:/workspace" docker-uv-renv Rscript -e 'R.version.string'
```

*Output*

``` out
[1] "R version 4.6.2 (2026-10-29)"
```

### [32.5 Render reports in both languages](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#render-reports-in-both-languages)

`uv run quarto render` renders both reports. `uv run` starts Quarto with the project’s Python environment in `/opt/venv`, so Quarto runs the Python code with the packages from `uv.lock`, including `ipykernel` and `nbclient`, which Quarto needs to run Python code. R finds the packages from `renv.lock` in `/opt/renv/library`, because of the `RENV_PATHS_LIBRARY` line:

- [macOS and Linux](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)
- [Windows (Git Bash)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)
- [Windows (PowerShell)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)

*Terminal*

``` bash
docker run --rm -v "$(pwd):/workspace" docker-uv-renv uv run quarto render
```

*Terminal*

``` bash
docker run --rm -v "/$(pwd):/workspace" docker-uv-renv uv run quarto render
```

``` powershell
docker run --rm -v "${PWD}:/workspace" docker-uv-renv uv run quarto render
```

Here are the main lines of the output, without the progress counters:

*Output*

``` out
[1/2] reports/report-python.qmd
Starting python3 kernel...[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
Done
Executing 'report-python.quarto_ipynb'
  Cell 1/2: ''...Done
  Cell 2/2: ''...Done
Starting python3 kernel...[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
Done
Executing 'report-python.quarto_ipynb'
  Cell 1/2: ''...Done
  Cell 2/2: ''...Done
[typst]: Compiling report-python.typ to report-python.pdf...DONE
[2/2] reports/report-r.qmd
processing file: report-r.qmd
output file: report-r.knit.md
processing file: report-r.qmd
output file: report-r.knit.md
[typst]: Compiling report-r.typ to report-r.pdf...DONE
Output created: reports/report-r.html
```

Quarto rendered each report twice, once as HTML and once as a PDF with Typst, because the project’s `_quarto.yml` lists both formats. The warning about TCP comes from the Python kernel that Quarto starts, which talks to Quarto over a network connection inside the container. Nothing leaves the container, so it does not matter here.

The reports are written to the mounted folder, so they are in `reports/` on your computer:

*Terminal*

``` bash
ls reports
```

*Output*

``` out
report-python.html
report-python.pdf
report-python.qmd
report-r.html
report-r.pdf
report-r.qmd
```

[Docker Compose](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-docker-compose.html) shortens these `docker run` commands.

## [34  Working in a container over ssh with Positron](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html)

### [Learning Objectives](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#learning-objectives)

1.  Explain how Positron works inside a running container over ssh
2.  Fix a missing ssh key and a changed host key

### [34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works)

With the docker-uv-renv container running, you can work inside it from Positron, as if it were a remote Linux computer. Positron’s [Remote SSH](https://positron.posit.co/remote-ssh.html) documentation has the steps. Here is how the pieces from the earlier chapters fit together:

- The image runs an ssh server when a container starts, because of its `CMD ["/usr/sbin/sshd", "-D"]` (see [Python and R in one image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html)).
- `docker compose up --detach` starts the container in the background. Docker Compose maps port 2222 on your computer to the container’s port 22, and mounts your ssh public key as the key that may log in as `root` (see [Docker Compose](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-docker-compose.html), including how to make a key).
- In Positron, run “Remote SSH: Show Remote Menu” from the Command Palette, pick “Connect to Host”, and type `root@localhost:2222`. The first time, Positron installs its server inside the container, which takes a minute.
- Open the folder `/workspace`, which is your project folder. Positron’s terminals, and its Python and R sessions, now run in the container.
- For Python, pick the interpreter `/opt/venv/bin/python`, the environment the image built from `uv.lock`. R uses the packages in `/opt/renv/library` without any setup, because of the `RENV_PATHS_LIBRARY` line in R’s `Renviron.site`.
- An ssh login does not see the image’s `ENV` settings, only the ones in `/etc/environment`. That is why the `Dockerfile` also writes `UV_PROJECT_ENVIRONMENT` there, so that `uv` in a Positron terminal uses `/opt/venv` too.

## [35  Building images for several platforms](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html)

### [Learning Objectives](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#learning-objectives)

1.  Explain why an image is built for one kind of processor
2.  Build an image for Intel/AMD and ARM computers on your own computer, and push both to Docker Hub
3.  Describe how a GitHub Actions workflow builds a project’s image

### [35.1 One image, one kind of processor](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor)

An image holds programs compiled for one kind of processor. Macs with Apple silicon, and some Windows laptops, have ARM processors (`arm64`). Most other laptops, and GitHub’s usual Linux computers, have Intel or AMD processors (`amd64`). `docker build` builds for the computer it runs on, so the `hello-cowsay` image from [Building images](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-building.html), built on a Mac with Apple silicon, is for `arm64` only:

*Terminal*

``` bash
docker image inspect hello-cowsay --format '{{.Os}}/{{.Architecture}}'
```

*Output*

``` out
linux/arm64
```

A classmate with an Intel laptop could not use it as it is, just as an ARM computer cannot pull the older `rocker/tidyverse` images (see the warning in [Building images](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-building.html)).

### [35.4 On GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions)

A project can also build its image on GitHub’s computers, every time you push. [docker-uv-renv](https://github.com/chendaniely/docker-uv-renv) does this with [`build-and-render.yml`](https://github.com/chendaniely/docker-uv-renv/blob/main/.github/workflows/build-and-render.yml):

``` yaml
name: Build image and render reports

on:
  push:
    branches:
      - main
  pull_request:
  workflow_dispatch:

jobs:
  build-and-render:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7

      - name: Build the image
        run: docker build --tag docker-uv-renv .

      ## not `make render`: CI has no ssh key to mount
      - name: Render the reports
        run: docker run --rm --volume "$PWD:/workspace" docker-uv-renv uv run quarto render

      ## download them from the run's Summary page
      - uses: actions/upload-artifact@v7
        with:
          name: reports
          path: |
            reports/*.html
            reports/*.pdf
```

On every push to `main` and every pull request, a fresh Linux computer (`ubuntu-latest`, an `amd64` computer) builds the image from the `Dockerfile` in the repository, renders the reports in a container, and keeps them for you to download from the run’s page, as in [this run](https://github.com/chendaniely/docker-uv-renv/actions/runs/43520328267). Because the build starts from nothing, it shows that the `Dockerfile` and lockfiles work on a computer other than yours. GitHub also has ARM computers (`ubuntu-24.04-arm`), and the project’s [`check-platforms.yml`](https://github.com/chendaniely/docker-uv-renv/blob/main/.github/workflows/check-platforms.yml) builds the image on both. Its [`publish-dockerhub.yml`](https://github.com/chendaniely/docker-uv-renv/blob/main/.github/workflows/publish-dockerhub.yml) goes one step further. It builds the image on both kinds of computer, publishes it on Docker Hub under one tag, as `docker push` did above, and writes the new tag into `docker-compose.yml` (see [Publish the image](https://github.com/chendaniely/docker-uv-renv#publish-the-image) in the project’s README). To sign in to Docker Hub, it needs a Docker Hub access token stored in the repository, as in [signing in to Docker Hub](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets). [GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html) explains how workflow files work.

## [64  GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html)

### [64.2 Storing and using GitHub Actions credentials safely via GitHub Secrets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets)

Some of the tasks we want to do in our workflows require authentication. However, the whole point of this is to automate this process - so how can we do that without sharing our authentication tokens, usernames or passwords in our workflow files?

GitHub Secrets is the solution to this!

GitHub Secrets are encrypted environment variables that are used only with GitHub Actions, and specified on a repository-by-repository basis. They can be accessed in a workflow file via: `${{ secrets.SECRET_NAME }}`

See GitHub’s docs on [using secrets in GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions).

#### [64.2.1 Example: signing in to Docker Hub](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#example-signing-in-to-docker-hub)

To push an image to Docker Hub, like the step in [Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#actions) above, a workflow has to sign in to your Docker Hub account. It signs in with a Docker Hub personal access token, not your password.

First, make the token on Docker Hub:

1.  Sign in to [Docker Home](https://app.docker.com/), select your avatar in the top-right corner, and then select **Account settings**.

2.  Select **Personal access tokens**, then **Generate new token**.

    ![Docker Hub's Account settings, with Personal access tokens selected in the left sidebar, a Generate new token button in the middle of the page, and the account menu open from the avatar in the top-right corner, showing Account settings.](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/dockerhub-personal-access-tokens.png)

3.  Fill in the form:

    - **Access token description**: what the token is for, such as `github-actions-my-project`.
    - **Expiration date**: the default, **None**, makes a token that never expires. Choose **30 days**, **90 days** or **Custom** (up to one year) for one that does.
    - **Access permissions**: **Repo Read & Write**, which lets the workflow push images, but not delete them.

4.  Select **Generate**, and copy the token. Docker shows it only once.

Then store the token, and your Docker Hub username, in your GitHub repository:

1.  On the repository’s page, select **Settings**.

2.  In the **Security and quality** section of the sidebar, select **Secrets and variables**, then **Actions**.

    ![A GitHub repository's Settings, with Secrets and variables, then Actions, selected under Security and quality in the left sidebar. The Actions secrets and variables page has Secrets and Variables tabs, and a green New repository secret button under Repository secrets.](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/img/github-actions-secrets-and-variables.png)

3.  On the **Secrets** tab, select **New repository secret**. Enter `DOCKERHUB_TOKEN` as the **Name**, paste the token as the **Secret**, and select **Add secret**.

4.  On the **Variables** tab, select **New repository variable**, and add `DOCKERHUB_USERNAME` with your Docker Hub username.

Your username is not a secret, so it is stored as a variable, which a workflow reads with `${{ vars.DOCKERHUB_USERNAME }}`. GitHub hides the value of every secret in a workflow’s logs, so if the username were a secret, every image name that contains it would show up as `***`.

A workflow can then sign in with Docker’s own action, `docker/login-action`, and later steps can push to your account with `docker push`:

``` yaml
- name: Log in to Docker Hub
  uses: docker/login-action@v4
  with:
    username: ${{ vars.DOCKERHUB_USERNAME }}
    password: ${{ secrets.DOCKERHUB_TOKEN }}
```

GitHub does not give secrets to workflows that run on pull requests from forks, so a workflow that signs in should only do so on pushes to your own repository.

**Why not your Docker Hub password?**

Docker Hub still accepts your password in some places, but use a personal access token in GitHub Actions:

- `docker/login-action` itself says to use a personal access token, and not your account password.
- If you turn on two-factor authentication, Docker Hub stops accepting your password from the command line, and a workflow that uses it stops working.
- A token can do less than your password. **Repo Read & Write** can push images, but cannot delete repositories.
- You can delete a token without changing your password, for example when you no longer need the workflow.

A token’s permission applies to every repository your account can reach, not just one. Making one token for each project means you can delete one without breaking the others. See Docker’s docs on [personal access tokens](https://docs.docker.com/security/access-tokens/personal-access-tokens/).

## [37  Data validation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html)

### [Learning Objectives](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#learning-objectives)

1.  Explain why it is important to validate data used in a data analysis project, and give examples of consequences that might occur with invalid data.
2.  Discuss where data validation should happen in a data analysis project.
3.  List the major checks that should be performed when validating data for data analysis, and justify why they should be used.
4.  Use the Python Pandera package to create a data schema for checking and to validate data.
5.  Use the Python Pandera package to drop invalid rows.
6.  List other commonly used data validation packages for Python and R.

### [37.1 The role of data validation in data analysis](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#the-role-of-data-validation-in-data-analysis)

Regardless of the statistical question you are asking in your data analysis project, you will be reading in data to Python or R to visualize and/or model. If there are data quality issues, these issues will be propagated and will become data visualization and/or data model issues. This may remind you of an old saying from the mid-20th century:

*“Garbage in, garbage out.”*

Thus, to ensure that our data visualization and/or modeling results are correct, robust, and of high quality, it is important that we validate, or check, the quality of the data before we perform such analyses. It is important to note that data validation is not sufficient for a correct, robust, and high-quality analysis, but it is necessary.

### [37.2 Where does data validation fit in data analysis?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#where-does-data-validation-fit-in-data-analysis)

If we are going to validate, or check, our data for our data analysis, at what stage in our analysis should we do this? At a minimum, this should be done after data sourcing or extraction, but before data is used in any analysis. In the context of a project where data splitting is needed (e.g., predictive questions using supervised machine learning), this should be done before the data is split.

If there are larger, more severe consequences of the data analysis being incorrect (e.g., autonomous driving), and the data undergoes file input/output as it is passed through a series of scripts, it may be advisable for data validation, or checking, to be done each time the data is read. This can be made more efficient by modularizing the data validation/checking into functions. This likely should be done, however, regardless of the application of the data analysis, as modularizing the data validation/checking into functions also allows this code to be tested to ensure it is correct, and that invalid data is handled as intended (more on this in the testing chapter later in this book).

One note of caution for where to perform data validation checks in data analysis where data splitting is needed (e.g., splitting data into a training and test set for answering predictive questions) is that you want to be sure that the data validation checks do not cause any data leakage between the split data sets. For example, when checking for anomalous correlations between the target/response variable and features/explanatory variables, when attempting to answer a predictive question, it would be important to not use the entire data set. This is because using the entire data set for such checks could inadvertently reveal patterns, distributions, or relationships from the test set – which may impact the analyst’s decisions/choices when performing feature and model selection. Given that, data validation checks like this should initially only be done on the training set. It may make sense to apply this data validation check also to the test set, but only after finalizing the feature and model selection.

### [37.3 Data validation checks](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#data-validation-checks)

What kind of data validation, or checks, should be done to ensure the data is of high quality? This does somewhat depend on the type of data being used (e.g., tabular, images, language). Here we will list validations, or checks, that should be done on tabular data. If the reader is interested in validations, or checks, that should be done for more complex data types (e.g., images, language), we refer them to the Deepchecks checks gallery for data integrity:

- [Deepchecks image/vision data integrity checks](https://docs.deepchecks.com/stable/vision/auto_checks/data_integrity/index.html)
- [Deepchecks language/NLP data integrity checks](https://docs.deepchecks.com/stable/nlp/auto_checks/data_integrity/index.html)

#### [37.3.1 Data validation checklist](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#data-validation-checklist)

Correct data file format²

Correct column names¹

No empty observations⁴

Missingness not beyond expected threshold^(1,2)

Correct data types in each column^(1,2)

No duplicate observations^(1,2)

No outlier or anomalous values^(1,2,3)

Correct category levels (i.e., no string mismatches or single values)¹

Target/response variable follows expected distribution¹

No anomalous correlations between target/response variable and features/explanatory variables¹

No anomalous correlations between features/explanatory variables¹

##### [Checklist references](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#checklist-references)

1.  [Chorev et al. (2022). Deepchecks: A Library for Testing and Validating Machine Learning Models and Data. Journal of Machine Learning Research 23 1-6](https://www.jmlr.org/papers/volume23/22-0281/22-0281.pdf)
2.  [Microsoft Industry Solutions Engineering Team (2024). Engineering Fundamentals Playbook: Testing Data Science and MLOps Code Chapter](https://microsoft.github.io/code-with-engineering-playbook/ml-and-ai-projects/testing-data-science-and-mlops-code/)
3.  [Breck et al. (2017). The ML Test Score: A Rubric for ML Production Readiness and Technical Debt Reduction. Proceedings of IEEE Big Data 1123-1132](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/)
4.  [Hynes et al. (2017). The data linter: Lightweight, automated sanity checking for ml data sets. In NIPS MLSys Workshop 1(2017) 5](https://research.google/pubs/the-data-linter-lightweight-automated-sanity-checking-for-ml-data-sets/)

### [37.4 The data validation ecosystem](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#the-data-validation-ecosystem)

There are a few data validation packages. We list some of them below:

**Python:**

- Deepchecks: <https://docs.deepchecks.com>
- Great Expectations: <https://docs.greatexpectations.io>
- Pandera: <https://pandera.readthedocs.io>
- Pydantic: <https://docs.pydantic.dev/latest/>

**R:**

- pointblank: <https://rstudio.github.io/pointblank>

## [41  Data validation: Python (pointblank)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html)

pointblank started as an R package (see [Data validation: R (pointblank)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-r-pointblank.html)), and has been ported to Python: <https://posit-dev.github.io/pointblank/>

In this chapter we validate the Palmer penguins data, which records measurements of 344 penguins from three islands in Antarctica.

``` python
import pointblank as pb  # needs pointblank 1.3.0 or later, for get_row_flags()
from palmerpenguins import load_penguins

penguins = load_penguins()
penguins
```

|  | species | island | bill_length_mm | bill_depth_mm | flipper_length_mm | body_mass_g | sex | year |
|----|----|----|----|----|----|----|----|----|
| 0 | Adelie | Torgersen | 39.1 | 18.7 | 181.0 | 3750.0 | male | 2007 |
| 1 | Adelie | Torgersen | 39.5 | 17.4 | 186.0 | 3800.0 | female | 2007 |
| 2 | Adelie | Torgersen | 40.3 | 18.0 | 195.0 | 3250.0 | female | 2007 |
| 3 | Adelie | Torgersen | NaN | NaN | NaN | NaN | NaN | 2007 |
| 4 | Adelie | Torgersen | 36.7 | 19.3 | 193.0 | 3450.0 | female | 2007 |
| ... | ... | ... | ... | ... | ... | ... | ... | ... |
| 339 | Chinstrap | Dream | 55.8 | 19.8 | 207.0 | 4000.0 | male | 2009 |
| 340 | Chinstrap | Dream | 43.5 | 18.1 | 202.0 | 3400.0 | female | 2009 |
| 341 | Chinstrap | Dream | 49.6 | 18.2 | 193.0 | 3775.0 | male | 2009 |
| 342 | Chinstrap | Dream | 50.8 | 19.0 | 210.0 | 4100.0 | male | 2009 |
| 343 | Chinstrap | Dream | 50.2 | 18.7 | 198.0 | 3775.0 | female | 2009 |

344 rows × 8 columns

### [41.1 Where are the missing values?](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#where-are-the-missing-values)

Before we write any rules, it helps to know where the data is missing. `pb.missing_vals_tbl()` shows the missing values in each column, split into sections of rows from the top of the data to the bottom:

``` python
pb.missing_vals_tbl(data=penguins)
```

[TABLE]

### [41.2 Checking values](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-values)

We validate the data in two parts. The first part checks that the values we do have are sensible, and the second part, in the next section, checks for missing values. Keeping them apart makes each report easier to read, because a value outside its range and a value that is missing are different problems that we usually handle in different ways.

A validation starts with `pb.Validate()`, which takes the data and, optionally, a label for the report. Each validation step we chain onto it is one rule, and `interrogate()` runs every step:

``` python
values = (
    pb.Validate(
        data=penguins,
        label="Penguin measurements",
        thresholds=(0.01, 0.05, 0.10),  # warning, error, critical
    )
    .col_vals_in_set(columns="species", set=["Adelie", "Chinstrap", "Gentoo"])
    .col_vals_between(columns="bill_length_mm", left=30, right=60, na_pass=True)
    .col_vals_between(columns="body_mass_g", left=3000, right=5500, na_pass=True)
    .col_vals_ge(columns="flipper_length_mm", value=185, na_pass=True)
    .rows_distinct()
    .interrogate()
)
values
```

[TABLE]

Setting `na_pass=True` lets missing values pass a step, so these steps only judge the values that are there.

The `thresholds` set how much failure we tolerate before pointblank raises a flag. A step is marked with a warning when at least 1% of its rows fail, an error at 5%, and critical at 10%. The report shows which level each step reached.

Each row of the report is one step. To see which penguins failed a step, we ask for that step’s report by its number:

``` python
values.get_step_report(i=3)  # which penguins failed step 3?
```

[TABLE]

### [41.4 Splitting the passing and failing rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows)

After interrogating a validation, we can split the data into the rows that passed every step and the rows that failed at least one. We keep working with the rows that passed, and give the rows that failed to a teammate to fix:

``` python
passed = values.get_sundered_data(type="pass")  # keep working with these
failed = values.get_sundered_data(type="fail")  # a teammate fixes these
pb.preview(data=failed)  # a quick look at the rows that failed
```

[TABLE]

``` python
failed.to_csv("penguins_to_fix.csv", index=False)
```

Because our value checks use `na_pass=True`, a row with missing values can still be in `passed`. Whether to drop or keep those rows is a decision for the missing values validation.

### [41.10 Learn more](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#learn-more)

- The [pointblank for Python documentation](https://posit-dev.github.io/pointblank/), including the [list of validation methods](https://posit-dev.github.io/pointblank/reference/).
