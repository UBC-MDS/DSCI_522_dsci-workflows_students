# Docker Compose, publishing images from GitHub Actions, and data validation: review questions, tier 3 — Apply

Date: 2026-11-26

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Starting the project from a template repository

*00:00:00–00:05:52*

- **Q:** You want your own copy of the `docker-uv-renv` reference project. It should have its own name and no link back to the original repository. Should you fork it or use **Use this template**?
    - **A:** Use **Use this template** and create a repository from it. A fork keeps its connection to the original source, and you can't really change things like its name. A template copies the files over and breaks every tie to the original repository. *(00:02:34)*

- **Q:** You are creating your project repository from the template, and it will later use the GitHub automation that publishes your image. What visibility should you choose?
    - **A:** Make the repository public. The automation set up later in the project depends on it. Everything else (naming, cloning) works like any normal repository. *(00:03:34)*

- **Q:** Over the program, you settle on a project layout you like, and you keep copying the same files into each new repository. How can you stop doing that by hand?
    - **A:** Create a GitHub repository with all those files set up, and use it as a template for new projects. Nothing stops you from using your own repository this way. *(00:03:09)*

## 2. Reviewing Docker Compose: services, names and image tags

*00:05:52–00:12:36*

- **Q:** Your README tells teammates to paste a long `docker run` command with `-v`, `-e` and `-p` flags. Someone needs to change one of the values. How do you make that easier?
    - **A:** Move the flags into `docker-compose.yml`. To change a value, you edit the file, then run a `docker compose` command, which reads that file. Editing a long pasted command in several places means arrowing back through it, which is tedious. *(00:08:07)*

- **Q:** In `docker-compose.yml` you set `image: chendaniely/docker-uv-renv` and build it. A teammate still can't get your updated image. What did you skip?
    - **A:** You never pushed it to Docker Hub. A `username/...` name only says where the image would go. Like a Git commit you never push, your teammates can't pull the update until it is pushed. *(00:11:42)*

- **Q:** You tag your local image `username/image-name` from the start, so it matches the name you will push to Docker Hub. What changes when you run it locally?
    - **A:** Your normal `docker run` commands now have to use the full `username/something` name. In return, you don't confuse what you build locally with what gets pushed. *(00:11:07)*

- **Q:** In a course file you see a line that starts with a single `#`, under a comment that starts with `##`. How do you switch the single-`#` line on?
    - **A:** Delete its single `#`. In the course files, `##` marks a real comment, and a single `#` marks a line of code that you can toggle on or off. *(00:12:01)*

## 3. The Compose fix: `stdin_open`, `tty`, ports and volumes ([34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works))

*00:12:36–00:16:20*

- **Q:** You run `docker compose up`, and the container turns off immediately. With `docker run`, you would have used `-it` to get a prompt. What do you add to the service in `docker-compose.yml`?
    - **A:** Add `stdin_open: true` and `tty: true`, the Compose form of `-i` and `-t`. Without them you never asked for a terminal, so the container started with nothing to do and shut down. *(00:12:57)*

- **Q:** The container's SSH server listens on port 22, but something on your computer already uses port 22. How do you write the `ports:` entry?
    - **A:** Use a different number on the left of the colon and keep 22 on the right, as in `"2222:22"`. The right-hand side is the container, and the left-hand side is the port your computer connects through. It's like a second JupyterLab moving from 8888 to 8889. *(00:14:01)*

- **Q:** You run the container from your project folder with `volumes: - .:/workspace`. Where do your project files appear inside the container?
    - **A:** They appear in `/workspace`, at the root of the container's filesystem. This line is the Compose form of `-v`: it takes the current working directory and mounts it at `/workspace`. *(00:14:39)*

- **Q:** You won't connect to the container from Positron. Do you need the `2222:22` port line and the `~/.ssh/id_ed25519.pub` key mount?
    - **A:** No. Those two parts exist only so Positron can connect to the container over SSH. Nothing about them is required, and which IDE you use can't be checked. *(00:15:15)*

## 4. Building the image and reading the `Dockerfile` ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:16:20–00:20:07*

- **Q:** `docker-compose.yml` is in your current directory and has `build: .` and `image: chendaniely/docker-uv-renv`. How do you build the image without typing a `docker build` command, and what tag will it get?
    - **A:** Run `docker compose build`. Compose reads `build:` to find the `Dockerfile`, and `image:` to tag the result as `chendaniely/docker-uv-renv`. *(00:16:54)*

