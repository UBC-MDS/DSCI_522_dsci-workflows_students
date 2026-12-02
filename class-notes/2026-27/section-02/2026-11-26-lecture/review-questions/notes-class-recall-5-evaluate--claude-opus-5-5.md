# Docker Compose, publishing images from GitHub Actions, and data validation: review questions, tier 5 — Evaluate

Date: 2026-11-26

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Starting the project from a template repository

*00:00:00–00:05:52*

- **Q:** To start this week's project, a student forks the course's reference repository instead of clicking **Use this template**. They want to give the copy their own name and keep it independent. Judge whether forking suits that goal.
    - **A:** No, a template suits that goal better. A fork keeps its connection to the original source, and you can't really change the name. Using the repository as a template just copies the files over and breaks all ties to the original. *(00:02:34)*

- **Q:** A teammate says the reference repository already contains nearly every file the milestone needs. They plan to copy it in, submit, and skip learning how it works. Critique this plan against what the course says it is assessing.
    - **A:** The plan misses the point of the course. Getting the work done is the easiest part. What matters is whether you can talk through what you did and why, which is the purpose of the technical interviews. If you actually did the work, you should be able to talk about it. *(00:05:45)*

## 2. Reviewing Docker Compose: services, names and image tags

*00:05:52–00:12:36*

- **Q:** A group's README documents its container as one long multi-line `docker run` command, split with backslashes. Teammates are told to paste it and edit values as needed. Assess whether this is as good as moving the flags into `docker-compose.yml`.
    - **A:** It works, but a Compose file is better. A pasted command still has to be edited, and changing a very long command in several places is extremely tedious. Compose puts all the `docker run` flags in a file, so you edit the file and run a short `docker compose` command. *(00:08:01)*

- **Q:** A teammate builds the image locally under the name `username/project` and tells the group the new environment is "on Docker Hub now". Judge that claim.
    - **A:** The claim is wrong. Giving an image a Docker Hub-style name does not publish it. It is like a Git commit you never push: until the image is actually pushed, teammates never get the update. *(00:11:51)*

- **Q:** Should you name a locally built image `username/image-name` from the start, rather than a short local name, if you plan to push it to Docker Hub? Defend your answer.
    - **A:** Yes, it is the recommended way. It keeps you from getting confused between what is being built and what will be pushed. The only cost is that local `docker run` commands must also use the full `username/...` name. *(00:11:17)*

## 3. The Compose fix from last class: `stdin_open`, `tty`, ports and volumes

*00:12:36–00:16:20*

- **Q:** A teammate deletes `stdin_open: true` and `tty: true` from `docker-compose.yml` as clutter. They still expect `docker compose up` to give them a container with a terminal prompt. Assess this change.
    - **A:** Reject it. These two lines are Compose's way of writing `-i` and `-t`. Without them, the container is never told you want a terminal, so it turns off immediately. That is exactly why last class's demo failed. *(00:12:57)*

- **Q:** A teammate edits the `ports:` line in `docker-compose.yml` from `"2222:22"` to `"22:22"` to "keep it simple". Their computer already runs something on port 22. Judge the change.
    - **A:** It is a bad change on that machine. The left-hand side of the colon is the port on your own computer, and it must be one that is not already in use. The instructor used 2222 for exactly this reason, because his computer was already running something on 22. *(00:14:01)*

- **Q:** A group member insists that everyone must set up the Positron SSH connection, including the key mount and the port 2222 line, or the milestone will lose marks. Is that justified?
    - **A:** No. The port line and the SSH key mount exist only for the Positron demo. They are not required in the course, and there is no way to check which IDE you use. *(00:15:17)*

## 4. Building the image and reading the `Dockerfile` ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:16:20–00:20:07*

- **Q:** A Python-only group keeps `FROM rocker/r-ver:4.6.2` in its `Dockerfile` because it came with the template. Would you approve this in a pull request?
    - **A:** No. A Python-only project should use plain Ubuntu (`ubuntu:26.04`). The rocker image takes about 1.4 GB on disk against about 180 MB for Ubuntu. That makes every teammate download and store an extra gigabyte for something the project doesn't need. *(00:17:19)*

- **Q:** A teammate proposes deleting the Quarto install line from the `Dockerfile` because "everyone already has Quarto installed locally". Argue for or against.
    - **A:** Argue against it. The report is a Quarto document, so the container should build it with a known Quarto version, not whatever each person has installed. You may rely on a newer Quarto feature, and some people never update their systems, which leads to "it's not working on my computer". *(00:18:49)*

## 5. Where uv and renv install packages, and environment variables ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:20:07–00:25:08*

- **Q:** A teammate removes `--locked` from `RUN uv sync --locked` in the `Dockerfile`, because the build "works fine without it". Assess the trade-off.
    - **A:** The build will still work, so `--locked` is not strictly necessary, but removing it gives up a safety layer. With `--locked`, `uv sync` quits if `pyproject.toml` and `uv.lock` don't match. Without it, a package added to `pyproject.toml` but never relocked can slip through silently and get fixed later, and no one will know why. *(00:21:03)*

