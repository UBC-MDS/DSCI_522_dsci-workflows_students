# Docker Compose, publishing images from GitHub Actions, and data validation: review questions, tier 2 — Understand

Date: 2026-11-26

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Starting the project from a template repository

*00:00:00–00:05:52*

- **Q:** How does creating a repository from a GitHub template differ from forking a repository?
    - **A:** A fork keeps its connection to the original source, and you can't really change things like its name, so you lose the ability to do it again. Using a template copies the files over and breaks all ties to the original repository. It is the same as creating a new repository, except that the files come pre-filled. *(00:02:34)*

- **Q:** Why might you make your own template repository as you go through MDS?
    - **A:** As you work, you develop preferences for how you work and how a project should be set up. You can create a GitHub repository with those files already in place and then use it as your own template, so every new project starts from that setup. *(00:03:09)*

- **Q:** The template repository is close to a finished answer for the course's milestones. Explain why the instructor says having it is not the point of the course.
    - **A:** Getting the work done is the easiest part, and these days it is the bare minimum. What matters is whether you know what you are doing and can talk through your process when asked, which is why the course has technical interviews. If you actually did the work, you should be able to talk about it. *(00:04:45)*

## 2. Reviewing Docker Compose: services, names and image tags

*00:05:52–00:12:36*

- **Q:** What problem with long `docker run` commands does Docker Compose solve?
    - **A:** `docker run` collects flags such as `-v`, `-e` and `-p`, so the command gets very long, and changing values in several places means arrowing back through it. That is extremely tedious. Compose moves all those flags into a file, so you edit the file and then run a short `docker compose` command. *(00:08:07)*

- **Q:** Splitting a long `docker run` command over several lines with backslashes makes it easier to read. Why does that still not solve the problem Docker Compose solves?
    - **A:** The command still has to be copied and pasted into the terminal and then modified there. You still have to arrow your way back to each part you want to change, even with shortcuts like Control A and Control E. Modifying a very long command in several places stays tedious. *(00:07:41)*

- **Q:** Why does a Compose file give each service, such as `analysis-env`, its own short name?
    - **A:** You might have several containers from the same image running at the same time, like two JupyterLabs running in two terminals on two ports. A unique name tells them apart. `docker compose` commands then refer to the container by that short name. *(00:09:22)*

- **Q:** Why might you name a locally built image `username/image-name`, as in `chendaniely/docker-uv-renv`, from the start?
    - **A:** An image on Docker Hub needs the username in front of its name, as in `rocker/r-ver`. If you use that name locally too, you don't get confused between what you build and what gets pushed. The cost is that local `docker run` commands also have to use the full `username/...` name. *(00:11:17)*

- **Q:** Explain why giving an image a Docker Hub-style name does not mean it is on Docker Hub.
    - **A:** A name alone is like committing in Git without pushing: the work never reaches GitHub, and your teammates can never pull the update. In the same way, if a changed image is never pushed, it never actually gets updated on Docker Hub. *(00:11:30)*

- **Q:** What is the difference between `##` and a single `#` in the course's configuration files, and why was the convention introduced?
    - **A:** `##` marks an actual comment, and a single `#` marks a line of code you can toggle on or off. Previously a block of comment lines might end with "uncomment the next two lines", and it was unclear which lines were meant. The convention distinguishes the two visually. *(00:12:01)*

## 3. The Compose fix from last class: `stdin_open`, `tty`, ports and volumes

*00:12:36–00:16:20*

- **Q:** Why did the container turn off immediately when `docker compose up` was run last class?
    - **A:** The Compose file never said that a terminal was wanted. `stdin_open: true` and `tty: true` are the Compose way of writing `-i` and `-t` from `docker run --rm -it`. Without them, nothing asked for terminal access back, so the container turned off. *(00:12:57)*

- **Q:** Interpret the port line `"2222:22"` in `docker-compose.yml`: which side is which?
    - **A:** The right-hand side of the colon is the container side, so something is running on port 22 in the container. The left-hand side is the port your own computer uses to talk to that container port. It works like the RStudio container example. *(00:13:46)*

