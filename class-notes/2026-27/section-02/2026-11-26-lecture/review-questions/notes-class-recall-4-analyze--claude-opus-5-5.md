# Docker Compose, publishing images with GitHub Actions, and pointblank validation: review questions, tier 4 — Analyze

Date: 2026-11-26

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Starting the project from a template repository

*00:00:00–00:05:52*

- **Q:** Distinguish creating `2026-11-25-docker-hub` with **Use this template** from forking the same repository. Cover three points: the link to the original, control over the name, and whether you can reuse the source as a starting point again.
    - **A:** A fork keeps its connection to the original source repository, and you can't really change its name. The instructor said you "lose the ability of doing this again." A template copies the files into a brand-new repository and breaks every tie to the original. You name the new repository yourself, and the template stays available as a starting point for future projects. That reuse is why the instructor suggested keeping your own template repository for setups you like. *(00:02:34)*

## 2. Reviewing Docker Compose: services, names and image tags

*00:05:52–00:12:36*

- **Q:** Break a long `docker run` command from class into its flags, and relate each flag to the line in `docker-compose.yml` that replaces it.
    - **A:** `-v` mounts a volume and becomes the `volumes:` list, for example `.:/workspace`. `-p` publishes a port and becomes `ports:`, for example `"2222:22"`. `-i` and `-t` become `stdin_open: true` and `tty: true`. The image name passed to `docker run` becomes `image:`, and `build: .` tells Compose where to find the `Dockerfile`. All of these sit under one service name, `analysis-env`, so `docker compose ...` reads them from the file instead of from a long command you must edit in several places. *(00:08:07)*

- **Q:** Examine the image name `chendaniely/docker-uv-renv` in `docker-compose.yml`. Separate what the `username/` prefix does on your own computer from what is needed before teammates can get the image.
    - **A:** On Docker Hub, an image name has the form `username/container-name`, as in `rocker/r-ver`. Using that form locally means the image you build has the same name as the one you'll push, so there is no confusion between the two. The only local cost is that `docker run` commands must spell out the full `username/...` name. The name alone does not publish anything. As with a Git commit that is never pushed, teammates never get an image that isn't pushed, so it "never really gets updated." *(00:11:30)*

## 3. The Compose fix from last class: ports and volumes

*00:12:36–00:16:20*

- **Q:** Separate the two sides of `ports: - "2222:22"` and of `volumes: - .:/workspace` in `docker-compose.yml`. Point out which side belongs to your computer and which to the container.
    - **A:** In `"2222:22"`, the right-hand side of the colon is the container: its SSH server listens on port 22. The left-hand side, 2222, is the port on your own computer that reaches the container's port 22. The instructor's computer already uses 22, so the host side had to be a different number, much as a second JupyterLab moves to 8889. In `.:/workspace`, the left side is your current working directory and the right side is the `/workspace` folder at the root of the container. *(00:13:55)*

## 4. Building the image and reading the `Dockerfile` ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:16:20–00:20:07*

- **Q:** Examine what happened when the class ran `docker compose build` with no other arguments. Which lines of `docker-compose.yml` told it what to build and what to call the result?
    - **A:** `docker compose build` looks in the Compose file in the current directory. `build: .` points it to the `Dockerfile` in that folder, and it then runs that file layer by layer, about 100 seconds in the log. `image:` supplies the tag, which is why the output shows the image named `chendaniely/docker-uv-renv` without the tag ever being typed. *(00:27:00)*

- **Q:** Break down the `Dockerfile` the class built. For each of these parts, say what it pins or provides: the base image, the `apt-get` line, the Quarto install, and the uv copy.
    - **A:** `FROM rocker/r-ver:4.6.2` supplies Ubuntu with R. A Python-only project could use the much smaller `ubuntu:26.04` instead, about 180 MB on disk rather than about 1.4 GB. The `apt-get` line installs system software such as `git`, `nano` and `openssh-server`, which the Positron demo needs; this snapshots system software, not just packages. The Quarto line downloads a specific Quarto release, installs it and deletes the download, so the report renders with a known Quarto version. Copying in `uv` lets the image install the project's Python packages. *(00:18:49)*

## 5. Where uv and renv install packages ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:20:07–00:25:08*

- **Q:** Deduce what would break if the image installed its Python environment in the default `.venv` under `/workspace`. Follow the chain from `uv sync` at build time, through the volume mount at run time, to running the project.
    - **A:** At build time, `uv sync` would create `.venv` in the working directory, `/workspace`, with Linux builds of the packages. At run time, Compose mounts the project folder over `/workspace`. On the instructor's Mac that folder has its own `.venv`, built for macOS, so the Mac version would overwrite the container's. Python packages built for another operating system would then be used inside Linux, and in a complicated project it "probably won't even start properly." `UV_PROJECT_ENVIRONMENT=/opt/venv` avoids this by putting the environment outside the mount, and `RENV_PATHS_LIBRARY` does the same for R. *(00:22:43)*