- **Q:** A teammate deletes `ENV UV_PROJECT_ENVIRONMENT=/opt/venv` so the image uses uv's default `.venv` in `/workspace`. Everyone on the team runs the container with the project folder mounted. Judge this change.
    - **A:** Reject it. The project folder is mounted over `/workspace`, so a `.venv` built on someone's Mac would overwrite the one built in the container, and the container runs a different operating system. The more complicated the project, the more likely it won't even start. Putting the environment in `/opt/venv` means uv doesn't care that the mounted folder has its own `.venv`. *(00:22:43)*

## 6. The SSH server as the default command (`CMD`) ([32.2 The `Dockerfile`](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#the-dockerfile))

*00:25:08–00:27:00*

- **Q:** A student who never uses Positron replaces `CMD ["/usr/sbin/sshd", "-D"]` with `bash` in their `Dockerfile`. Is that acceptable?
    - **A:** Yes. The SSH server is only there for the Positron connection, and if you don't need it, changing the `CMD` to Bash lets everything else run as normal. To get a terminal prompt back, you still need the `-it` equivalent in Compose, `stdin_open` and `tty`. *(00:25:51)*

## 7. Working inside the container from Positron over SSH ([34.1 How it works](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-ssh-positron.html#how-it-works))

*00:31:42–00:38:05*

- **Q:** A teammate who uses Positron says the SSH route to the container is a second-rate workaround, and that the group should all switch to VS Code's Docker containers extension. Assess this argument.
    - **A:** The argument doesn't hold. VS Code forks such as Positron and Cursor can't use Microsoft's extensions, so the containers extension isn't available to them. Remote SSH exists in Positron, and in VS Code too, and the instructor called it a totally valid way to connect. *(00:32:53)*

- **Q:** To save time, a student plans to click render on the Quarto report in Positron locally and, at the same moment, inside the container over SSH. Judge this plan.
    - **A:** Don't do it. Both renders write to the same files in the shared, mounted folder, including the intermediate Markdown files, so only render in one place. Running code on both systems to double-check your work is fine; rendering in both at once is not. *(00:36:41)*

- **Q:** A teammate needs to downgrade Python for a new package and plans to try it straight in their local project environment. Recommend whether they should try it there or in the container first.
    - **A:** Try it in the container first. Downgrading something will likely touch many parts of the analysis. In the container, if something goes wrong, you turn it off and on again and it resets. That makes it a reset button for the whole computer, not just your code and packages. *(00:37:28)*

## 8. Why GitHub Actions builds the image ([35.1 One image, one kind of processor](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#one-image-one-kind-of-processor))

*00:38:07–00:43:00*

- **Q:** A group member builds the image on an Apple M1 Mac, pushes it, and tells a teammate with an Intel Windows laptop to just pull it. Judge whether Docker guarantees this will work.
    - **A:** It doesn't. Docker fixed the operating system problem, since everything is now Linux, but the image is still built for one kind of processor. An image built on an ARM Mac won't work on an Intel machine without rebuilding, or it may work until some R or Python package stops working. That is why GitHub builds the image for both. *(00:39:46)*

- **Q:** A teammate removes the `paths:` list from `publish-dockerhub.yml`, so every push to any branch rebuilds the image. Would you approve the change?
    - **A:** No. The path filter makes only changes to environment files trigger the long build, so a typo fix in the analysis doesn't. Last year the build took about 30 minutes. With roughly a thousand free GitHub Actions minutes per month for the organisation, rebuilds on every push would use up the free tier very quickly. *(00:41:38)*

## 9. What the publish workflow does, and image tags ([35.4 On GitHub Actions](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-platforms.html#on-github-actions))

*00:43:00–00:48:50*

- **Q:** A pull request changes the `image:` line in `docker-compose.yml` from the `sha-` commit tag to `:latest`, "so we always get the newest image". Would you approve it?
    - **A:** No; the course doesn't allow `latest`. `latest` doesn't update itself. It is just whatever image was last explicitly tagged `latest`, so if nobody re-tags it you silently get an old image. The point of the course is stability, so you want a specific version anyway. *(00:46:41)*

- **Q:** A student wants to skip the copied workflow and build the Intel and ARM images on their own laptop with `docker buildx`. Assess this plan for the milestone.
    - **A:** It is possible, but not recommended. Building for both processors locally needs extra emulation software installed on each machine, which the instructor chose not to require. Instead GitHub runs the build on its own Intel and ARM machines, which is why students copy the workflow. *(00:45:37)*

## 10. Storing credentials as GitHub Secrets ([64.2 Storing and using GitHub Actions credentials safely via GitHub Secrets](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/github-actions.html#github-secrets))