- **Q:** Why is the host side of the `ports:` mapping a different number from the container's port 22?
    - **A:** The instructor's computer was already running something on port 22, so the host side needed another number. JupyterLab is similar: the first one uses port 8888, and a second one moves to 8889. The left side is where you change what your computer connects to. *(00:14:01)*

- **Q:** Explain what the volume line `.:/workspace` does.
    - **A:** It is the Compose form of the `-v` flag. It takes the current working directory and mounts it into the `/workspace` folder at the root of the container's file system. *(00:14:39)*

- **Q:** Why does the Compose file mount your SSH public key into the container, and is it required in this course?
    - **A:** It lets you connect to the container from Positron, reusing the SSH keys students made for GitHub. Together with the port line, it is only for the second part of the Docker demo. It isn't required, because the course has no way to check which IDE you use. *(00:15:03)*

## 4. Building the image and reading the `Dockerfile` ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:16:20–00:20:07*

- **Q:** How does `docker compose build` know what to build and what tag to give the image, without a `docker build` command?
    - **A:** It reads `docker-compose.yml` in the current working directory. The `build` entry tells it to use the `Dockerfile` there, and the `image` entry supplies the `chendaniely/docker-uv-renv` tag. This keeps the commands a lot shorter. *(00:16:54)*

- **Q:** Why should a Python-only project use plain Ubuntu as its base image instead of `rocker/r-ver:4.6.2`?
    - **A:** The rocker image is about 1.4 GB on disk, and plain Ubuntu is about 180 MB. A Python-only project doesn't need R, so the rocker image makes every user download and store an extra gigabyte for nothing. That is where this stuff really adds up. *(00:17:19)*

- **Q:** Explain what Docker version-controls beyond the Python and R packages.
    - **A:** Docker also controls and snapshots the version of the system software. Here that software comes straight out of Ubuntu, so whatever Ubuntu has is what you get. You can also downgrade and pin those dependencies when that matters. *(00:18:20)*

- **Q:** Why is Quarto installed inside the image instead of relying on each person's own installation?
    - **A:** The report is a Quarto document, and you want the container to build it with the Quarto version you chose, not just the same Python package versions. You may use a newer feature from Quarto 1.11, and some people never update their systems, so their render fails immediately. Building the container with everything you want avoids that. *(00:18:49)*

- **Q:** Why does the `apt-get` line install `openssh-server` along with tools like `git` and `nano`?
    - **A:** `git` and `nano` give the container the tools you need; last class there wasn't even a text editor in it. The SSH server has to be installed if you want the Positron demo to work, because Positron connects to the container over SSH. *(00:18:05)*

## 5. Where uv and renv install packages, and environment variables ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:20:07–00:25:08*

- **Q:** Why does the `Dockerfile` copy `pyproject.toml`, `uv.lock` and `.python-version` into the image before running `uv sync`?
    - **A:** The image needs to install the packages from the Python project. It therefore needs those files, with the package versions, inside the container. They go into the working directory set earlier with `WORKDIR`. *(00:20:20)*

- **Q:** What does `--locked` add to `uv sync --locked`, and why is it worth having?
    - **A:** It makes `uv sync` quit if `pyproject.toml` and `uv.lock` don't match. Without it, a package added to `pyproject.toml` without relocking can silently slip past and get fixed on a later sync, and no one will know why. It is an extra safety layer, not strictly required. *(00:20:47)*

- **Q:** Explain where `uv sync` installs packages by default and how `uv run` uses them.
    - **A:** It creates a Python virtual environment with the packages from `uv.lock` in a `.venv` folder in the current working directory. `uv run` then runs everything out of that folder. You can check which Python is used, or in Positron, look at the interpreter's path. *(00:21:37)*

- **Q:** Why would the container's Python packages break if uv used the default `.venv` inside `/workspace`?
    - **A:** At run time your project folder is mounted over `/workspace`, and on the instructor's Mac it has its own `.venv`. The Mac version would overwrite the one installed in the container, which runs a different operating system. The more complicated the project, the less likely it is to run; it probably won't even start properly. *(00:22:43)*

