# Docker Compose, Publishing Images with GitHub Actions, and Data Validation with pointblank

Date: 2026-11-26

Instructor: Daniel Chen

## Summary

This session started from a new template repository. It holds the course's full reference project: one image with Python (`uv`) and R (`renv`), a `docker-compose.yml`, Quarto reports, and a GitHub Actions workflow. Students created their own copy with GitHub's "Use this template" button. Daniel first fixed the Docker Compose problem from the previous lecture, where the container shut down as soon as it started. Compose needs `stdin_open: true` and `tty: true`, the equivalent of `docker run -it`. The `Dockerfile` also needs a `CMD` that keeps something running in the foreground. Next he walked through the `Dockerfile`. He explained why the Python environment is installed in `/opt/venv` rather than `.venv`: mounting the project folder would otherwise overwrite the container's environment with the Mac one. He then ran the full Compose workflow live: `docker compose build`, `up --detach`, `ps` and `exec`.

He then showed a second way to work. Positron connects to the running container over SSH and treats it as a remote Linux computer. He discussed when it is useful to develop inside a container and when to use it only as a final check. A demo of rendering the report inside the container showed that the command must be `uv run quarto render`, not plain `quarto render`, because the container's Python lives only in the `uv` environment.

The second half covered the Milestone 2 automation. A GitHub Actions workflow (`.github/workflows/publish-dockerhub.yml`) builds the image on both Intel/AMD and ARM machines and publishes one multi-platform image to Docker Hub under a commit-hash tag. It then commits the new tag back into `docker-compose.yml`. For it to log in, students store their Docker Hub credentials as repository secrets. Daniel also explained why the course bans the `:latest` tag. The session ended with an introduction to data validation using the `pointblank` package on the Palmer penguins data, which is next week's task.

After this session, students should be able to run their project through Docker Compose, understand what the copied workflow file does, set up the secrets so it can push to Docker Hub, and start writing data validation checks.

## Knowledge Points

### 1. Starting from a template repository

- **Template repository**: GitHub's green "Use this template" button creates a new repository with all of the template's files copied in. Make the new repository **public**, because the automation covered later in the session depends on it.
  - **Template vs. fork**: a fork keeps a link to the original repository and limits renaming. A template copy breaks every tie to the original.
  - You can make your own template repositories for setups you reuse, such as projects or talks.