*00:58:09–01:06:01*

- **Q:** A teammate fixes the failing "Publish image to Docker Hub" run by typing their Docker Hub password directly into `publish-dockerhub.yml`. Critique the fix.
    - **A:** Reject it. You don't want a password in a plain-text file that the whole world can see. Credentials go in the repository's **Settings** → **Secrets and variables** → **Actions** as a repository secret, and the workflow reads them through `secrets.`. *(00:44:20)*

- **Q:** A student with two-factor authentication on Docker Hub stores their Docker Hub login password as the `DOCKER_PASSWORD` secret. Judge whether the workflow will be able to log in.
    - **A:** It won't. With two-factor authentication enabled, the login password doesn't work. You create a personal access token on Docker Hub, and the token becomes your password. GitHub, AWS, Google, Snowflake and Databricks work the same way. *(01:01:40)*

- **Q:** A student names their new repository secret `DOCKER_TOKEN` because it is a token, but leaves `publish-dockerhub.yml` reading `secrets.DOCKER_PASSWORD`. Assess this.
    - **A:** It will fail. The secret's name must match exactly what the workflow looks for after `secrets.`. Even a mistyped name has to be mistyped identically in both places. A rename to a token name may come later, but for now the file reads `DOCKER_PASSWORD`, so that is the name to use. *(01:03:20)*

- **Q:** A teammate pastes the token into a new repository secret without saving a copy, planning to look it up later in GitHub's settings if needed. Judge the plan.
    - **A:** It won't work. Once you save a secret, you can never see its value again, on GitHub or any similar service. You can edit it, or delete and recreate it, but you can't read it back, so be mindful of that. *(01:01:14)*

- **Q:** A group's analysis script connects to a database with the username and password written into the code, so it can run unattended. Recommend a better approach and justify it.
    - **A:** Keep the credentials out of the code base. The code should read them from an environment variable, for example with `os.environ` in Python, and prompt the user if the variable doesn't exist. That way the code can still run in an automated way without the password being hardcoded. *(01:04:15)*

## 11. Rendering the report inside the container ([32.5 Render reports in both languages](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/containers-uv-renv.html#render-reports-in-both-languages))

*01:06:01–01:09:30*

- **Q:** A group's README tells users to render with `docker compose exec analysis-env quarto render reports/report-python.qmd`. Would you approve the README?
    - **A:** No; that command fails in class, with `ModuleNotFoundError: No module named 'yaml'`. The container has no normal Python, and everything Python lives under uv. The README should use `docker compose exec analysis-env uv run quarto render reports/report-python.qmd`, which is the same command you'd run on your own computer. *(01:07:46)*

- **Q:** A student says rendering on their own laptop is enough, and rendering inside the container adds nothing before GitHub Actions takes over. Assess this claim.
    - **A:** It is wrong. Rendering in the container puts all the compute in the container, not on your own machine. That helps assure you the image will work on another machine. Since the automation runs on GitHub in containers, it gives you more confidence the automated run will work. *(01:08:12)*

## 12. Validating the penguins data with pointblank ([41.2 Checking values](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#checking-values))

*01:11:55–01:17:28*

- **Q:** A teammate applies the same tolerant thresholds, warning at 1%, error at 5% and critical at 10%, both to a check for missing values the team expects never to happen and to range checks on body mass. Critique the choice.
    - **A:** One threshold doesn't suit both checks. If you expect no missing values, the threshold for missingness should be zero. For something like values out of a range, some failures may be acceptable, so tiered warning, error and critical levels make sense there. *(01:14:53)*

- **Q:** A pointblank report flags the `species` check as critical because the expected set lists only Adelie and Chinstrap, and every Gentoo penguin fails. A teammate says the validation was a waste of time. Defend or reject that view.
    - **A:** Reject it. The check caught a wrong assumption about the data, that Gentoo wasn't a value. That is exactly what an early data check is for. You then go and fix the problem. *(01:17:47)*

## 13. Splitting passing and failing rows, and handing off work ([41.4 Splitting the passing and failing rows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pointblank.html#splitting-the-passing-and-failing-rows))

*01:17:28–01:20:02*

- **Q:** The group member doing validation plans to hold back all the data until every validation problem is fixed. Only then would they pass it to the teammate fitting the model. Assess this plan.
    - **A:** It blocks the team needlessly. pointblank can split the data into rows that passed and rows that failed. You save out the passing data and hand it on, so the modeller can do the train-test split and fit the model. Meanwhile you fix the failing rows and update the passing data set over time. *(01:18:29)*

---

- prompt: prompt-recall-5-evaluate.md @ 65eb21c
- prompt-hash: 6b82591e2f8e
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, terminal.txt, materials.md, notes-class-main--claude-opus-5-5.md
- generated: 2026-12-02
- notes-input: notes-class-main--claude-opus-5-5.md @ ee19f5d639bc, links and section references removed, diagrams removed