- **Q:** How does setting `UV_PROJECT_ENVIRONMENT=/opt/venv` solve the problem of a mounted `.venv`?
    - **A:** uv looks for special variables in the environment. This one tells `uv sync` to create the environment under `/opt` instead of the default location in `/workspace`. When the folder is mounted, uv doesn't care that a `.venv` is already there, because it already knows to look somewhere else. *(00:24:03)*

- **Q:** Compare the R setup to the Python setup: how does the image control where R packages go?
    - **A:** The R side works the same way. An environment variable tells R to look for the R packages somewhere other than the mounted folder. *(00:24:21)*

- **Q:** Explain how tool settings through environment variables resemble something you may already do in your own Python code.
    - **A:** It is like setting a variable in all caps at the top of a script that you can easily change, a sort of settings file that controls the script. Tools such as uv read their settings from environment variables in the same way. It is like pointing a CSV writer at a different path, not just the current working directory. *(00:24:31)*

## 6. The SSH server as the default command (`CMD`) ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:25:08–00:27:00*

- **Q:** Explain what the `CMD` line at the bottom of a `Dockerfile` means.
    - **A:** It is the default command the container runs when you start it on its own, without any other input. In this project, `CMD ["/usr/sbin/sshd", "-D"]` turns on the SSH server. *(00:25:51)*

- **Q:** Why can you change the `CMD` to `bash` if you don't use Positron?
    - **A:** The SSH server is only there for the Positron example. If you don't care about that, a default of Bash just gives you a terminal prompt back, and everything else runs as normal. There's nothing wrong with that. *(00:25:51)*

- **Q:** What happens when a `Dockerfile` has no explicit `CMD` of its own?
    - **A:** Docker uses the last `CMD` from the image it was built from. For this base image, that is also Bash. This is why some Dockerfiles have an explicit `CMD` at the bottom and some don't. *(00:26:16)*

- **Q:** How do the `CMD` and the `stdin_open` and `tty` lines in `docker-compose.yml` work together to give you a terminal prompt?
    - **A:** If you want a terminal prompt back, you need `-it`, and in Compose that means those two extra lines. Adding the `CMD` and those two lines is what fixed last class's demo, so `docker compose up` could start the container. *(00:26:39)*

## 7. Running and entering the container with Compose

*00:27:00–00:31:42*

- **Q:** Explain the difference between `docker compose ps` and `docker ps -a`.
    - **A:** `docker compose ps` shows only the containers from this Compose file, which is useful if you have several Compose files. `docker ps -a` shows every container on the computer, including exited ones. The instructor's list included containers left over from the day before. *(00:31:03)*

- **Q:** How does `docker compose exec analysis-env bash` differ from starting the container with a `docker run` command?
    - **A:** It executes a command in the running container. You give the service's short name from the Compose file, then the command you want, here Bash. It does the same thing as the long `docker run`, but with a lot fewer words to type. *(00:29:27)*

- **Q:** After `docker compose exec analysis-env bash`, why do you land in `/workspace` and find your project files there?
    - **A:** You land in `/workspace` because of the `WORKDIR` in the `Dockerfile`. Your files are there because of the volume mount in the Compose file. *(00:29:43)*

- **Q:** Why did `docker ps -a` give `docker: command not found` when the instructor typed it at the container's prompt?
    - **A:** He was inside the container, which is a brand-new computer that doesn't have Docker installed. He had to `exit` and run Docker commands on his own machine instead. *(00:30:20)*

- **Q:** Interpret the "port is already allocated" error from `docker compose up` in the demo.
    - **A:** Something on the instructor's computer was already using the port the container wanted to forward, because he hadn't turned something off from before. `docker ps -a` showed the cause: a container from the previous day was still running with port 2222 connected to port 22 in the container. *(00:31:03)*

## 8. Working inside the container from Positron over SSH ([34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works))