- **Q:** Your group's project is Python only, but your `Dockerfile` starts `FROM rocker/r-ver:4.6.2`. What should you change, and what does it save?
    - **A:** Start from `ubuntu:26.04` instead. The rocker image takes about 1.4 GB on disk and plain Ubuntu about 180 MB. Everyone would otherwise download and store an extra gigabyte they don't need. *(00:17:19)*

- **Q:** Your report uses a feature from Quarto 1.11, and a teammate's render fails immediately because their Quarto is old. How do you prevent this with your image?
    - **A:** Install a pinned Quarto version in the image, so the container builds the document with the same Quarto everyone uses. The `RUN` line downloads the Quarto installer, installs it, then deletes the file. Some people don't update their systems. *(00:18:49)*

- **Q:** Inside your container you try to edit a file, but there's no text editor, and you also plan to connect from Positron. What goes in the `apt-get install` line?
    - **A:** Add system tools such as `nano` (and `git`). For the Positron connection, `openssh-server` must be installed too. These are system software from Ubuntu, not Python or R packages, so `apt-get` installs them. *(00:18:05)*

## 5. Where uv and renv install packages ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:20:07–00:25:08*

- **Q:** You add a package to `pyproject.toml` but don't relock. Your `Dockerfile` then runs `RUN uv sync --locked`. Predict what happens.
    - **A:** The build stops, because `--locked` quits if `pyproject.toml` and `uv.lock` don't match. Without it, `uv sync` reads only `uv.lock`, so the mismatch could slip through silently. It might get "fixed" on a later sync, and no one would know why. *(00:20:47)*

- **Q:** Your image installs its packages into the default `.venv` in `/workspace`. You then run it with your Mac's project folder mounted over `/workspace`. What goes wrong?
    - **A:** The Mac's own `.venv` overwrites the one built in the container. The container runs a different operating system, so its packages are replaced by Mac versions. The more complicated the project, the more likely it won't even start. *(00:22:43)*

- **Q:** How do you make `uv sync` in the image install somewhere the mount can't touch?
    - **A:** Set the environment variable `UV_PROJECT_ENVIRONMENT=/opt/venv`, so uv creates and uses the environment in `/opt/venv` instead of `/workspace/.venv`. uv then ignores the mounted folder's `.venv`, because it already knows to look elsewhere. *(00:23:18)*

- **Q:** Your R packages from `renv.lock` have the same problem. What do you set?
    - **A:** Point renv somewhere outside the mounted folder with an environment variable: `RENV_PATHS_LIBRARY=/opt/renv/library`. It is the same idea as uv: the tool reads a special variable that tells it where to keep packages. *(00:24:21)*

## 6. The SSH server as the default command (`CMD`) ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:25:08–00:27:00*

- **Q:** You don't care about the Positron connection, but your `Dockerfile` ends with `CMD ["/usr/sbin/sshd", "-D"]`. What can you change?
    - **A:** Change the `CMD` to Bash, and everything else runs as normal. `CMD` is only the default command a container runs when you start it without any input. *(00:25:51)*

- **Q:** You delete the `CMD` line from your `Dockerfile` altogether. What will the container run by default?
    - **A:** It runs the base image's default command, which for this image is also Bash. Some Dockerfiles have an explicit `CMD` and some don't. *(00:26:16)*

- **Q:** Your `CMD` gives Bash, but when you start the service with Compose you still get no prompt back. What else does the Compose file need?
    - **A:** It needs `stdin_open: true` and `tty: true`. A terminal prompt needs `-it`, and in Compose those two lines are `-it`. *(00:26:39)*

## 7. Running and entering the container with Compose

*00:27:00–00:31:42*

- **Q:** You run `docker compose up` and get `Bind for 0.0.0.0:2222 failed: port is already allocated`. How do you find what holds the port?
    - **A:** Run `docker ps -a` on your own machine. It lists every container on the computer, running or exited, not just this project's. Here it showed an older container from the day before still `Up 22 hours` with `0.0.0.0:2222->22/tcp`. That container has to be turned off before the new one can use 2222. *(00:31:03)*

