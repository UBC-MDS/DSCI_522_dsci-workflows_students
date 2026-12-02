# Docker Compose, publishing images from GitHub Actions, and data validation with pointblank: review questions, tier 1 — Remember

Date: 2026-11-26

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Starting the project from a template repository ([32.1 The example project](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-example-project))

*00:00:00–00:05:52*

- **Q:** Which button on the repository's GitHub page did students click to start their own copy of the repository?
    - **A:** The green "Use this template" button, which creates a new repository from the template. *(00:00:08)*

- **Q:** State what a fork keeps that a repository created from a template does not.
    - **A:** A fork keeps its connection to the original source repository. A template only copies the files over and breaks every tie to the original. *(00:02:34)*

- **Q:** What visibility did the instructor ask students to give the repository they created from the template?
    - **A:** Public. *(00:03:34)*

- **Q:** In which later course did the instructor say students will review the automation shown in this session again?
    - **A:** DSCI 524. *(00:03:40)*

- **Q:** What `git clone` command did the instructor run to get the class repository?
    - **A:** `git clone git@github.com:chendaniely/2026-11-25-docker-hub.git` *(00:04:09)*

- **Q:** What did the instructor call this repository in relation to the course?
    - **A:** The reference repository for everything students need in this class. It is the big template repository that Sky put the breast cancer example on top of. *(00:04:21)*

- **Q:** According to the instructor, what is the course's technical interview checking?
    - **A:** Whether you can talk through what you did and your process. If you actually did the work, you should be able to talk about it. *(00:05:06)*

## 2. Reviewing Docker Compose: services, names and image tags

*00:05:52–00:12:36*

- **Q:** Which `docker run` flag mounts a volume?
    - **A:** `-v` *(00:06:29)*

- **Q:** Which `docker run` flag, seen with the RStudio container, sets an environment variable?
    - **A:** `-e` *(00:06:29)*

- **Q:** Which `docker run` flag sets up a port for the RStudio container?
    - **A:** `-p` *(00:07:00)*