*00:31:42–00:38:05*

- **Q:** Why does the course connect Positron to the container over SSH instead of using VS Code's remote containers extension?
    - **A:** Some VS Code extensions are made by Microsoft, and forks of VS Code such as Positron and Cursor don't have access to them. Not everything behaves the same way, though the Positron team is rewriting many of those extensions. Remote SSH exists in Positron, and in VS Code, and is a totally valid way to connect. *(00:32:23)*

- **Q:** Give reasons from class for running your code on another machine instead of your laptop.
    - **A:** Your machine may be too slow or lack enough cores or RAM. A long job, say an hour, can keep running on a machine at home while you take your laptop elsewhere and reconnect later to check on it. *(00:33:19)*

- **Q:** When connecting Positron to the container, why is the user `root` and the host `localhost:2222`?
    - **A:** Normally the user is your own username, but in Docker you are root, the system administrator of that computer. The host is where the computer is running, which is localhost on the forwarded port. It is like connecting to JupyterLab, except from Positron instead of a browser. *(00:34:01)*

- **Q:** Once Positron is connected to the container, what changes in what you see, and what stays the same?
    - **A:** Everything in that Positron view is now in the container: the terminal says `root` instead of your name, and `pwd` shows `/root`. It is a normal piece of software on your computer, but everything inside is another machine. `cd /workspace` shows the mounted files. *(00:34:37)*

- **Q:** Explain why Positron's file panel, browsing the container's `/workspace`, shows the same files as your local project.
    - **A:** The file panel shows the files in the container. They happen to be the files on your local machine because the project folder is mounted there as a volume. That is how everything stays synced. *(00:36:06)*

- **Q:** Compare the two ways of working with the container described in class.
    - **A:** You can skip Docker while working, to save resources. Then, as a final check, you rerun everything in the container to make sure it runs on a clean machine. Or you can run both at the same time and double-check your work on both systems. Both are valid. *(00:36:22)*

- **Q:** Why should you never render a Quarto document locally and in the container at the same time?
    - **A:** Both renders write to the same files in the shared folder. Rendering creates intermediate Markdown files before turning them into HTML or PDF, so two renders at once collide. Only render in one place, though you can run code in both. *(00:36:41)*

- **Q:** Explain how the container works as a "reset button" when testing something risky, such as downgrading Python.
    - **A:** A downgrade is likely to touch many parts of your analysis, so you can try it safely in the container. If it works, you put it back into your code. If something goes wrong, you turn the container off and back on, and it resets: the entire computer, not just your code and installed packages. *(00:37:49)*

## 9. Why GitHub Actions builds the image ([35.1 One image, one kind of processor](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor))

*00:38:07–00:43:00*

- **Q:** Explain what a file in `.github/workflows/` does.
    - **A:** It is a GitHub Actions file that has GitHub do some automation. Whenever a change to the repository meets a set of criteria, GitHub runs the steps the file lists. Here it automates the container build process. *(00:38:52)*

- **Q:** Docker already fixed the operating system problem. Why is an image built on the instructor's Mac still not guaranteed to work on a classmate's computer?
    - **A:** Everything is now Linux, but the image is still built for one CPU architecture. The instructor's Mac is an ARM-based M1, while some students have Intel-based Windows machines. Without rebuilding, the image may not work, or may run until an R or Python package stops working. The CPU part still has to be fixed. *(00:40:00)*

- **Q:** Why does the course have GitHub build the image instead of each student building it for several architectures locally?
    - **A:** It is unclear how a multi-architecture build would work on every student's install. GitHub builds it for you instead. In the milestone, students just copy the workflow file and put in their credentials. *(00:40:19)*

- **Q:** Explain what `workflow_dispatch` in `publish-dockerhub.yml` makes possible.
    - **A:** It lets you trigger the workflow manually, not only through the other triggers such as a push. So if the image really needs rebuilding, you can always rebuild it by hand. *(00:40:56)*