- **Q:** `docker compose up` ties up your terminal. How do you start the service and get your prompt back?
    - **A:** Run `docker compose up --detach`. It starts the container in the background and returns your normal prompt, so you can keep running commands. *(00:27:51)*

- **Q:** You have several Compose projects running. How do you list only this project's containers, and what does the listing show?
    - **A:** Run `docker compose ps`. It shows the containers from this Compose file: the full name (`2026-11-25-docker-hub-analysis-env-1`), the image, the running command (`/usr/sbin/sshd -D`), the service, its uptime and its ports. *(00:28:04)*

- **Q:** The `analysis-env` service is running in the background, and you want a shell inside it. What do you type, and where do you land?
    - **A:** Run `docker compose exec analysis-env bash`: the service name from the Compose file, then the command. You land in `/workspace` because of `WORKDIR`, with your project files there because of the volume mount. *(00:29:43)*

- **Q:** At the `root@...:/workspace#` prompt, you run `docker ps -a` and get `bash: docker: command not found`. What do you do?
    - **A:** Run `exit` to leave the container, then run `docker ps -a` on your own machine. The container is a separate computer, and Docker isn't installed in it. *(00:30:20)*

## 8. Working inside the container from Positron over SSH ([34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works))

*00:31:42–00:38:05*

- **Q:** You work in Positron and look for VS Code's Docker remote-containers extension, but you can't use it. How can you still work inside the container?
    - **A:** Use Remote SSH, which Positron has, to connect to the SSH server running in the container. Microsoft's own extensions aren't available in VS Code forks such as Positron or Cursor. Remote SSH is a perfectly valid way to connect. *(00:32:41)*

- **Q:** With the container running and `2222:22` in the Compose file, what user and host do you give Positron to connect?
    - **A:** Connect as `root` on `localhost:2222`. In a Docker container you are `root`, the system administrator. The container's SSH server is reached through your computer's port 2222, much like connecting to a running JupyterLab. *(00:34:18)*

- **Q:** You've connected Positron to the container, and the terminal shows `root`. `pwd` prints `/root`. How do you get to your project files?
    - **A:** Run `cd /workspace`, or use **Open Folder** and choose `/workspace`. The file panel then shows the container's files. They happen to be your local project files, because of the volume mount. *(00:35:11)*

- **Q:** Your report is open locally and in the container, and you're about to render it in both at once. What should you do instead?
    - **A:** Render in only one place. Rendering creates intermediate Markdown files and then the HTML or PDF, and both renders would write to the same files in the shared folder. You can still run code in both places. *(00:36:41)*

- **Q:** A new package needs an older Python, and downgrading might touch much of your analysis. Where can you try it safely, and how do you undo it if it breaks?
    - **A:** Try it in the container. If something goes wrong, turn the container off and back on, and it resets. That is a reset button for the whole computer, not just your code and packages. *(00:37:49)*

## 9. Why GitHub Actions builds the image ([35.1 One image, one kind of processor](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor))

*00:38:07–00:43:00*

- **Q:** You build your image on an Apple M1 Mac and hand the built image to a teammate with an Intel Windows machine. Predict what happens.
    - **A:** It won't work as is, or it may run until some R or Python package fails. Docker fixed the operating-system problem, since everything is Linux, but an image is still built for one CPU architecture. The teammate would have to rebuild it, or GitHub Actions can build it for both processors. *(00:39:46)*

- **Q:** `publish-dockerhub.yml` is in your repository. You fix a typo in your report and push. Does the image rebuild?
    - **A:** No. The `push` trigger has a `paths:` list of environment files only (`Dockerfile`, `pyproject.toml`, `uv.lock`, `.python-version`, `renv.lock`, `.Rprofile`, `renv/activate.R` and the workflow itself). A typo fix shouldn't start a build that once took 30 minutes and uses up the free Actions minutes. *(00:41:38)*

- **Q:** You `uv add` a package on a feature branch and push the updated `pyproject.toml` and `uv.lock`. Does the workflow run?
    - **A:** Yes. The push trigger covers any branch (`'**'`), and `uv.lock` is in the `paths:` list. A change to an environment file means the container should be rebuilt. *(00:42:23)*

- **Q:** You need the image rebuilt, but you haven't changed any of the listed environment files. How do you trigger the workflow?
    - **A:** Run it by hand. The `workflow_dispatch` trigger lets you start the workflow manually, not only on pushes. *(00:42:29)*

