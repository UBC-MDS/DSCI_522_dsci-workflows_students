# Docker Compose, Publishing Images from GitHub Actions, and Data Validation with pointblank

Date: 2026-11-26

Instructor: Daniel Chen

Demo repository: [2026-11-25-docker-hub](https://github.com/chendaniely/2026-11-25-docker-hub)

## Summary

This session picked up from the previous lecture, where the Docker Compose demo had failed. Students started a fresh project by copying a GitHub template repository, the textbook's example project with Python and R in one image. The instructor then walked through its `docker-compose.yml` and `Dockerfile` line by line. The failure from last time was explained and fixed. The container had shut down immediately because Compose was never told to keep a terminal open (`stdin_open` and `tty`, the Compose form of `-it`), and because the image had no default command that keeps running. Along the way the session covered why the image installs its Python packages into `/opt/venv` instead of the default `.venv`, why the base image matters for disk size, and why Quarto is pinned inside the image.

With the container built and running, the class used `docker compose up --detach`, `docker compose ps` and `docker compose exec` in place of long `docker run` commands. The instructor also showed how Positron can connect over SSH to the running container and work inside it as if it were a remote computer. A live render showed that commands run in the container must go through `uv run`. Calling `quarto render` on its own fails, because the container's Python lives only in the uv environment.

The second half covered the GitHub Actions workflow `publish-dockerhub.yml`, which students copy for Milestone 2. It builds the image on both an Intel/AMD and an ARM machine, combines the two under one tag on Docker Hub, and commits the new tag back into `docker-compose.yml`. For it to work, students must store their Docker Hub username and a personal access token as repository secrets. The instructor also explained why this course does not allow the `latest` tag.

The session ended by introducing data validation, which is next week's work. It used the `pointblank` package on the Palmer penguins data: a missing-values overview, threshold-based checks run lazily with `interrogate()`, and splitting the data into passing and failing rows so teammates are not blocked.

## Key takeaways

- A template repository copies files into a new, independent repository, while a fork stays linked to its source.
- Docker Compose puts all the `docker run` flags in `docker-compose.yml`, so commands shrink to `docker compose build`, `up --detach`, `ps` and `exec <service> <command>`.
- To keep a Compose container alive you need `stdin_open: true` and `tty: true` (the `-it` of `docker run`) and a `CMD` that stays in the foreground, such as `/usr/sbin/sshd -D`.
- The image puts its Python environment in `/opt/venv` (via `UV_PROJECT_ENVIRONMENT`) so the mounted project folder's `.venv` from your own OS does not overwrite it.
- Inside the container, run project commands through uv, as in `uv run quarto render ...`, because there is no Python outside the uv environment.
- For Milestone 2, copy `publish-dockerhub.yml` and add `DOCKER_USERNAME` and `DOCKER_PASSWORD` as repository secrets, using a Docker Hub personal access token as the password; never tag or pull by `latest` in this course.
- pointblank chains checks onto `pb.Validate()`, runs them only at `interrogate()`, and can split the data into passing and failing rows so work can continue while problems are fixed.

## Knowledge Points

### 1. Starting the project from a template repository

*00:00:00–00:05:52*

- **Template repository**: the repository now has a green **Use this template** button. Using it creates a new repository with all the files copied over, which saves copying files by hand.
  - The instructor added the template option the night before, after teaching the same material in another section and seeing what could be set up better.
- **Template vs fork**:
  - A fork keeps its connection to the original repository, and you lose control over things like the name.
  - A template copies the files and breaks every tie to the original.
- **Your own templates**: as you develop preferences for how a project is set up, you can make your own GitHub repository with those files and mark it as a template.
- **Make it public**: the repository must be public, because the automation shown later in the session depends on it. Students should name and clone it as normal.
- **What the repository is**: it is the textbook's reference project, `docker-uv-renv` (<https://github.com/chendaniely/docker-uv-renv>). The breast-cancer example was built on top of it, and it is close to everything the course's milestones need.
- **Why having the answer is not the point**: getting the work done is the easy part. What matters is whether you can explain what you did and why.
  - This is the reason for the course's technical interviews: if you actually did the work, you can talk through it.

### 2. Reviewing Docker Compose: services, names and image tags

*00:05:52–00:12:36*

- **The problem Compose solves**: `docker run` commands grow long with flags such as:
  - `-v` to mount a volume;
  - `-e` to set an environment variable (seen with the RStudio container);
  - `-p` to publish a port.

  Pasting a long command from a README works. Changing one value means arrowing back through it (Ctrl+A and Ctrl+E jump to the start and end), and that is tedious even when the command is split over lines with `\`.
- **Docker Compose**: puts all of those flags in `docker-compose.yml`. To change a value you edit the file, then run `docker compose ...`, which reads the file in the current directory. It can also start several containers together.
- **`services:` and the service name**: the file starts with `services:`, followed by a short name for each service, here `analysis-env`.
  - The service name is how you refer to that container in `docker compose` commands.
  - It works like running two JupyterLabs in two terminals: the same software, running as separate named instances.
- **`build: .`**: tells Compose to build from the `Dockerfile` in this folder.
- **`image:` naming for Docker Hub**: an image on a registry is named `username/image-name`, as in `rocker/r-ver`. The demo uses `chendaniely/docker-uv-renv`.
  - You can use the `username/...` form locally from the start, so the image you build and the image you push have the same name.
  - Then local `docker run` commands also have to use the full `username/...` name.
- **Naming is not publishing**: giving an image a Docker Hub-style name does not put it on Docker Hub. It is like a Git commit that you never push: your teammates never see the update until it is pushed.
- **Comment convention in course files**:
  - `##` marks a real comment.
  - A single `#` marks a line of code you can switch on or off.
  - This replaces confusing notes like "uncomment the next two lines".

### 3. The Compose fix from last class: `stdin_open`, `tty`, ports and volumes

*00:12:36–00:16:20*

- **Why last class's demo failed**: `docker run --rm -it <image> bash` gives you a prompt because of `-i` and `-t`. In Compose these are written as:

  ```yaml
  stdin_open: true
  tty: true
  ```

  Without them, Compose started the container, nobody asked for a terminal, and the container shut down immediately.
- **`ports: - "2222:22"`**: the right-hand side of the colon is the container side (port 22, where its SSH server listens). The left-hand side is the port on your computer (2222).
  - The instructor's computer already uses 22, so the host side has to be a different number.
  - It is like JupyterLab: the first one gets port 8888, and a second one moves to 8889.
- **`volumes: - .:/workspace`**: the Compose form of `-v`. It mounts the current directory at `/workspace`, at the root of the container's filesystem.
- **SSH key mount**: `~/.ssh/id_ed25519.pub:/root/.ssh/authorized_keys:ro` reuses the SSH key students made for GitHub in 521, so Positron can log in to the container.
  - The port line and the key mount are only for the Positron demo. This is optional in 522, and the course cannot check which IDE you use.
- **Shorter commands**: all the `docker run` flags now live in the file, so the commands you type stay short.

### 4. Building the image and reading the `Dockerfile` ([32 Python and R in one image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html))

*00:16:20–00:20:07*

- **`docker compose build`**: builds the image without typing `docker build`. Compose reads `build: .` to find the `Dockerfile`, and `image:` to tag the result as `chendaniely/docker-uv-renv`.
  - The build ran layer by layer and took about 100 seconds.
- **Base image `rocker/r-ver:4.6.2`**: needed because the project uses R.
  - Python-only projects should use `ubuntu:26.04` instead. The instructor checked: the rocker image takes about 1.4 GB on disk, and plain Ubuntu about 180 MB.
  - "Why are you making me take up an extra gigabyte on my computer for something you don't need?"
- **System software via `apt-get`**: tools such as `git` and `nano`. Last class there was not even a text editor in the container.
  - `openssh-server` must be installed for the Positron demo to work.
- **Why Docker at all**: Docker pins Python and R package versions, and it also snapshots system software. Here that software comes straight from Ubuntu, and you can pin versions when that matters.
- **Quarto in the image**: the report is a Quarto document, so the container should render it with a known Quarto version (1.11.x in the template).
  - You may rely on a newer Quarto feature, and some people never update their systems.
  - The `RUN` line downloads the Quarto installer, installs it, and deletes the download, just as you would on your own computer.
- **uv**: still installed by copying the `uv` binary in from its own image (`COPY --from=ghcr.io/astral-sh/uv:0.13.7 ...`). After that, `WORKDIR /workspace` sets the working directory.

### 5. Where uv and renv install packages, and environment variables ([32 Python and R in one image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html))

*00:20:07–00:25:08*

- **Copying the lockfiles in**: `pyproject.toml`, `uv.lock` and `.python-version` are copied into the working directory, and then `uv sync` runs.
- **`uv sync --locked`**: stops if `pyproject.toml` and `uv.lock` disagree. It is an extra safety layer, not strictly required.
  - Without it, a package added to `pyproject.toml` but never relocked can slip through silently and get "fixed" on a later sync, and no one knows why.
- **Where `uv sync` installs by default**: into a `.venv` folder in the current directory. `uv run` then runs everything from there.
  - Check with `uv run which python`, or in Positron by clicking the interpreter and looking at its path.
- **Why `/opt/venv`**: at run time the project folder is mounted over `/workspace`. On the instructor's Mac that folder contains its own `.venv`, built for macOS.
  - If the image's environment were also in `/workspace/.venv`, the mount would replace it with the Mac one, built for a different operating system.
  - The more complicated the project, the more likely it simply will not start.
- **The fix**: `ENV UV_PROJECT_ENVIRONMENT=/opt/venv` tells uv to create and use the environment in `/opt/venv`. uv no longer cares that the mounted folder has a `.venv`.
- **Same idea for R**: `RENV_PATHS_LIBRARY=/opt/renv/library` tells renv where to keep R packages.
- **Environment variables**: tools read settings from them, much like the all-caps settings variables you put at the top of a script.

### 6. The SSH server as the default command (`CMD`) ([32 Python and R in one image](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html))

*00:25:08–00:27:00*

- **Commented-out `StrictModes no` line**: only needed for the Positron connection. A student reported in the general channel that Windows may need it too. The instructor's Mac does not, so it stays commented out unless it turns out to be required.
- **`CMD ["/usr/sbin/sshd", "-D"]`**: the default command when the container starts without any other command. Here it turns on the SSH server.
  - This is the part the instructor had oversimplified last time.
- **If you do not need Positron**: change the `CMD` to `bash` and everything else runs as normal.
  - With no `CMD` of your own, the base image's default applies, which here is also Bash. Some Dockerfiles have an explicit `CMD` and some do not.
- **The two pieces work together**: to get a terminal prompt back you need `-it`, and in Compose that means `stdin_open` and `tty`. Together with the `CMD`, these fixed last class's demo.

### 7. Running and entering the container with Compose

*00:27:00–00:31:42*

- **`docker compose up`**: starts the container. The tag it uses comes from the Compose file.
  - On the instructor's machine this first failed with "port is already allocated" (see *What went wrong live*).
- **`docker compose up --detach`**: starts the container in the background and gives your prompt back.
- **`docker compose ps`**: lists only the containers from this Compose file, which is handy when you have several. The output shows:
  - the full container name (`2026-11-25-docker-hub-analysis-env-1`);
  - the image and the running command (`/usr/sbin/sshd -D`);
  - the service name, uptime and ports.
- **`docker compose exec analysis-env bash`**: runs a command in the running service. You give the service name from the Compose file, then the command.
  - You land in `/workspace` because of `WORKDIR`, and your project files are there because of the volume mount.
  - It does the same as the long `docker run`, with far less typing.
- **The container is a separate computer**: running `docker ps -a` inside it gives `docker: command not found`, because Docker is not installed in the container. `exit` first, then run Docker commands on your own machine.
- **`docker ps -a`**: lists every container on the machine, running or exited, not just this project's. The instructor's list included containers left running or exited from the day before.

### 8. Working inside the container from Positron over SSH ([34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works))

*00:31:42–00:38:05*

- **Why SSH and not the containers extension**: VS Code has a Microsoft "Remote - Containers" extension that connects directly to Docker containers.
  - Forks of VS Code, such as Positron and Cursor, cannot use Microsoft's extensions. The Positron team is rewriting many of them.
  - Remote SSH exists in Positron (and in VS Code) and is a perfectly valid way to connect.
- **Why run on another machine at all**: your machine may be too slow or short on cores or RAM. A long job can also keep running on a machine at home while you take your laptop elsewhere and reconnect later.
- **Connecting**: you need the user and the host.
  - In Docker you are `root`, the system administrator.
  - The host is `localhost:2222`.
  - It is like connecting to JupyterLab, but from Positron instead of a browser.
- **What you see once connected**:
  - Positron's terminal prompt says `root`, not your name.
  - `pwd` shows `/root`, and `cd /workspace` shows the mounted files.
  - **Open Folder** browses the container's filesystem. Its `/workspace` happens to be your project folder, because of the mount.
- **Ways to work**:
  - Work locally without Docker to save resources, then re-run everything in the container on a clean machine as a final check.
  - Or keep both running and double-check on each system.
  - Both are valid. This setup also stands in for parts of cloud computing.
- **The container as a reset button**: you can try a new package, or even a Python downgrade, in the container. If it breaks, turn the container off and on again and it resets. That resets the whole computer, not just your packages.

> [!WARNING]
>
> Don't render a Quarto document in two places at the same time (locally and in the container). Both write the same intermediate Markdown files and outputs in the shared folder. Only render in one place.

### 9. Why GitHub Actions builds the image ([35.1 One image, one kind of processor](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor))

*00:38:07–00:43:00*

- **`.github/workflows/`**: a file in this folder is a GitHub Actions workflow. It tells GitHub to automate tasks whenever the repository changes in ways that meet set criteria.
  - The course textbook, the student repository and the 521 textbook all have such files.
  - The full deep dive comes in DSCI 524.
- **The CPU architecture problem**: Docker fixed the operating system problem, since everything is now Linux. An image is still built for one kind of processor.
  - The instructor's image, built on an ARM (Apple M1) Mac, will not simply work on an Intel-based Windows machine without rebuilding. It might run until some R or Python package fails.
- **This year's approach**: rather than having every student set up multi-platform builds locally, GitHub builds the image. In the milestone, students copy the file, add credentials, and that is it.
- **Triggers in `publish-dockerhub.yml`**:
  - `workflow_dispatch` lets you trigger the workflow by hand.
  - `push` triggers it on a push to any branch (`'**'`).
  - `paths:` limits pushes to changes in environment files: `Dockerfile`, `pyproject.toml`, `uv.lock`, `.python-version`, `renv.lock`, `.Rprofile`, `renv/activate.R` and the workflow itself.
- **Why limit the paths**: last year the image build took about 30 minutes, and a typo fix in the analysis should not trigger a rebuild.
  - Free CI is never free forever. The organisation has roughly 1,000 free GitHub Actions minutes per month, and 30-minute builds from everyone would use them up fast.
- **Image name**: `IMAGE_NAME` is built from `secrets.DOCKER_USERNAME` and the repository name, so your username is not typed into a file the whole world can see.

### 10. What the publish workflow does, and image tags ([35.4 On GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions))

*00:43:00–00:48:50*

- **Two machines**: a build matrix runs the same job on `ubuntu-latest` (Intel/AMD, `amd64`) and `ubuntu-24.04-arm` (ARM, `arm64`). Each runs `docker build`, so you get two images.
- **Steps in the build job**:
  1. Make the image name lowercase. Docker Hub does not allow capital letters, and some repository and user names have them. This uses `tr '[:upper:]' '[:lower:]'`.
  2. Check out (clone) the repository.
  3. Log in to Docker Hub with `docker/login-action`, using the username and password secrets.
  4. Build, tagging the image with the architecture.
  5. Push. Two machines means two pushes.
- **Combine job**: `docker buildx imagetools create` bundles the two images under one name.
  - This is how `docker pull rocker/r-ver:...` gives each computer the right image for its CPU.
  - Doing this locally needs extra emulation software, which is why students simply copy the workflow.
- **Versioned tags**: an image always needs a tag that says which version it is. `rocker/r-ver:4.6.2` says its version explicitly.
  - Here the tag is `sha-` plus the first seven characters of the commit hash.
- **Update-compose job**: the workflow runs Git commands that commit the new tag back into your own `docker-compose.yml`, so the Compose file always points at the newest published image.

> [!WARNING]
>
> Do not use `:latest` in this course. `latest` does not update itself. It only points at whatever image was last explicitly tagged `latest`, so if nobody re-tags it you silently get an old image back. For stability you want a specific version anyway, so tag and refer to images by version (here the `sha-` commit tag).

### 11. Storing credentials as GitHub Secrets ([64.2 Storing and using GitHub Actions credentials safely via GitHub Secrets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets))

*00:58:09–01:06:01*

- **Seeing the failure**: the repository's **Actions** tab lists every workflow run. The "Publish image to Docker Hub" run was failing because it could not log in, so it could not push.
- **Where secrets go**:
  1. Open the repository's **Settings**, not your account settings.
  2. Go to **Secrets and variables** → **Actions**.
  3. Click **New repository secret**, and enter a name and a value.
- **Matching names**: the name must match what the workflow reads after `secrets.`. The demo file reads `DOCKER_USERNAME` and `DOCKER_PASSWORD`, all caps. If you mistype the name in one place, it has to be mistyped identically in the other.
  - The instructor has opened an issue to rename `DOCKER_PASSWORD` to a token name, to prompt the right thinking.
  - Whatever names your workflow file uses are the names to enter.
- **Tokens, not passwords**: with two-factor authentication on, Docker Hub will not accept your login password. You create a personal access token on Docker Hub, and that token becomes your "password".
  - GitHub works the same way, as seen in 521.
  - So do AWS, Google, Snowflake and Databricks, and publishing a dashboard in DSCI 532. The button may be named differently, but it does the same thing.
- **Secrets in your own code**: keep credentials out of the code base. Read them from environment variables, and prompt the user if the variable is missing.
  - In Python, use `os.environ` / `os.getenv` from the `os` module.
  - In R, use `Sys.getenv()`.
- **Milestone 2 in one line**: copy the workflow file, set up the two secrets, and it should just work. Expect the GitHub Actions bot to commit the updated tag directly to `main` or to your pull request's branch.

> [!WARNING]
>
> Once you save a secret you can never see its value again, on GitHub or any similar service. You can edit, or delete and recreate it, but you cannot read it back, so keep track of what you entered.

### 12. Rendering the report inside the container ([32.5 Render reports in both languages](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#render-reports-in-both-languages))

*01:06:01–01:09:30*

- **Chaining automations**: in Milestone 4, GitHub will also run the analysis in your container automatically.
  - The course textbook already publishes itself this way: check out, set up Quarto and uv, install dependencies, set up R, render the book, and push.
  - The textbook does this without a container, but it could use one.
- **Running a command in the container**: `docker compose exec analysis-env <command>`. With `bash` you get a shell; with a render command it renders.
- **Plain `quarto render` fails**: the container has no Python outside uv, so Quarto cannot find a Python with Jupyter and `yaml`.
- **`uv run quarto render reports/report-python.qmd` works**: it is the same command you would run on your own computer, passed to the container.
  - All the compute happens in the container, which gives confidence the image will also work when GitHub Actions runs it.
- **Why this matters next week**: you will break your code into smaller scripts, which is a lesson in refactoring. Automated runs check that the whole analysis still executes from start to finish.

### 13. Introducing data validation ([37 Data validation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html))

*01:09:30–01:11:55*

- **An aside on languages**: two groups are running R projects even though no one raised a hand when asked. They are not in trouble, but the instructor needs to know.
- **Where validation fits**: you load data, maybe pre-process it, then fit a model in its own pipeline. Before you rely on any of it, check that your assumptions about the data are actually true.
- **What students do now**: many check by eye, for example with filtering code using `.loc` in pandas, tables of unique values, `value_counts()`, or `count()` in the tidyverse.
- **What validation adds**: these checks are written as code, so they run every time. This is a task for next week.
- **Getting the environment ready**: before running the example, the instructor had to run `uv sync` so Python found the project's environment.

### 14. Validating the penguins data with pointblank ([41.2 Checking values](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-values))

*01:11:55–01:17:28*

- **The two main packages**: pointblank and Pandera are the two main validation packages for next week. The instructor's own approach is to do as many checks as possible in pointblank, then fill the gaps with Pandera. You may prefer otherwise.
- **Installing**: `uv add pointblank` and `uv add palmerpenguins`. These update `pyproject.toml` and, because it is `uv add`, the lock file with their dependencies.
- **Where the data is missing** ([41.1](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#where-are-the-missing-values)): `pb.missing_vals_tbl()` shows the missing values in each column, grouped into blocks of rows (for example rows 1–34).
  - This matters because data is often collected sequentially. Perhaps the first 30 penguins just would not stand on the scale properly, and a systematic gap like that shows up here.
- **Building a validation**: `pb.Validate()` takes the data and a report label, plus `thresholds` for **warning**, **error** and **critical** (for example 1%, 5% and 10% of rows failing).
  - For missingness you might expect zero failures. For out-of-range values, some failures may be acceptable.
- **Checks shown**:
  - `col_vals_in_set()` checks that a categorical column has only the expected categories.
  - `col_vals_between()` checks that numeric values fall between a left and a right value. `na_pass=True` ignores missing values, which are dealt with separately.
  - `rows_distinct()` checks that every row is distinct.
  - There is a function for almost every check. Next week your job is to choose the ones relevant to each column.
- **`interrogate()` is lazy evaluation**: the chained steps calculate nothing until `interrogate()` runs, like `collect()` with databases in R. This lets the system optimise.
- **The report**: displaying the object gives a report. The species check hit **critical**, because the instructor had deliberately left out Gentoo, so every Gentoo penguin failed. Catching this early is the point: then you go and fix it.

### 15. Splitting passing and failing rows, and handing off work ([41.4 Splitting the passing and failing rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows)

*01:17:28–01:20:02*

- **Sundered data**: the reason the instructor likes pointblank. After interrogating, you can get one data frame of rows that passed and another of rows that failed.
  - In the demo, the failing rows were all Gentoo penguins.
- **Not blocking teammates**: one person works on validation and cleaning, and saves out the data that passes. Teammates build on that data while the problems are fixed.
  - For example, someone can do the train-test split and fit a linear regression on the good data.
- **Improving the data over time**: as validation issues are fixed, you keep updating the passing data set.
- **pointblank in R**: it exists as an R package with almost the same code; use a pipe instead of the `.` method chain.
- **Next week**: you will get a list of required checks. Look across the packages to see which one makes each check easiest to write.

## Not reached in class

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

## Commands from class

### Cloning the repository made from the template

```bash
cd ~/git
git clone git@github.com:chendaniely/2026-11-25-docker-hub.git
cd 2026-11-25-docker-hub
ls                       # Dockerfile, docker-compose.yml, pyproject.toml, uv.lock, renv.lock, reports/ ...
positron .               # open the project in Positron
```

### Building and starting the container with Compose

```bash
docker compose build          # reads build: and image: from docker-compose.yml
docker compose up             # failed: port 2222 already allocated
docker compose up --detach    # start in the background, prompt comes back
docker compose ps             # only this Compose file's containers
```

### Entering the container

```bash
docker compose exec analysis-env bash   # service name from the Compose file, then the command
pwd                                      # /workspace (from WORKDIR)
ls                                       # the mounted project files
exit                                     # leave the container
docker ps -a                             # every container on the machine, running or exited
```

### Committing the edited config files

```bash
git status                     # modified: .github/workflows/publish-dockerhub.yml, docker-compose.yml
git add .
git commit -m "delete comments"
git push origin main
```

This push is what triggered the workflow runs seen on the repository's [Actions](https://github.com/chendaniely/2026-11-25-docker-hub/actions) tab. The "delete comments" commit is in the [commit history](https://github.com/chendaniely/2026-11-25-docker-hub/commits/main).

### Rendering the report in the container

```bash
docker compose exec analysis-env quarto render reports/report-python.qmd          # fails: no Python outside uv
docker compose exec analysis-env uv run quarto render reports/report-python.qmd   # works
```

### Preparing the pointblank example (spoken in class, not in the log)

```bash
uv sync                  # so Python finds the project's environment
uv add pointblank
uv add palmerpenguins
```

### What went wrong live

- **`docker compose up` could not bind the port**: the log shows:

  ```
  Bind for 0.0.0.0:2222 failed: port is already allocated
  ```

  `docker ps -a` showed the cause. A container from the previous day, `2026-11-25-docker-validate-analysis-env-1`, was still up with `0.0.0.0:2222->22/tcp`. The instructor re-ran `docker compose up --detach`, and the container started, but `docker compose ps` lists its port only as `22/tcp`, with no host port. Port 2222 still belonged to the old container. The instructor deliberately left the old one running, so the new container could not publish 2222. Stopping whichever container holds the port frees it.
- **Running Docker inside the container**: `docker ps -a` at the `root@...:/workspace#` prompt gave `bash: docker: command not found`. The container does not have Docker. Running `exit` first, then `docker ps -a` on the host, worked.
- **A typo**: `gi tpush origin main` gave `zsh: command not found: gi`, fixed by retyping `git push origin main`.
- **`quarto render` without `uv run`**: in the container this failed with:

  ```
  ModuleNotFoundError: No module named 'yaml'
  ...
  Jupyter is not available in this Python installation.
  ```

  Quarto had looked for a system Python, but the container's Python packages live only in the uv environment in `/opt/venv`. Prefixing with `uv run` fixed it, and the kernel started and both cells executed.

## Assignments

- [ ] Milestone 2: copy the `publish-dockerhub.yml` workflow into your project's `.github/workflows/` folder. Add `DOCKER_USERNAME` and `DOCKER_PASSWORD` (a Docker Hub personal access token) as repository secrets, and expect the Actions bot to commit the new image tag to `docker-compose.yml` ([student repository](https://github.com/UBC-MDS/DSCI_522_dsci-workflows_students)).
- [ ] Next week: write data validation checks for your project's data with pointblank and/or Pandera, from the list of checks you will be given ([student repository](https://github.com/UBC-MDS/DSCI_522_dsci-workflows_students)).

---

- prompt: prompt-notes.md @ 420acc6
- prompt-hash: 7e4c2b128a1b
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md
- generated: 2026-12-02