- **Q:** Why does `publish-dockerhub.yml` limit its push trigger with `paths:` to environment files such as `Dockerfile` and `uv.lock`?
    - **A:** An image build can be long; last year it took thirty minutes, and a typo fix in the analysis shouldn't make everyone wait for that. Free services are never free forever: the org has about a thousand free GitHub Actions minutes per month. Thirty-minute builds from everyone would use them up quickly. If an environment file changes, the container should be rebuilt. *(00:41:46)*

- **Q:** Why is the image name built from `secrets.DOCKER_USERNAME` instead of your username typed into the workflow file?
    - **A:** Typing the username into the file would put it where the whole world can see it. The secrets part pulls it from a special place in the repository settings instead. *(00:42:48)*

## 10. What the publish workflow does, and image tags ([35.4 On GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions))

*00:43:00–00:48:50*

- **Q:** How does the publish workflow end up with images for both Intel and ARM computers?
    - **A:** GitHub has both Intel and ARM-based computers available for automation. The workflow loads an Intel-based Ubuntu machine and an ARM-based Ubuntu machine, and each runs `docker build`, giving two containers. Each is tagged with its architecture and pushed, so there are two pushes. *(00:43:05)*

- **Q:** Why does the workflow turn the image name into lowercase before building?
    - **A:** Docker Hub doesn't allow capital letters in image names, and some repository names and usernames have capitals in them. So the workflow converts everything to lowercase first. *(00:43:34)*

- **Q:** Why does the workflow log in to Docker Hub, and why aren't the credentials written in the file?
    - **A:** It has to log in because it pushes the images somewhere. You don't want your password in a plain text file, so it goes in a special place for secrets. *(00:44:20)*

- **Q:** Explain what the combine step does with the two architecture-specific images.
    - **A:** It bundles the two images under one name using Docker buildx. When someone pulls that one name, as with `docker pull` on a rocker image, Docker figures out whether they are on AMD or ARM and gives them the right image. *(00:45:10)*

- **Q:** Why are students told to copy this workflow rather than build multi-architecture images on their own machines?
    - **A:** Doing it locally means installing extra emulation software, which the instructor doesn't want students to try. GitHub's two kinds of machine avoid that, so you copy and paste the file. *(00:45:37)*

- **Q:** Why does this course not allow the `:latest` tag?
    - **A:** `latest` doesn't actually mean latest: it is just a name humans read as the newest version. Unless you re-tag a new image as `latest`, pulling `latest` silently gives you whatever was last tagged that way, which may be an old image. The course is about keeping everything stable, so you want a specific version anyway. *(00:47:02)*

- **Q:** How does the publish workflow version its image tags?
    - **A:** Every image needs a tag that says its version, just as `4.6.2` is literally written in the `Dockerfile` for the base image. Here the tag uses the first seven characters of the commit hash. *(00:46:12)*

- **Q:** Why does the workflow finish by committing a change to your own `docker-compose.yml`?
    - **A:** When a new container is built, you want the Compose file updated to it as you go. The workflow runs Git commands to send that change back to your repository, so you don't have to do it manually. Since the file is copy-paste anyway, it goes all the way to make everyone's life easier. *(00:48:12)*

## 11. Storing credentials as GitHub Secrets ([64.2 Storing and using GitHub Actions credentials safely via GitHub Secrets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets))

*00:58:09–01:06:01*

- **Q:** Interpret the failing "push image to Docker Hub" run on the demo repository's Actions tab.
    - **A:** It failed because it couldn't log in to Docker Hub, so it couldn't push. The login credentials hadn't been supplied yet as secrets. *(00:59:05)*

- **Q:** How does the workflow find a secret you create under the repository's **Settings** → **Secrets and variables** → **Actions**?
    - **A:** The workflow looks for `secrets.` followed by a name, such as `DOCKER_USERNAME` in all caps. The secret's name must be exactly that name. If one is mistyped, the other must be mistyped exactly the same way. *(01:00:27)*