- **The reference repository**: the template ([`chendaniely/docker-uv-renv`](https://github.com/chendaniely/docker-uv-renv)) has nearly everything the course needs. The class demo copy is <https://github.com/chendaniely/2026-11-25-docker-hub>.
  - Daniel was blunt that getting the work done is the easy part. What matters is whether you can explain what you did and why. That is the point of the course's technical interviews.
- **Comment convention** in the course files: `##` starts a real comment. A single `#` switches a line of code off, and you switch it on by deleting the `#`.

### 2. Docker Compose

- **Why Compose**: `docker run` commands become very long once you add `-v` (volumes), `-p` (ports), `-e` (environment variables) and similar flags. They are tedious to edit, even split across lines with `\`. A `docker-compose.yml` moves all those flags into a file. You edit values there and run short `docker compose ...` commands. Compose can also run several containers together.
- **Structure of the class file**:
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
  - **`services:` / `analysis-env`**: the service's short name. Every `docker compose` command refers to the container by this name.
  - **`build: .`**: tells Compose to build from the `Dockerfile` in this folder. This is why `docker compose build` knows what to build.
  - **`image:`**: the tag given to the built image.
  - **`stdin_open: true` and `tty: true`**: the Compose way of writing `-i` and `-t`.
    - These two lines were missing in the previous lecture, which is why the container turned off immediately.
    - With no terminal attached and no long-running command, the container has nothing to do and exits.
  - **`ports: "2222:22"`**: the format is `<your computer>:<container>`.
    - The right-hand side is the port inside the container (22, the SSH server).
    - The left-hand side is the port you connect to on your machine. It is 2222 because Daniel's computer already uses 22.
    - This works like Jupyter Lab moving from 8888 to 8889 when a second instance starts.
  - **`volumes:`**: the same as `-v`.
    - `.:/workspace` mounts the current directory at `/workspace` in the container.
    - The SSH public key mount exists only for the Positron connection (section 4).
- **Docker Hub naming**: an image on a registry is named `username/image`, as in `rocker/r-ver`. You can use that name locally from the start. This avoids confusing what you built with what you push.
  - ⚠️ Naming an image `username/...` does **not** publish it. It is like committing without pushing: until the image is pushed, nobody else gets the update.

### 3. The `Dockerfile` for Python and R in one image ([textbook ch. 32](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html))

- **Base image**: `rocker/r-ver:4.6.2`, which is about 1.4 GB on disk.
  - Python-only projects should use `ubuntu:26.04` instead, at about 180 MB on disk.
  - Don't make people download an extra gigabyte they don't need.
- **System software via `apt-get`**: `git`, `nano` (there was no text editor in the container last time), and others. `openssh-server` is needed if you want the Positron SSH demo to work.
  - Docker pins the operating system's software as well as the Python and R packages.
- **Installing Quarto** inside the image: the `RUN` line downloads the `.deb` file, installs it, then deletes it.
  - This pins the Quarto version, which matters if you use a feature that only exists in a recent release such as Quarto 1.11.
  - It also protects you from collaborators who never update their systems.
- **`uv sync --locked`**: `--locked` makes `uv sync` stop if `pyproject.toml` and `uv.lock` don't match. It is an extra safety layer.
  - ⚠️ `uv sync` only reads `uv.lock`. If you add something to `pyproject.toml` without relocking, the environment can silently go out of date. Sometimes it fixes itself on a later sync, and nobody knows why.
- **Why the environment goes in `/opt/venv`**: by default `uv sync` creates `.venv` in the working directory (`/workspace`). Mounting your project folder over `/workspace` brings in your Mac's `.venv`.
  - That would overwrite the Linux environment the image built.
  - The more complex the project, the more likely it won't even start.
  - Fix: set the environment variable `UV_PROJECT_ENVIRONMENT=/opt/venv`. `uv` reads it and installs and looks there instead, so the mounted `.venv` is ignored.
  - The value is also written to `/etc/environment`, because SSH logins don't see `ENV` settings.
- **R equivalent**: `RENV_PATHS_LIBRARY=/opt/renv/library` sends R packages to `/opt` the same way.
  - Environment variables are like the all-caps settings variables you put at the top of a script.
- **`StrictModes no` line**: this line is commented out by default and only matters for the Positron SSH connection. Daniel doesn't need it on his Mac (see Questions).
- **`CMD ["/usr/sbin/sshd", "-D"]`**: `CMD` is the default command a container runs when you give it none. This one starts the SSH server and keeps it in the foreground, so the container stays up.
  - If you don't care about Positron, change it to `bash`.
  - Without an explicit `CMD`, the base image's default is used, which is also `bash` here.
  - If you want a terminal prompt back, you still need `-it`, or the two `stdin_open`/`tty` lines in Compose.

### 4. Working inside the container from Positron over SSH ([textbook ch. 34](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html))

- **Why bother**: plain VS Code has Microsoft's remote containers extension, which connects directly to Docker containers.
  - Forks of VS Code (Positron, Cursor, ...) can't use Microsoft's extensions, although the Positron team is rewriting many of them.
  - Remote SSH works in Positron, and the same approach applies to cloud computing and other machines.
  - This is optional in 522, since nobody can check which IDE you use.
- **Connecting** ([34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works)): connect to `root@localhost:2222`. In Docker you are `root`, the system administrator.
  - Positron's terminal then shows `root` instead of your name.
  - `pwd` gives `/root`. `cd /workspace` shows your mounted project files.
  - "Open Folder" browses the container's file system.
- **Ways to work**:
  1. Work locally as normal, then run everything in the container as a final check on a clean machine.
  2. Work inside the container. This is useful when your laptop is too slow or lacks cores or RAM, or for long jobs on another machine that keep running while you close your laptop.
  3. Use both at once to double-check.
- ⚠️ **Don't render the same document in two places at once.** Both write the same intermediate Markdown and output files.
- **A container is a reset button for the whole computer.** Use it to try a new package or something risky, like downgrading Python. If it breaks, turn the container off and on again and it resets.

### 5. Publishing the image with GitHub Actions ([textbook ch. 35](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html))

- **GitHub Actions**: workflow files in `.github/workflows/` tell GitHub to automate tasks when the repository changes in certain ways. You can see runs on the repository's **Actions** tab. The deep dive is in DSCI 524.
- **Why build on GitHub** ([35.1](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor)): Docker fixed the operating system problem, since everything is Linux. It did not fix the CPU problem.
  - An image built on an M1 ARM Mac won't reliably work on an Intel/AMD Windows machine. It may run until some package breaks.
  - Setting up emulation on every student's machine is painful, so GitHub builds the image instead.
- **What `publish-dockerhub.yml` does** ([35.4](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions)). In the milestone you copy and paste it; you don't need to write it.
  - **Triggers**:
    - `workflow_dispatch` lets you run it manually.
    - `push` runs it on any branch (`'**'`), but only when an environment-related file changes: `Dockerfile`, `pyproject.toml`, `uv.lock`, `.python-version`, `renv.lock`, `.Rprofile`, `renv/activate.R`, or the workflow file itself.
    - The filter exists because builds are slow: about 2 minutes now, 30 minutes last year.
    - Free GitHub Actions minutes are limited, roughly 1,000 per month for the organisation. Don't spend 30 minutes rebuilding over a typo in your analysis.
  - **Image name**: `${{ secrets.DOCKER_USERNAME }}/<repository name>`. The secret keeps your username out of the public file.
  - **Lowercase step**: Docker Hub doesn't allow capital letters, and some usernames and repository names have them. The name is lowercased with `tr '[:upper:]' '[:lower:]'`.
  - **Build job**: a matrix runs on an Intel/AMD runner (`ubuntu-latest`, `amd64`) and an ARM runner (`ubuntu-24.04-arm`, `arm64`). Each runner checks out the repository, logs in to Docker Hub, builds, and pushes an image tagged `sha-<first 7 chars of commit>-<arch>`.
  - **Combine job**: `docker buildx imagetools create` bundles the two images under one name. A `docker pull` then gets the right image for your CPU automatically, just like `rocker/r-ver`.
  - **Update-compose job**: `sed` writes the new tag into `docker-compose.yml`, then a bot runs Git commands to commit and push it to the branch you pushed.
    - Don't be surprised when the GitHub Actions bot commits directly to `main` or to your pull request branch.
- **Tags and why not `:latest`**: images are versioned by tag, such as `4.6.2` or a commit hash.
  - ⚠️ `:latest` doesn't mean the most recent build. It is just a name, and it only moves if you explicitly re-tag a new image as `latest`. Otherwise you silently get an old image.
  - The course does **not** allow `:latest`. Stable projects want a specific, pinned version anyway.
- **Milestone 4 preview**: GitHub will also run your analysis automatically in your container. Automations can be chained.
  - The course textbook is published the same way, by a workflow that checks out the repository, sets up Quarto, `uv` and R, renders the book and pushes it. It does this without Docker.

### 6. Storing credentials as GitHub secrets ([textbook 64.2](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets))

- **Why the action fails at first**: the "publish image to Docker Hub" action fails at the login step until you supply credentials.
- **Where they go**: the **repository's** Settings (not your account settings) → **Secrets and variables** → **Actions** → green **New repository secret**. You enter a name and a value.
- **The names must match the workflow file exactly**. The workflow reads `secrets.DOCKER_USERNAME` and `secrets.DOCKER_PASSWORD`, so create secrets with exactly those all-caps names.
  - If a name were misspelt, the secret and the workflow would have to be misspelt identically.
  - The textbook section uses different names. Always match whatever your own workflow file references.
- ⚠️ **You can never view a secret again after saving.** You can edit, overwrite, or delete and recreate it.
- **Use a personal access token, not your password**: with two-factor authentication on, your Docker Hub password won't work. Create a personal access token on Docker Hub and use it as the "password".
  - GitHub works the same way, and so do AWS, Google, Snowflake, Databricks, and publishing dashboards in DSCI 532.
  - Daniel has opened an issue to rename the secret to `DOCKER_TOKEN` to make this clearer.
- **The general pattern**: keep secrets out of your code. Code should read them from environment variables, and prompt the user if the variable is missing.
  - In Python, use `os.environ` or `os.getenv()`.
  - In R, use `Sys.getenv()`.
  - A database password is the classic example.

### 7. Running commands in the container

- **`docker compose exec analysis-env <command>`**: runs a command in the running service's container. With `bash`, you land in `/workspace` (from `WORKDIR`) with your mounted files.
- **Rendering reports**: the container has no ordinary Python; everything Python lives in the `uv` environment. Use the same command you would run locally, prefixed by `uv run`: `docker compose exec analysis-env uv run quarto render reports/report-python.qmd`.
  - All the computation then happens in the container. That gives you confidence it will also work when GitHub Actions automates it.
- **Next week's refactoring**: you will break your analysis code into smaller pieces. An automated end-to-end run helps catch pieces that no longer run through.

### 8. Data validation with pointblank ([textbook ch. 37](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html), [ch. 41](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html))

- **Purpose**: check that your assumptions about the data are true, in code. This replaces eyeballing with `.loc` filters, `value_counts()` or tidyverse `count()`.
- **Packages**: `pointblank` and `pandera` are the two main ones for next week.
  - Daniel's approach is to do as many checks as possible in `pointblank` and fill the gaps with `pandera`.
  - `pointblank` also exists in R with almost identical code; use the pipe instead of `.` chaining.
- **Setup**: `pointblank` and `palmerpenguins` were not installed, so they were added with `uv add`. That updates both `pyproject.toml` and `uv.lock`.
- **Where are the missing values?** ([41.1](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#where-are-the-missing-values)): `pb.missing_vals_tbl(data=penguins)` shows missingness by column, grouped into blocks of rows.
  - Because data is often collected sequentially, this can reveal systematic missingness. For example, maybe the first penguins wouldn't stand on the scale properly.
- **Building a validation** ([41.2](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-values)):
  - `pb.Validate(data=..., label=..., thresholds=(0.01, 0.05, 0.10))` takes the data, a report label, and **warning / error / critical** thresholds for the fraction of failing rows.
    - Missingness you may want at a threshold of zero.
    - Some out-of-range values may be tolerable.
  - Chain one check per rule:
    - `col_vals_in_set()` checks the categories of a categorical column.
    - `col_vals_between(..., left=, right=, na_pass=True)` checks numeric ranges. `na_pass=True` ignores missing values, which are handled separately.
    - `rows_distinct()` checks for duplicate rows.
    - There is a function for almost every type of check. Choosing the right check for each column is your job.
  - `interrogate()` runs everything at the end. This is **lazy evaluation**: nothing is computed until you ask, like `collect()` with R database queries, which allows optimisation.
  - Printing the object gives a report. In class, the species check deliberately listed only Adelie and Chinstrap, so every Gentoo row failed and the step hit **critical**.
- **Splitting passing and failing rows** ([41.4](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows)): `get_sundered_data(type="pass")` and `get_sundered_data(type="fail")`. This is Daniel's favourite feature.
  - In a team, save the passing data and hand it on, so teammates can split the data and fit models while you fix the failures.
  - You don't block the rest of the project, and you update the passing data set over time.

## Commands from class

### Getting the template copy and opening it

```bash
cd ~/git
git clone git@github.com:chendaniely/2026-11-25-docker-hub.git
cd 2026-11-25-docker-hub
ls                       # _quarto.yml, Dockerfile, docker-compose.yml, pyproject.toml, uv.lock, renv.lock, reports/, ...
positron .               # open the project in Positron
```

### Building and starting the container with Compose

```bash
docker compose build                 # builds from build: . and tags it chendaniely/docker-uv-renv (~100 s)
docker compose up                    # failed: port 2222 already allocated (see below)
docker compose up --detach           # start in the background and get the prompt back
docker compose ps                    # only the containers from this compose file
```

`docker compose ps` showed the service `analysis-env` running the `CMD` from the `Dockerfile`:

```
NAME                                   IMAGE                        COMMAND               SERVICE        CREATED          STATUS          PORTS
2026-11-25-docker-hub-analysis-env-1   chendaniely/docker-uv-renv   "/usr/sbin/sshd -D"   analysis-env   43 seconds ago   Up 16 seconds   22/tcp
```

### Getting a shell inside the container

```bash
docker compose exec analysis-env bash   # replaces a long docker run -it ... command
pwd                                     # /workspace, from WORKDIR
ls                                      # your mounted project files
exit
docker ps -a                            # back on the host: every container on the machine, not just this compose file
```

### Committing the edited files

```bash
git status                              # modified: .github/workflows/publish-dockerhub.yml, docker-compose.yml
git add .
git commit -m "delete comments"
git push origin main
```

This push changed environment-related files, so it triggered the publish workflow on the Actions tab. That run failed at the Docker Hub login until the secrets were added.

### Rendering the report inside the container

```bash
docker compose exec analysis-env quarto render reports/report-python.qmd          # fails: no Python packages outside uv
docker compose exec analysis-env uv run quarto render reports/report-python.qmd   # works
```

### Installing the data validation packages (Positron terminal)

```bash
uv sync                  # Python couldn't find the environment until it was synced
uv add pointblank        # updates pyproject.toml and uv.lock
uv add palmerpenguins
```

### What went wrong live

- **`docker compose up` failed with "port is already allocated"**: the error was
  ```
  Bind for 0.0.0.0:2222 failed: port is already allocated
  ```
  `docker ps -a` showed why. A container from the previous day (`2026-11-25-docker-validate-analysis-env-1`, "Up 22 hours", `0.0.0.0:2222->22/tcp`) still held port 2222. Daniel chose not to turn it off.
  - `docker compose up --detach` then started the new container. It was published only as `22/tcp`, so `localhost:2222` still led to the older container.
  - Lesson: containers you don't stop keep running and keep their ports. Check `docker ps -a` when a port is "already allocated".
- **`docker ps -a` inside the container**: `bash: docker: command not found`. The container is a separate computer without Docker installed. Exit back to your own terminal first.
- **Typo `gi tpush origin main`**: `zsh: command not found: gi`. Retyped as `git push origin main`.
- **`quarto render` without `uv run` in the container**: Quarto couldn't find the Python packages it needs:
  ```
  ModuleNotFoundError: No module named 'yaml'
  ...
  Jupyter is not available in this Python installation.
  ```
  The container's Python packages exist only in the `uv` environment in `/opt/venv`. Prefixing with `uv run` fixed it, and the render completed through both cells.
- **The previous lecture's Compose container exited immediately**: this was fixed in today's template by adding `stdin_open: true` and `tty: true` to `docker-compose.yml`, and a long-running `CMD` (`sshd -D`) to the `Dockerfile`.
- **Python couldn't find packages for the pointblank example**: the environment hadn't been synced yet. Running `uv sync` fixed it, then `uv add` installed the missing packages.

## Questions

- **Q:** A student reported in the course's general channel that the `StrictModes no` line in the `Dockerfile` also needs changing on Windows, not only on Linux.
  **A:** Daniel doesn't need it on his Mac, so he keeps it commented out. If it turns out to be required on Windows, that's fine. The line only matters for the Positron SSH connection; if you don't use that, you can leave it alone.

## Assignments

- [ ] Create your own public copy of the template repository with "Use this template" and clone it.
- [ ] Milestone 2 (see the [student repository](https://github.com/UBC-MDS/DSCI_522_dsci-workflows_students)): copy the Docker Hub publishing workflow (`.github/workflows/publish-dockerhub.yml`) into your project. Add the `DOCKER_USERNAME` and `DOCKER_PASSWORD` repository secrets, using a Docker Hub personal access token as the password. Check on the Actions tab that the image publishes. Don't use the `:latest` tag.
- [ ] Next week: write data validation checks for your project with `pointblank` and/or `pandera`, from the list of checks you will be given.

---

- prompt: prompt-notes-original.md @ 979670b
- prompt-hash: f78026c179ce
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md
- generated: 2026-12-02