- **Q:** Relate `pyproject.toml`, `uv.lock` and `uv sync --locked` in the image build. Which file does `uv sync` actually read, and what does `--locked` catch?
    - **A:** `uv sync` installs only what `uv.lock` specifies. If someone adds a package to `pyproject.toml` but never relocks, the two files disagree and the environment is out of date. That mismatch can slip past silently and get "fixed" on a later sync, and "no one's going to know why." `--locked` makes `uv sync` quit if `pyproject.toml` and `uv.lock` don't match, which adds an extra safety layer. *(00:21:03)*

## 6. The SSH server as the default command (`CMD`) ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:25:08–00:27:00*

- **Q:** Last class, `docker compose` started a container that turned off immediately. Separate the pieces this class added to fix it, and point out what each one contributes.
    - **A:** Last time, nothing told Compose that a terminal was wanted, so "terminal gets turned off." `stdin_open: true` and `tty: true` are the Compose form of `docker run -it` and ask for an interactive terminal. `CMD ["/usr/sbin/sshd", "-D"]` sets the default command when the container starts without one, here running the SSH server. With the explicit `CMD` and the two Compose lines together, `docker compose up` kept the container running. If you don't need Positron, the `CMD` can be `bash` instead. *(00:27:10)*

## 7. Running and entering the container with Compose

*00:27:00–00:31:42*

- **Q:** `docker compose up` failed with `Bind for 0.0.0.0:2222 failed: port is already allocated`. Deduce the cause from the `docker ps -a` output, and relate it to what `docker compose ps` showed afterwards.
    - **A:** `docker ps -a` lists every container on the machine, not just this project's. It showed `2026-11-25-docker-validate-analysis-env-1`, left running from the day before ("Up 22 hours"), with `0.0.0.0:2222->22/tcp`. That old container already held host port 2222, so the new one could not bind it. After `docker compose up --detach`, `docker compose ps` listed only this Compose file's container, with its port as just `22/tcp`. The instructor chose not to stop the old container. *(00:31:03)*

- **Q:** After `docker compose exec analysis-env bash`, the instructor ran `docker ps -a` and got `bash: docker: command not found`. Distinguish which commands run on your own computer and which run inside the container, and explain the error from that.
    - **A:** `docker compose up`, `ps` and `exec` run on your own computer, where Docker is installed. `exec analysis-env bash` opens a shell inside the container, landing in `/workspace` because of `WORKDIR`, with the project files there because of the volume mount. The container is a separate computer that has no Docker installed, so Docker commands typed there fail. The instructor had to `exit` back to the Mac before `docker ps -a` worked. *(00:30:20)*

## 8. Working inside the container from Positron over SSH ([34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works))

*00:31:42–00:38:05*

- **Q:** Break down the Positron connection to the running container into its pieces, and relate each piece to the file that sets it up.
    - **A:** The `Dockerfile` installs `openssh-server`, and its `CMD` turns on the SSH server when the container starts. `docker-compose.yml` maps port 2222 on your computer to the container's port 22. It also mounts your SSH public key, the one made for GitHub, so you can log in. In Positron you connect as user `root`, because in Docker you are the system administrator, at `localhost` on that port. Once connected, the terminal says `root`, and opening `/workspace` shows your project files because of the volume mount. *(00:34:01)*

- **Q:** Separate the ways of working the instructor described with the mounted container, and point out the one thing you must not do when both your computer and the container use the same project folder.
    - **A:** One way is to work locally without Docker to save resources, then rerun everything in the container as a final check on a clean machine. Another is to run both at once and double-check your work on both systems. The container also works as a reset button: you can try a new package or a Python downgrade there, and turning it off and on resets the whole computer. The warning is never to render a Quarto document in two places at the same time. Both renders write the same intermediate Markdown and output files in the shared folder, so only render in one place. *(00:36:41)*

## 9. Why GitHub Actions builds the image ([35.1 One image, one kind of processor](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor))

*00:38:07–00:43:00*

- **Q:** Distinguish the two differences between the instructor's computer and a classmate's: which one Docker already fixes, and which one still needs the GitHub Actions workflow.
    - **A:** The instructor's Mac and a classmate's Windows laptop differ in operating system and in CPU architecture. Docker fixed the operating-system difference, because everything in the container is Linux. The image is still built for the processor it was built on, here an ARM-based M1 Mac. Without rebuilding, it may fail on an Intel-based machine, perhaps only once some R or Python package stops working. Instead of every student setting up builds for both processors, GitHub builds the image for them. *(00:40:09)*

- **Q:** Break down the triggers of `publish-dockerhub.yml` and deduce which of two pushes starts a build: one that fixes a typo in the analysis, and one that changes `uv.lock`.
    - **A:** `workflow_dispatch` lets you start the workflow by hand. `push` with `branches: '**'` reacts to pushes on any branch. `paths:` narrows that to the environment files, such as `Dockerfile`, `pyproject.toml`, `uv.lock` and `renv.lock`. So a push that changes `uv.lock` triggers a build, while a typo fix in the analysis does not. Builds once took about 30 minutes, and the organisation has roughly 1,000 free Actions minutes a month. *(00:41:38)*

## 10. What the publish workflow does, and image tags ([35.4 On GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions))

*00:43:00–00:48:50*