## 10. What the publish workflow does, and image tags ([35.4 On GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions))

*00:43:00–00:48:50*

- **Q:** Your Docker Hub username or repository name has capital letters, such as `DSCI` in the name. What would break, and what in the workflow handles it?
    - **A:** Docker Hub doesn't allow capital letters in image names, so pushing under that name would fail. The workflow's first step turns the image name to lowercase with `tr '[:upper:]' '[:lower:]'`. *(00:43:34)*

- **Q:** The build job ran on `ubuntu-latest` and `ubuntu-24.04-arm` and pushed two images. What does the next job do, and what does a teammate get when they pull?
    - **A:** It runs `docker buildx imagetools create` to combine the two images under one name. A teammate pulling that name gets the image for their own CPU, just as `docker pull rocker/r-ver` does. Doing this locally needs extra emulation software, which is why the workflow is copied as is. *(00:45:10)*

- **Q:** You keep referring to your image as `:latest`, and you rebuild without re-tagging. What does pulling `:latest` give you?
    - **A:** You get whatever image was last tagged `latest`, which is the old one. `latest` doesn't update itself; it is just a name humans read as "newest". `:latest` is not allowed in this course. Use a specific version, here the `sha-` tag from the first seven characters of the commit hash. *(00:47:02)*

- **Q:** The workflow succeeds, and soon after, `docker-compose.yml` on your branch has a commit you didn't write. What happened, and what do you do?
    - **A:** The workflow's last job ran Git commands to write the new `sha-` tag into your `docker-compose.yml`, then committed and pushed it to the branch you pushed. Pull the change, so your Compose file points at the newest published image. *(00:48:12)*

## 11. Storing credentials as GitHub Secrets ([64.2 Storing and using GitHub Actions credentials safely via GitHub Secrets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets))

*00:58:09–01:06:01*

- **Q:** On your repository's **Actions** tab, the "Publish image to Docker Hub" run fails because it can't log in. In order, how do you give it credentials?
    - **A:** Open the repository's **Settings** (not your account settings), then **Secrets and variables** → **Actions**, then **New repository secret**. Enter a name and a value, and repeat for the second secret. With the credentials there, the login step passes and the push to Docker Hub can run. *(00:59:55)*

- **Q:** Your `publish-dockerhub.yml` reads `secrets.DOCKER_USERNAME` and `secrets.DOCKER_PASSWORD`. You save a secret named `DOCKERHUB_TOKEN`. Will the login work?
    - **A:** No. The secret's name must match what the workflow reads after `secrets.` exactly, so create `DOCKER_USERNAME` and `DOCKER_PASSWORD` in all caps. If a name is mistyped in one place, it must be mistyped identically in the other. *(01:03:20)*

- **Q:** Two-factor authentication is on for your Docker Hub account, and putting your login password into `DOCKER_PASSWORD` fails. What do you use instead?
    - **A:** Create a personal access token on Docker Hub and use it as the password value. With two-factor authentication on, your login password won't work. GitHub works the same way, and so do other cloud services. *(01:01:40)*

- **Q:** You saved a secret a week ago and now need to check what you entered. What can you do?
    - **A:** You can't read it back. Once you hit save, you never see the value on screen again, on GitHub or similar services. You can only edit the secret, or delete and recreate it, so be mindful of what you enter. *(01:01:20)*

- **Q:** Your Python script needs a database password and must run automatically. How do you supply it without putting it in the code?
    - **A:** Read it from an environment variable with the `os` module (`os.environ` or `os.getenv`), and prompt the user if the variable doesn't exist. In R, get it with the `Sys.getenv` family of functions. *(01:04:15)*

## 12. Rendering the report inside the container ([32.5 Render reports in both languages](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#render-reports-in-both-languages))

*01:06:01–01:09:30*

- **Q:** You run `docker compose exec analysis-env quarto render reports/report-python.qmd` and get `ModuleNotFoundError: No module named 'yaml'` and "Jupyter is not available". What fixes it?
    - **A:** Run `docker compose exec analysis-env uv run quarto render reports/report-python.qmd`. The container has no Python outside uv, and the project's packages live only in the uv environment. Prefixing with `uv run` makes it the same command you'd run on your own computer. *(01:07:46)*