- **Q:** Why does the instructor warn you to be mindful when saving a repository secret?
    - **A:** Once you hit save, you'll never see that value on screen again. You can edit it, or delete and recreate it, but you can't get the value back. This is how GitHub and pretty much every cloud service stores credentials. *(01:01:14)*

- **Q:** Why might your Docker Hub login password not work as `DOCKER_PASSWORD`, and what do you use instead?
    - **A:** If you enabled two-factor authentication, Docker Hub won't accept your password. You create a personal access token on Docker Hub, and the token becomes your password. GitHub works the same way, and so do AWS, Google, Snowflake and Databricks. *(01:01:40)*

- **Q:** Why has the instructor opened an issue to rename the `DOCKER_PASSWORD` secret?
    - **A:** It should eventually be called a token, so the name prompts you to think slightly differently: what goes there is a token, not your login password. For now the workflow file looks for `DOCKER_PASSWORD`, so that is the name to use. *(01:03:02)*

- **Q:** Explain how your own code should handle credentials such as a database password.
    - **A:** You don't want the username and password in the code, but the code still has to run in an automated way. So the code reads them from environment variables, and prompts the user if a variable doesn't exist. In Python that is `os.environ` or `os.getenv`; in R, the `Sys.getenv` family. *(01:04:15)*

- **Q:** Why shouldn't you be surprised to see a commit from the GitHub Actions bot on `main` or your pull request?
    - **A:** After building the image, the workflow commits the updated hash into the Compose file directly to your branch. Once the secrets are set up, the milestone is: copy the file, set the secrets, and everything should just work. *(01:05:21)*

## 12. Rendering the report inside the container ([32.5 Render reports in both languages](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#render-reports-in-both-languages))

*01:06:01–01:09:30*

- **Q:** Why did `docker compose exec analysis-env quarto render reports/report-python.qmd` fail?
    - **A:** The container doesn't have a normal Python installed; everything Python is under uv. Quarto looked for Python outside the uv environment and failed with a missing `yaml` module and no Jupyter. *(01:07:46)*

- **Q:** Explain why `docker compose exec analysis-env uv run quarto render reports/report-python.qmd` works.
    - **A:** `uv run quarto render ...` is the same command you would run on your own computer, so it uses the uv environment. You just pass the exact command to the container. *(01:07:46)*

- **Q:** Why does rendering the report inside the container give confidence about GitHub Actions?
    - **A:** All the compute happens in the container, which is different from your own machine. This is one way to check that the container might work on another machine. Since GitHub Actions will also work with containers, you can be more confident its automation will work. *(01:08:12)*

- **Q:** Explain how automation can be chained, using the course textbook as an example.
    - **A:** The textbook's publish workflow checks out the repository, sets up Quarto and uv, installs dependencies, sets up R, renders the book and pushes it. Automations can be chained this way, and in Milestone 4 GitHub will also run the analysis in your container. The textbook does it without a container, but you can do it with one. *(01:06:11)*

- **Q:** Why will an automated run of the analysis matter when you break your code into smaller pieces next week?
    - **A:** Refactoring into smaller pieces can break things so they no longer run all the way through. An automated run checks that everything still executes from start to finish. You usually get everything working in one go first, then break it up. *(01:08:54)*

## 13. Introducing data validation ([37 Data validation](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html))

*01:09:30–01:11:55*

- **Q:** Explain in your own words what data validation is meant to guarantee in an analysis.
    - **A:** It makes sure that the assumptions you have about your data are actually true. *(01:10:34)*

- **Q:** Summarize the parts of an analysis that rely on the data being as you assumed.
    - **A:** You have code that loads the data, maybe some pre-processing, and a model with its own separate pipeline. All of these steps depend on your assumptions about the data being true. *(01:10:24)*

- **Q:** Compare data validation with the checks students already do, such as `.loc` filtering in pandas, `value_counts()` or `count()` in the tidyverse.
    - **A:** Those are ways of visually checking your data's assumptions: filtering, making tables of unique values, or counting. Data validation uses a package to make these checks instead. *(01:11:14)*