- **Q:** Break `publish-dockerhub.yml` into its three jobs, and relate what each one hands to the next.
    - **A:** The `build` job runs twice, on an Intel/AMD Ubuntu machine and an ARM Ubuntu machine. Each makes the image name lowercase, because Docker Hub rejects capitals, then checks out the repository, logs in to Docker Hub, builds, and pushes an image tagged with its architecture. The `combine` job then bundles the two images under one name with `docker buildx imagetools create`, so a pull gives each computer the image for its CPU. The `update-compose` job runs Git commands to commit the new tag back into your `docker-compose.yml`. *(00:44:39)*

- **Q:** Examine why this course forbids `:latest`. Relate how the `latest` tag gets set to what a teammate actually receives when they ask for it.
    - **A:** `latest` is only a name, and it does not update itself. It points at whatever image was last explicitly tagged `latest`. If a new image is not re-tagged, asking for `latest` silently gives you an old image back. The course aims for stability, so you want a specific version anyway. The workflow therefore tags images with the first seven characters of the commit hash, the way `rocker/r-ver` uses `4.6.2`. *(00:46:41)*

## 11. Storing credentials as GitHub Secrets ([64.2 Storing and using GitHub Actions credentials safely via GitHub Secrets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets))

*00:58:09–01:06:01*

- **Q:** The "Publish image to Docker Hub" run on the Actions tab was failing. Trace the failure back to its cause, then break down the fix from the repository settings to the line in the workflow that uses it.
    - **A:** The run could not log in to Docker Hub, so it could not push. The login step reads `secrets.DOCKER_USERNAME` and `secrets.DOCKER_PASSWORD`, and neither existed yet. The fix is in the repository's **Settings** (not your account settings), under **Secrets and variables** → **Actions** → **New repository secret**. The name you enter must match the workflow exactly, all caps; a typo would have to appear identically in both places. With 2FA on, the password value must be a Docker Hub personal access token. *(01:00:17)*

- **Q:** Point out where in the secrets workflow the instructor's warning applies, and what it rules out for you afterwards.
    - **A:** The warning applies the moment you click save on a secret. After that you can never see its value again, on GitHub or any similar cloud service. You can edit the value, or delete and recreate the secret, but you can't read it back. So the save step is the last time the token appears on screen, and you can never check what you entered. *(01:00:44)*

## 12. Rendering the report inside the container ([32.5 Render reports in both languages](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#render-reports-in-both-languages))

*01:06:01–01:09:30*

- **Q:** `docker compose exec analysis-env quarto render reports/report-python.qmd` failed with `No module named 'yaml'`, and the same command with `uv run` succeeded. Deduce the cause by separating where Python lives in the container.
    - **A:** The container has no ordinary Python installed. All its Python, including the packages Quarto needs to run Python code, lives in the uv environment in `/opt/venv`. Plain `quarto render` went looking for a system Python, found no `yaml` or Jupyter, and failed. `uv run quarto render ...` starts Quarto inside the project's environment, so the kernel started and both cells ran. The part after `exec analysis-env` is the same command you'd run on your own computer, and all the compute happens in the container. *(01:07:46)*

## 13. Validating the penguins data with pointblank ([41.2 Checking values](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-values))

*01:11:55–01:17:28*

- **Q:** Break down a pointblank validation as the class built it, from `pb.Validate()` to the report, and point out when each part actually computes anything.
    - **A:** `pb.Validate()` takes the data, a label for the report, and thresholds for warning, error and critical, such as 1%, 5% and 10% of rows failing. You chain checks onto it: `col_vals_in_set()` for categories, `col_vals_between()` with `na_pass=True` for numeric ranges, and `rows_distinct()`. Nothing is calculated while you chain the checks. Only `interrogate()` runs them, which is lazy evaluation, like `collect()` with databases in R. Displaying the result gives the report showing which threshold each step reached. *(01:16:40)*

- **Q:** The species check in the report reached **critical**. Deduce how this outcome came from the check as written and the thresholds that were set.
    - **A:** The `col_vals_in_set()` check on `species` left out Gentoo, so every Gentoo penguin failed it. Gentoo penguins are a large share of the rows, far above the critical threshold of 10%. The instructor said the check was "set up to error on purpose." This is the early warning validation should give you: you see it and then fix the check or the data. *(01:17:28)*

## 14. Splitting passing and failing rows, and handing off work ([41.4 Splitting the passing and failing rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows))

*01:17:28–01:20:02*

- **Q:** Relate pointblank's split into passing and failing rows to how a project team divides its work. Who works on which data frame, and what happens to the passing data over time?
    - **A:** After interrogating, pointblank gives one data frame of rows that passed and another of rows that failed; in the demo, the failing rows were all Gentoo penguins. The person doing validation saves out the passing data and hands it on. Teammates can then do the train-test split and fit a model, such as a linear regression, without being blocked. Meanwhile the validator works through the failing rows and keeps updating the passing data set as fixes land. *(01:18:29)*

---

- prompt: prompt-recall-4-analyze.md @ 65eb21c
- prompt-hash: 7dde50dd5ebf
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ ee19f5d639bc, links and section references removed