- **Q:** Your analysis renders locally. Before you push, you want to check that it also runs on a clean machine, the way GitHub Actions will run it. In order, what do you run?
    - **A:** Start the service with `docker compose up --detach`. Then run `docker compose exec analysis-env uv run quarto render reports/report-python.qmd`. All the compute happens in the container, not your machine, which gives you confidence it will work when GitHub runs it. *(01:08:12)*

- **Q:** Next week you'll split your analysis into smaller scripts. What should keep running so you notice if you break the analysis?
    - **A:** An automated run of the whole analysis, from start to finish. It checks that everything still executes all the way through after you refactor. *(01:08:54)*

## 13. Validating the penguins data with pointblank ([41.2 Checking values](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-values))

*01:11:55–01:17:28*

- **Q:** You run the pointblank example and the import fails: the package isn't installed, and neither is the penguins data. What do you run, and which files change?
    - **A:** Run `uv add pointblank` and `uv add palmerpenguins` in the terminal. `pyproject.toml` updates, and because you used `uv add`, `uv.lock` also updates with both packages and their dependencies. *(01:13:02)*

- **Q:** You suspect that values in your data set may be missing for a systematic reason, for example in the first rows collected. Which pointblank function shows you?
    - **A:** Use `pb.missing_vals_tbl()`. It shows where values are missing in each column, grouped into blocks of rows. Data is often collected sequentially, so a cluster of gaps can reveal a reason for the missingness. *(01:13:42)*

- **Q:** You check `species` with `col_vals_in_set()` against only Adelie and Chinstrap, with `thresholds` (1%, 5%, 10%) for warning, error and critical. Predict the report.
    - **A:** The species step hits critical, because every Gentoo penguin fails: Gentoo isn't in the set, and far more than 10% of rows fail. Fix the set to include Gentoo. Catching wrong assumptions like this is the point of an early data check. *(01:17:28)*

- **Q:** You set thresholds for a missingness check and for a range check. Should they be the same?
    - **A:** Not necessarily. If you expect no missing values, the missingness threshold is zero. For out-of-range values, some failures may be acceptable, so warning, error and critical can be set at different levels. *(01:15:27)*

- **Q:** You want to check that `bill_length_mm` falls within a range, and missing values shouldn't count as failures. What do you write?
    - **A:** Use `col_vals_between()` with the column, a `left` and a `right` value, and `na_pass=True`. Missing values then pass, and missingness gets its own check. *(01:16:10)*

- **Q:** You chain `col_vals_in_set()`, `col_vals_between()` and `rows_distinct()` onto `pb.Validate()`, but nothing is checked yet. What's missing?
    - **A:** A final `.interrogate()`. pointblank uses lazy evaluation: the steps are only set up, and nothing is calculated until you call `interrogate()`. It's like `collect()` at the end of a database query in R. *(01:16:40)*

## 14. Splitting passing and failing rows, and handing off work ([41.4 Splitting the passing and failing rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows))

*01:17:28–01:20:02*

- **Q:** Your validation found problem rows, but a teammate is waiting to do the train-test split and fit a model. How do you avoid blocking them?
    - **A:** Split the interrogated data with `get_sundered_data(type="pass")` and `get_sundered_data(type="fail")`. Save the passing rows and hand them over, so your teammate can build on data that works. You fix the failing rows and keep updating the passing data set over time. *(01:18:29)*

- **Q:** You run the species check without Gentoo and pull out the failing rows. Predict what they contain.
    - **A:** They are all Gentoo penguins, because only Gentoo fell outside the expected set. *(01:18:08)*

- **Q:** Your group's project is in R, and you want to use the pointblank checks you wrote in Python. What do you change?
    - **A:** Use the pointblank package for R. The code is almost the same, except you use a pipe operator instead of the `.` method chain. *(01:19:46)*

- **Q:** You're given a list of required checks. Some are awkward to write in pointblank. How do you proceed?
    - **A:** Look across the packages for each check, and use whichever makes it easier to write. pointblank and Pandera are the two main options. One way to work is to do as many checks as possible in pointblank, then fill the gaps with Pandera. *(01:12:16)*

---

- prompt: prompt-recall-3-apply.md @ 65eb21c
- prompt-hash: 49276171f719
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ ee19f5d639bc, links and section references removed, diagrams removed