## 14. Validating the penguins data with pointblank ([41 Data validation: Python (pointblank)](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html))

*01:11:55–01:17:28*

- **Q:** How does the instructor divide work between pointblank and Pandera?
    - **A:** He tries to get as many checks as he can done in pointblank, and does whatever is missing in Pandera. You might feel differently, and that's okay. *(01:12:16)*

- **Q:** Why does `uv add pointblank` update the lock file as well as `pyproject.toml`?
    - **A:** `uv add` updates the TOML file and the lock file together. The lock file gets the new packages and their dependencies. *(01:13:02)*

- **Q:** Explain why `pb.missing_vals_tbl()` groups missing values by blocks of rows, and why that can be informative.
    - **A:** It gives a visual sense of where in the data set values are missing. Data is often collected sequentially, so a cluster of gaps can have a systematic reason. For example, the first 30 penguins might not have waddled onto the scale properly. *(01:14:04)*

- **Q:** How do the warning, error and critical thresholds in `pb.Validate()` work, and why might different checks need different ones?
    - **A:** You set what percentage of failing rows, such as 1%, 5% or 10%, triggers each warning level. For missingness you might expect none, so the threshold is zero. For out-of-range values, some failures may be acceptable. *(01:15:30)*

- **Q:** Compare how `col_vals_in_set()` and `col_vals_between()` check a column.
    - **A:** `col_vals_in_set()` is for categorical variables: it makes sure only the expected categories exist, such as the species you expect. `col_vals_between()` is for numeric variables: it checks that values fall between a left and a right value. You can tell it to ignore missing values, because missingness is looked at separately. *(01:16:10)*

- **Q:** Explain why nothing is calculated until `interrogate()` is called on a pointblank validation.
    - **A:** It is lazy evaluation: you set up a whole bunch of steps, and nothing is calculated until you say go. It is like calling `collect()` at the end when working with databases in R. Waiting lets the system make optimizations. *(01:17:02)*

- **Q:** Interpret the pointblank report in which the species check reached critical.
    - **A:** The instructor had left Gentoo out of the expected set, so every Gentoo penguin failed the check. That pushed the step past the critical threshold. This is the point of a good early data check: you see the problem and then go fix it. *(01:17:28)*

## 15. Splitting passing and failing rows, and handing off work ([41.4 Splitting the passing and failing rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows))

*01:17:28–01:20:02*

- **Q:** Explain what pointblank's split into passing and failing rows gives you, and why the instructor likes it.
    - **A:** After validation, you get one data frame with just the values that passed and a separate one with just the values that failed. It is the reason he personally likes pointblank. In the demo, the failing rows were all Gentoo penguins. *(01:18:08)*

- **Q:** How does splitting the passing and failing rows keep a team project from being blocked?
    - **A:** The person on the validation and cleaning step can save out the data that works and give it to teammates to build on. Meanwhile they spend time fixing everything else. You hand off a piece instead of blocking the rest of the project. *(01:18:29)*

- **Q:** Give the class's example of a teammate using the passing data before validation is finished.
    - **A:** Someone fitting the model can take the data that is good enough and do the train-test split. They can fit a linear regression and do the rest of the model analysis from there. Meanwhile the validation problems are fixed along the way. *(01:19:00)*

- **Q:** Explain how the passing data set changes over the course of a project.
    - **A:** As you deal with the validation checks, you fix problems along the way. You keep updating the passing data set over time, so teammates keep building on better data. *(01:19:00)*

- **Q:** Compare pointblank in Python with pointblank in R.
    - **A:** pointblank also exists as an R package, and the code is almost the same. Instead of chaining with a dot, you use a pipe operator. That is part of why it is easier to teach this way. *(01:19:46)*

- **Q:** How should you decide between validation packages for next week's list of checks?
    - **A:** Look across the packages and see which one makes each check easier to write. Then write those checks. *(01:19:46)*

---

- prompt: prompt-recall-2-understand.md @ 65eb21c
- prompt-hash: 17df43f38e78
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ ee19f5d639bc, links and section references removed