- **Q:** What character can you use in a Bash command to split a long command such as `docker run` over several lines?
    - **A:** A backslash (`\`). *(00:07:25)*

- **Q:** What do the keyboard shortcuts Control A and Control E do on the command line?
    - **A:** They jump to the beginning and the end of the command. *(00:07:52)*

- **Q:** How did the instructor define Docker Compose?
    - **A:** A really fancy way to run a complicated `docker run` command, or to run several `docker run` commands together. All the flags go in a file. *(00:08:29)*

- **Q:** What key does a `docker-compose.yml` file begin with?
    - **A:** `services:` *(00:08:42)*

- **Q:** What is the service name in the class's `docker-compose.yml`?
    - **A:** `analysis-env` *(00:09:41)*

- **Q:** What form must an image's name take for Docker Hub?
    - **A:** `username/container-name`, for example `rocker/r-ver`. *(00:10:14)*

- **Q:** What image name does the class's Compose file give the image it builds?
    - **A:** `chendaniely/docker-uv-renv` *(00:16:20)*

- **Q:** What did the instructor warn about giving a local image a Docker Hub-style `username/...` name?
    - **A:** The name alone does not put the image on Docker Hub. Like a Git commit that is never pushed, it is never updated for anyone else until it is actually pushed. *(00:11:30)*

- **Q:** In the course's code files, what does `##` mark, and what does a single `#` mark?
    - **A:** `##` marks an actual comment. A single `#` marks a line of code that you can toggle on or off. *(00:12:01)*

## 3. The Compose fix from last class: `stdin_open`, `tty`, ports and volumes

*00:12:36–00:16:20*

- **Q:** What does the `--rm` flag do in `docker run --rm -it`?
    - **A:** It cleans up the container when the container turns off. *(00:12:41)*

- **Q:** Which two `docker run` flags do the `stdin_open: true` and `tty: true` lines in `docker-compose.yml` correspond to?
    - **A:** `-i` and `-t`, that is, `-it`. *(00:12:57)*

- **Q:** What had the instructor not told Docker Compose last class, which made the container turn off immediately?
    - **A:** That he wanted a terminal back. With no terminal requested, the container just turned off. *(00:12:57)*

- **Q:** In the Compose port mapping `"2222:22"`, which side is the container's port?
    - **A:** The right-hand side of the colon, port 22 on the container. *(00:13:46)*

- **Q:** In the Compose port mapping `"2222:22"`, what does the left-hand side set?
    - **A:** The port on your own computer that connects to the container's port. *(00:14:01)*

- **Q:** Which port number does a second JupyterLab use when one is already running?
    - **A:** 8889. *(00:14:18)*

- **Q:** Where in the container does the `volumes:` entry `.:/workspace` put the current working directory?
    - **A:** In the `/workspace` folder at the root of the container. *(00:14:29)*

- **Q:** Which existing SSH keys does the Compose file reuse?
    - **A:** The SSH keys students set up for GitHub. *(00:14:49)*

- **Q:** What does mounting the SSH key into the container make possible?
    - **A:** Connecting to the container from within Positron. *(00:15:03)*

- **Q:** Is using the Positron remote connection required in this course?
    - **A:** No. There is no way to check which IDE you use; it is only shown because it is sometimes useful. *(00:15:17)*

## 4. Building the image and reading the `Dockerfile` ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:16:20–00:20:07*

- **Q:** What command builds the image from the settings in `docker-compose.yml`?
    - **A:** `docker compose build` *(00:16:54)*

- **Q:** Where does `docker compose build` find the `Dockerfile` and the tag to use?
    - **A:** It reads the `build` entry to find the `Dockerfile`, and the `image` entry for the tag. *(00:17:00)*

- **Q:** Which base image and version does the class's `Dockerfile` start from?
    - **A:** `rocker/r-ver:4.6.2` *(00:17:09)*

- **Q:** Which base image did the instructor recommend for Python-only projects?
    - **A:** Ubuntu 26.04 (`ubuntu:26.04`). *(00:17:19)*

- **Q:** How much disk space did the instructor quote for the rocker image and for plain Ubuntu?
    - **A:** About 1.4 GB for the rocker image and about 180 MB for Ubuntu. *(00:17:19)*

- **Q:** Name two system tools the `Dockerfile` installs with `apt-get` so that you can work inside the container.
    - **A:** Git and Nano, among others. Last class there was not even a text editor in the container. *(00:17:49)*

- **Q:** Which package must the image install for the Positron demo to work?
    - **A:** The SSH server (`openssh-server`). *(00:18:16)*

- **Q:** According to the instructor, what two things does Docker version-control?
    - **A:** The software packages, such as Python or R packages. It also controls and snapshots the version of the system software. *(00:18:20)*

- **Q:** Which Quarto version did the instructor give as an example of a newer feature release you might rely on?
    - **A:** Quarto 1.11. *(00:18:49)*

- **Q:** What three steps does the `Dockerfile`'s Quarto line perform?
    - **A:** It downloads the Quarto file, installs it on the machine, and then deletes the file. *(00:19:13)*

- **Q:** How does the `Dockerfile` install uv?
    - **A:** It copies uv in (`COPY --from=ghcr.io/astral-sh/uv:0.13.7 ...`). It then sets the working directory with `WORKDIR /workspace`. *(00:19:47)*

- **Q:** About how long did `docker compose build` take in class?
    - **A:** Almost two minutes (101.8 s in the log). *(00:26:50)*

## 5. Where uv and renv install packages, and environment variables ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:20:07–00:25:08*

- **Q:** Which Python environment files does the `Dockerfile` copy into the container before running `uv sync`?
    - **A:** `pyproject.toml`, `uv.lock` and `.python-version`. *(00:20:20)*

- **Q:** What does the `--locked` flag do in `uv sync --locked`?
    - **A:** If `pyproject.toml` and `uv.lock` don't match, uv quits. It is an extra safety layer. *(00:20:47)*

- **Q:** Which file does `uv sync` look at to decide what to install?
    - **A:** Only the `uv.lock` file. *(00:21:08)*

- **Q:** Where does `uv sync` create the virtual environment by default?
    - **A:** In a `.venv` folder in the current working directory. *(00:21:52)*

- **Q:** What did the instructor warn happens if the image's virtual environment is in the mounted folder and you mount a project from a Mac?
    - **A:** The Mac's `.venv` overwrites the container's environment, which was built for a different operating system. The more complicated the project, the more likely it won't run or even start properly. *(00:22:43)*

- **Q:** In which folder does the class image put the Python virtual environment instead of `/workspace`?
    - **A:** `/opt/venv` *(00:23:29)*

- **Q:** Which environment variable tells uv where to put the project's environment in the image?
    - **A:** `UV_PROJECT_ENVIRONMENT`, set to `/opt/venv`. *(00:24:03)*

- **Q:** Which environment variable controls where R packages go in the image, and what path is it set to?
    - **A:** `RENV_PATHS_LIBRARY`, set to `/opt/renv/library`. *(00:24:21)*

- **Q:** What everyday Python practice did the instructor compare environment variables to?
    - **A:** Setting an all-caps variable at the very top of your code, like a settings file for the script. *(00:24:31)*

## 6. The SSH server as the default command (`CMD`) ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:25:08–00:27:00*

- **Q:** What does the `CMD` line at the bottom of the class's `Dockerfile` turn on?
    - **A:** The SSH server (`CMD ["/usr/sbin/sshd", "-D"]`), which is used for the Positron example. *(00:25:40)*

- **Q:** What did the instructor say to change the `CMD` to if you don't need the Positron connection?
    - **A:** `bash` *(00:25:51)*

- **Q:** Define the `CMD` instruction in a `Dockerfile`.
    - **A:** The default command a container runs when you start it on its own, without any other input. *(00:25:51)*

- **Q:** If a `Dockerfile` has no `CMD` of its own, which command runs, and what is it for this image?
    - **A:** The `CMD` from the base image, which here is also Bash. *(00:26:16)*

## 7. Running and entering the container with Compose

*00:27:00–00:31:42*

- **Q:** What command starts the container defined in `docker-compose.yml`?
    - **A:** `docker compose up` *(00:27:18)*

- **Q:** What error did `docker compose up` print on the instructor's machine?
    - **A:** `Bind for 0.0.0.0:2222 failed: port is already allocated`. *(00:27:30)*

- **Q:** Which flag did the instructor add to `docker compose up` to get the normal prompt back?
    - **A:** `--detach` *(00:27:51)*

- **Q:** Which containers does `docker compose ps` list?
    - **A:** Only the containers running from the Compose file. This is useful if you have several Compose files. *(00:28:04)*

- **Q:** What command did `docker compose ps` show the `analysis-env` container running?
    - **A:** `/usr/sbin/sshd -D`, the SSH server from the `CMD`. *(00:28:26)*

- **Q:** What command did the instructor use to get a Bash shell inside the running `analysis-env` service?
    - **A:** `docker compose exec analysis-env bash` *(00:29:11)*

- **Q:** After `docker compose exec`, what two things do you type?
    - **A:** The service name from the Compose file, then the command you want to run. *(00:29:31)*

- **Q:** Which directory did `docker compose exec analysis-env bash` put the instructor in, and what made it that directory?
    - **A:** `/workspace`, because of `WORKDIR`. The project files are there because of the volume mount. *(00:29:43)*

- **Q:** What did `docker ps -a` print when run inside the container?
    - **A:** `bash: docker: command not found`, because Docker is not installed in the container. *(00:30:20)*

- **Q:** Which containers does `docker ps -a` list?
    - **A:** Every container on the computer, running or exited, not just the ones from the Compose file. *(00:31:03)*

- **Q:** What did `docker ps -a` on the host show still holding port 2222?
    - **A:** A container from the day before, `2026-11-25-docker-validate-analysis-env-1`, still up with `0.0.0.0:2222->22/tcp`. *(00:31:03)*

## 8. Working inside the container from Positron over SSH ([34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works))

*00:31:42–00:38:05*

- **Q:** Which VS Code extension, with a Docker logo, connects directly to Docker containers?
    - **A:** The remote containers extension. *(00:31:56)*

- **Q:** Name two VS Code forks the instructor mentioned.
    - **A:** Positron and Cursor. *(00:32:16)*

- **Q:** Which VS Code extensions can a fork of VS Code not use?
    - **A:** The extensions made by Microsoft. *(00:32:23)*

- **Q:** What feature does Positron use to connect to the container?
    - **A:** Remote SSH. *(00:32:41)*

- **Q:** List the reasons the instructor gave for running work on another machine.
    - **A:** Your machine may be too slow or lack enough cores or RAM. A long job can also keep running on a machine at home while you take your laptop and reconnect later. *(00:33:19)*

- **Q:** Which username do you connect as when you SSH into the Docker container?
    - **A:** `root`, the system administrator of that computer. *(00:34:01)*

- **Q:** Which host and port does Positron connect to for the container?
    - **A:** `localhost` on port 2222. *(00:34:18)*

- **Q:** After connecting over SSH, what did `pwd` show in Positron's terminal, and where were the mounted files?
    - **A:** `pwd` showed `/root`. The mounted files were in `/workspace`. *(00:34:58)*

- **Q:** What did the instructor warn against when you work both locally and in the container on the same Quarto document?
    - **A:** Don't render in two places at the same time. Both write to the same files, including the intermediate Markdown files, so only render in one place. *(00:36:41)*

- **Q:** What did the instructor call turning the container off and back on after a risky experiment, such as downgrading Python?
    - **A:** A good reset button for the entire computer, not just your code and packages. *(00:37:49)*

## 9. Why GitHub Actions builds the image ([35.1 One image, one kind of processor](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor))

*00:38:07–00:43:00*

- **Q:** Which folder holds the repository's GitHub Actions files?
    - **A:** `.github/workflows` *(00:38:17)*

- **Q:** What is a GitHub Actions file?
    - **A:** A file saying that when the repository changes in a way that meets certain criteria, GitHub should automate a set of tasks. *(00:38:52)*

- **Q:** What kind of computer did the instructor build his image on?
    - **A:** An M1 ARM-based Mac. *(00:39:46)*

- **Q:** Would the instructor's Mac-built image work on an Intel-based Windows machine without rebuilding?
    - **A:** No, or it might work until some R or Python package stops working. *(00:39:46)*

- **Q:** Which problem had Docker already fixed, and which one remained?
    - **A:** It fixed the operating system problem, because everything is Linux. The CPU portion remained. *(00:40:14)*

- **Q:** What is the `name` of the class's image-publishing workflow?
    - **A:** "Publish image to Docker Hub". *(00:40:53)*

- **Q:** What does `workflow_dispatch` do in the workflow file?
    - **A:** It lets you trigger the workflow manually. *(00:40:56)*

- **Q:** Pushes to which branches trigger `publish-dockerhub.yml`?
    - **A:** A push to any branch (`'**'`), as long as one of the listed files changed. *(00:41:05)*

- **Q:** Which files does the `paths:` list in `publish-dockerhub.yml` restrict the trigger to?
    - **A:** Only the files related to the environment: `Dockerfile`, `pyproject.toml`, `uv.lock`, `.python-version`, `renv.lock`, `.Rprofile`, `renv/activate.R`, and the workflow file itself. *(00:41:38)*

- **Q:** How long did the Docker build take last year?
    - **A:** Thirty minutes. *(00:41:13)*

- **Q:** Roughly how many free GitHub Actions minutes per month does the org have?
    - **A:** About a thousand minutes per month. *(00:42:00)*

- **Q:** What two parts make up the image name in `publish-dockerhub.yml`?
    - **A:** Your username, which comes from a secret, and your repository name. *(00:42:39)*

## 10. What the publish workflow does, and image tags ([35.4 On GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions))

*00:43:00–00:48:50*

- **Q:** Which two kinds of GitHub machines does the workflow run `docker build` on?
    - **A:** An Intel-based Ubuntu machine and an ARM-based Ubuntu machine (`ubuntu-latest` and `ubuntu-24.04-arm` in the file). *(00:43:05)*

- **Q:** Why does the workflow turn the image name into lowercase?
    - **A:** Docker Hub doesn't allow capital letters in the name. *(00:43:34)*

- **Q:** List the steps the workflow takes on each machine after making the name lowercase.
    - **A:** Check out (clone) the repository, log in to Docker Hub, build the image tagged as ARM or AMD, and push it to Docker Hub. *(00:44:03)*

- **Q:** How many images does the build job push to Docker Hub?
    - **A:** Two, one from each machine. *(00:44:39)*

- **Q:** What Docker command does the workflow use to combine the two images under one name?
    - **A:** `docker buildx` (`docker buildx imagetools create` in the file). *(00:45:35)*

- **Q:** When you `docker pull` a combined image such as `rocker/r-ver`, what happens?
    - **A:** Docker figures out whether you are on an AMD or an ARM machine and gives you the right image. *(00:45:10)*

- **Q:** What does the workflow use as the image's version tag?
    - **A:** The first seven characters of the commit hash. *(00:46:12)*

- **Q:** What did the instructor warn about the `:latest` tag, and what is the course rule?
    - **A:** `latest` does not update itself. Unless the new image is re-tagged as `latest`, you just get an old image back. The course does not allow `latest`, so refer to a specific version. *(00:46:41)*

- **Q:** What does the workflow's last job change in your repository?
    - **A:** It runs Git commands that commit an update to your own `docker-compose.yml` with the new image tag. *(00:48:12)*

## 11. Storing credentials as GitHub Secrets ([64.2 Storing and using GitHub Actions credentials safely via GitHub Secrets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets))

*00:58:09–01:06:01*

- **Q:** Why was the "push image to Docker Hub" action failing on the repository's Actions tab?
    - **A:** It couldn't log in, so it couldn't push. *(00:59:05)*

- **Q:** List the clicks, from the repository page, to the button that adds a secret.
    - **A:** The repository's **Settings** (not your account settings), then **Secrets and variables**, then **Actions**, then the green **New repository secret** button. *(00:59:55)*

- **Q:** What two names does `publish-dockerhub.yml` read after `secrets.`?
    - **A:** `DOCKER_USERNAME` and `DOCKER_PASSWORD`, in all caps. *(01:01:29)*

- **Q:** What did the instructor warn about seeing a secret's value after you save it?
    - **A:** You will never see that value again. You can edit it, or delete and recreate it, but never read it back, so be mindful of that. *(01:01:20)*

- **Q:** If you enable two-factor authentication on Docker Hub, what do you use in place of your password?
    - **A:** A personal access token, created in Docker Hub. *(01:01:40)*

- **Q:** Name three services besides GitHub and Docker Hub that the instructor said use the same token-and-secret process.
    - **A:** Any three of AWS, Google, Snowflake and Databricks. *(01:02:10)*

- **Q:** In which later course will students need a token to publish something, according to the instructor?
    - **A:** DSCI 532, the data visualization (dashboarding) course, to publish a dashboard. *(01:02:42)*

- **Q:** What name did the instructor's issue propose for `DOCKER_PASSWORD`?
    - **A:** `DOCKER_TOKEN` *(01:03:02)*

- **Q:** If a secret's name is mistyped, what must also be true of the name the workflow file looks for?
    - **A:** It must be mistyped in exactly the same way. *(01:03:20)*

- **Q:** Where should your code look for credentials, and what should it do if the value is missing?
    - **A:** It should read them from an environment variable, and prompt the user if the variable doesn't exist. *(01:04:15)*

- **Q:** Which Python module did the instructor name for reading environment variables?
    - **A:** The `os` module, using `os.getenv` or `os.environ`. *(01:04:46)*

- **Q:** What did the instructor say Milestone 2 asks you to do with the publish workflow?
    - **A:** Copy-paste the workflow file, set up the secrets, and then everything should just work. *(01:05:12)*

- **Q:** Where might the GitHub Actions bot commit the updated image hash?
    - **A:** Directly to your main branch or to your pull request. *(01:05:21)*

## 12. Rendering the report inside the container ([32.5 Render reports in both languages](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#render-reports-in-both-languages))

*01:06:01–01:09:30*

- **Q:** What will GitHub also do automatically in Milestone 4?
    - **A:** Run your analysis automatically, using the container you already have. *(01:05:48)*

- **Q:** What steps does the course textbook's publish workflow run?
    - **A:** It checks out the repository, sets up Quarto and uv, and installs dependencies. It then sets up R and its dependencies, renders the book, and pushes it. *(01:06:11)*

- **Q:** What error did `docker compose exec analysis-env quarto render reports/report-python.qmd` print?
    - **A:** `ModuleNotFoundError: No module named 'yaml'`, and "Jupyter is not available in this Python installation." *(01:07:32)*

- **Q:** What is the working command for rendering the Python report in the container?
    - **A:** `docker compose exec analysis-env uv run quarto render reports/report-python.qmd` *(01:07:46)*

- **Q:** Where does the container's Python live?
    - **A:** Only under uv; the container has no normal Python installed. *(01:07:46)*

- **Q:** What will students do with their code next week?
    - **A:** Break it up into smaller pieces, as a learning exercise in refactoring. *(01:08:54)*

## 13. Introducing data validation ([37 Data validation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html))

*01:09:30–01:11:55*

- **Q:** How many groups did the instructor find are running R projects?
    - **A:** Two. *(01:10:01)*

- **Q:** When is data validation a task for students?
    - **A:** Next week. *(01:10:18)*

- **Q:** What must you make sure of about your data before relying on your analysis?
    - **A:** That the assumptions you have about your data are true. *(01:10:34)*

- **Q:** Name the pandas and tidyverse tools the instructor said students use now to check their data by eye.
    - **A:** Filtering code with `.loc` in pandas, the `value_counts` method, tables of unique values, or the `count` function in the tidyverse. *(01:10:47)*

- **Q:** Which uv command did the instructor run so the Python example would find its packages?
    - **A:** `uv sync` *(01:11:36)*

## 14. Validating the penguins data with pointblank ([41 Data validation: Python (pointblank)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html))

*01:11:55–01:17:28*

- **Q:** Which two data validation packages did the instructor name as the main ones for next week?
    - **A:** Pointblank and Pandera. *(01:12:00)*

- **Q:** What is the instructor's own way of combining the two validation packages?
    - **A:** He does as many checks as he can in pointblank, then does whatever is missing in Pandera. *(01:12:16)*

- **Q:** Which commands install the validation package and the penguins data?
    - **A:** `uv add pointblank` and `uv add palmerpenguins`. *(01:12:57)*

- **Q:** Besides `pyproject.toml`, which file does `uv add` update?
    - **A:** The lock file (`uv.lock`), with the packages and their dependencies. *(01:13:02)*

- **Q:** Which pointblank function shows where the missing values are, and how does it group rows?
    - **A:** `pb.missing_vals_tbl()`. It groups the rows into blocks, for example rows 1 to 34. *(01:13:42)*

- **Q:** What reason did the instructor give for missing values being clustered in the data?
    - **A:** Data is often collected sequentially. For example, the first 30 penguins might not have waddled onto the scale properly. *(01:14:04)*

- **Q:** What does `pb.Validate()` take?
    - **A:** The dataset, a label for the report, and thresholds. *(01:14:53)*

- **Q:** Name the three threshold levels in a pointblank validation, and give the percentages used.
    - **A:** Warning, error and critical, at 1%, 5% and 10%. *(01:15:30)*

- **Q:** What threshold would you expect for a check where you expect no missing values?
    - **A:** Zero. *(01:14:53)*

- **Q:** Which pointblank check makes sure a categorical column such as `species` only has the expected categories?
    - **A:** `col_vals_in_set()` *(01:15:36)*

- **Q:** Which pointblank check takes a left and a right value for a numeric column, and which argument ignores missing values?
    - **A:** `col_vals_between()`, with `na_pass=True` to ignore missing values. *(01:16:10)*

- **Q:** Which pointblank check makes sure each row is distinct?
    - **A:** `rows_distinct()` *(01:16:30)*

- **Q:** Which method actually runs the pointblank checks?
    - **A:** `interrogate()`. *(01:16:40)*

- **Q:** What is the term for pointblank's style of evaluation, and what is its R database equivalent?
    - **A:** Lazy evaluation: nothing is calculated until `interrogate()` runs. The R equivalent is `collect()` at the end. *(01:17:07)*

- **Q:** Which level did the `species` check reach in the class report, and why?
    - **A:** Critical, because the instructor left Gentoo out of the expected set, so every Gentoo penguin failed. *(01:17:28)*

## 15. Splitting passing and failing rows, and handing off work ([41.4 Splitting the passing and failing rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows))

*01:17:28–01:20:02*

- **Q:** What pointblank feature makes it the instructor's favourite?
    - **A:** You can get separate data frames of the rows that passed and of the rows that failed. In the textbook code this is `get_sundered_data()`. *(01:18:01)*

- **Q:** Which penguins were in the failing data frame in class?
    - **A:** All Gentoo penguins. *(01:18:08)*

- **Q:** What did the instructor suggest doing with the data that passes validation in a group project?
    - **A:** Save it out and give it to your teammates to build on, while you fix the rest. This way you are not blocking the rest of the project. *(01:18:29)*

- **Q:** What modelling work did the instructor say a teammate could start on the passing data?
    - **A:** The train-test split, fitting a linear regression model, and the rest of the model analysis. *(01:19:00)*

- **Q:** How does pointblank code in R differ from the Python code?
    - **A:** It is almost the same code, with a pipe operator in place of the `.` method chaining. *(01:19:46)*

- **Q:** What will students be given next week for data validation?
    - **A:** A list of checks to do, choosing whichever package makes each check easiest to write. *(01:19:46)*

---

- prompt: prompt-recall-1-remember.md @ 65eb21c
- prompt-hash: e448f8420cdb
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ ee19f5d639bc, links and section references removed, diagrams removed
