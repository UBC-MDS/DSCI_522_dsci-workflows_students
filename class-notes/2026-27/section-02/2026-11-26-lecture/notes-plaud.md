[](plaud://image?type=summaryCard&id=c_01a2194dbb8771888964b445c8116aae)

[](plaud://highlight-card?title=Highlight%20Summary&detail=Detail)

Daniel Chen led a technical lecture on a course template repository, Docker Compose, container-based development, GitHub Actions, and data validation. The central point was that the course is not only about getting code to run. Students need to understand and explain their technical choices, especially in settings such as technical interviews.

## Course template repository and expectations

Students were asked to create a repository from the course template, name it normally, clone it locally, and make it public. The template was updated after Daniel taught Sky’s course on 2026-11-25. It copies the needed files into a new repository without preserving a connection to the source repository.

A template differs from a fork. A fork remains connected to the original repository and limits reuse under a different name. A template creates an independent copy. Daniel said students can eventually create their own template repositories for preferred project structures, presentation setups, or recurring work.

The repository is intended as a reference implementation for the course. Daniel described it as close to a starting point from which a milestone or assignment could be completed. Still, **the course emphasizes understanding rather than merely producing working output.** Students should be able to explain what they built, why it works, and how they approached the problem.

Daniel linked this expectation to technical interviews. The baseline is increasingly that code can be made to work. Employers also need to know whether a person can reason through a problem, explain a process, and be trusted to think rather than provide unexamined AI-generated output.

## Docker Compose replaces long Docker commands

The repository includes a Docker Compose file with expanded comments. Docker Compose moves the flags from a long `docker run` command into a configuration file. That makes commands shorter and makes changes easier because users edit the file instead of repeatedly modifying a long terminal command.

- **Long Docker commands**: A `docker run` command can include flags for environment variables, ports, volumes, interactive use, terminal allocation, and other settings. These commands can become difficult to read, paste, and edit.
- **Compose configuration**: Docker Compose stores those settings in a file. Users then run shorter commands such as `docker compose build`, `docker compose up`, and `docker compose exec`.
- **Multiple containers**: Docker Compose can also coordinate multiple container runs, though the course example mainly uses it as a cleaner way to run a complex Docker command.
- **Comment convention**: Daniel distinguished explanatory comments with two hashes from optional lines that students may enable or disable with one hash.

### Service names, image names, and Docker Hub names

Docker Compose begins with `services`, followed by a named service. A service name provides a short identifier for a container defined in the Compose file. The same image can support multiple running containers, much as multiple Jupyter Lab sessions can run on different ports.

The Compose file can also build an image by pointing Docker to the Dockerfile. The configuration supplies the image tag, which lets `docker compose build` know what to build and how to name it.

Docker Hub images typically use the form `username/container-name`. Daniel recommended using this naming style from the start if an image will be pushed to Docker Hub or another registry. The local consequence is simply that Docker commands must use the full name.

He stressed that naming an image with a Docker Hub-style tag does not publish it. The analogy is Git: saving and committing work locally does not make it available to teammates until it is pushed. Likewise, a changed container does not update the registry unless it is pushed.

### Interactive terminals and the earlier Compose failure

The prior Docker Compose example stopped immediately because it did not allocate an interactive terminal. In ordinary Docker commands, Daniel had used `-it`. The Compose file needs the equivalent settings.

**The container exited because Docker was given a terminal session without instructions to keep that terminal active.** Adding the terminal-related settings and the appropriate default command corrected that behavior.

The configuration also exposes port 22 for an SSH demonstration. Port mappings follow the usual host-to-container pattern:

- The value on the right side of the colon is the port inside the container.
- The value on the left side is the port on the local computer.
- The host port differs from 22 because the local machine is already using port 22.

Daniel compared this to Jupyter Lab, which normally uses port 8888. A second Jupyter session may use 8889 instead.

### Volumes and workspace mounting

The Compose configuration mounts the current working directory into `/workspace` in the container. That makes the project files available in the container while preserving the files on the local machine.

SSH keys are also mounted or otherwise made available for GitHub-related work. Daniel said the SSH and Positron material is optional for the course. The course cannot require a particular IDE. He was showing one way to make remote connections because it can be useful.

## Dockerfile dependencies and isolated environments

The Dockerfile installs the software needed to make the project reproducible. Daniel framed containers as a way to version and snapshot both language packages and system software.

- **Base operating system**: The image is based on Ubuntu. A container inherits the software state of that operating system unless dependencies are explicitly changed or pinned.
- **System tools**: The example installs tools such as Git and Nano. It also needs an SSH server for the later Positron connection demonstration.
- **Quarto**: The container installs Quarto because the project report is a Quarto document. Reproducibility requires the container to use the intended Quarto version, not merely the same Python or R package versions.
- **Package-version compatibility**: A newer Quarto feature may require a newer Quarto release. A project can fail on another person’s machine if their system has not been updated.
- **Image size**: Daniel said Python-only users should likely use Ubuntu 26.04. He said one referenced container uses about 1.4 gigabytes of disk space, while another uses about 180 megabytes. Unneeded software adds substantial storage cost.

### UV, lock files, and virtual-environment placement

The Dockerfile uses UV for Python dependency management. It copies the relevant project files into the container, then runs `uv sync` to install the dependencies specified for the project.

Daniel highlighted the `--locked` behavior. **Using `uv sync` with the lock-file check provides a safety layer against mismatches between `pyproject.toml` and `uv.lock`.** If a dependency has been added to `pyproject.toml` without regenerating the lock file, the files are out of sync. Without the stricter check, the issue may pass unnoticed and only appear or correct itself later.

By default, `uv sync` creates a Python virtual environment in the current working directory. In this setup, that default creates a `.venv` directory under the mounted project workspace.

That default is a problem because the host project folder is mounted into the container. If the local Mac’s `.venv` is mounted over the container workspace, it can overwrite the Linux environment created inside the container. The installed packages may then be for the wrong operating system.

**The Compose and Docker configuration directs UV to place its virtual environment under `/opt` rather than `/workspace`.** This keeps the container’s environment separate from the host-mounted project directory. UV receives that location through environment variables.

The same principle applies to R packages. Their installation location can also be controlled with an environment variable so host-installed packages do not overwrite or conflict with container-installed packages.

Daniel compared environment variables to top-level settings variables in a script. They let users alter paths or behavior without rewriting the rest of the code.

### Default commands and starting the container

The Dockerfile’s `CMD` determines what the container runs when it starts without an explicit command.

For the Positron example, the default command starts the SSH server. If students do not care about remote IDE access, they can use Bash as the default command instead. A container that should return an interactive terminal still needs the Compose equivalent of `-it`.

After the image builds, Docker Compose reads the Compose file for the image tag and other settings. Daniel used `docker compose up` to start the container. A port-allocation issue appeared because another container from the prior day was still using the relevant port. He left that earlier container running during the demonstration.

Daniel distinguished two commands:

- **`docker compose ps`**: Shows containers associated with the current Compose configuration.
- **`docker ps -a`**: Shows all containers on the local computer, including exited containers and containers from prior work.

To enter the running service, Daniel used the Compose pattern `docker compose exec analysis-m bash`. The service name is the short name from the Compose file. The final argument is the command to execute inside that container.

Once inside the container, the configured working directory and volume mount make the project files available under `/workspace`. Docker itself was not installed in the demonstration container, so running Docker commands from within it failed as expected.

## Remote development through SSH and Positron

Daniel showed how an IDE can connect to a running Docker container over SSH. VS Code offers a Docker-related remote-container extension, but that approach may not be available in every VS Code fork.

Positron, Cursor, and other tools may resemble VS Code without having access to all Microsoft-provided extensions. Daniel said Positron is rewriting some extensions over time. Remote SSH remains a valid cross-tool option.

For the container SSH connection:

- The user is `root` because Docker grants root access within the container.
- The host is `localhost` with the forwarded SSH port.
- After connecting, the IDE terminal shows `root` rather than Daniel’s local username.
- The remote shell begins in `/root`, but the mounted project is available under `/workspace`.

**The IDE remains local software, but commands and computation run inside the container.** The file panel displays the container’s file system. In this example, the mounted workspace makes those files correspond to the local project folder.

Daniel described this as a small-scale example of cloud computing. A person might work through a browser-based Jupyter environment, connect directly to a remote machine, or run workloads on a home machine while carrying a laptop elsewhere.

### Ways to use containers during development

Daniel outlined several valid workflows:

- Work locally, then run the project in the container as a final reproducibility check.
- Work locally and in the container at the same time to compare behavior.
- Run resource-intensive or long-running work on another machine while using a laptop elsewhere.
- Use the container as a disposable environment for testing package changes, version downgrades, or uncertain experiments.

The container is especially useful for trying changes that may affect many packages. If an experiment fails, turning the container off and back on resets its environment. Daniel called this a reset button for the entire computer environment, not just the project code.

One limitation applies to rendered documents. **Do not render the same document from two places at once.** Rendering writes intermediate Markdown, HTML, or PDF-related files. Running two renders against the same mounted files can cause conflicts.

Testing code in both places is fine. Testing a new package in the container is also useful. If it works, the change can be returned to the project. If it does not, the container can be reset.

## GitHub Actions build and publish containers

The repository contains a `.github/workflows` directory with a GitHub Actions workflow. The workflow automates the Docker image build and publication process.

Daniel said the class would revisit GitHub Actions in 524. For the current milestone, students mainly need to copy the supplied workflow file and configure credentials.

### Why GitHub builds the images

A container built locally may not work on another computer architecture. Daniel’s Mac is M1 ARM-based. Some students use Intel-based Windows machines. Docker solves much of the operating-system problem by using Linux inside the container, but CPU architecture still differs.

**GitHub Actions builds images for both Intel/AMD and ARM systems, then combines them under one image name.** When a user runs `docker pull`, Docker can choose the matching image for that machine’s architecture.

Daniel said students could attempt this locally with `docker buildx`, but that would require additional emulation software. The course instead uses GitHub’s available ARM- and Intel-based Ubuntu runners.

### Workflow triggers and compute limits

The workflow is named “publish image to Docker Hub.” It supports manual triggering through `workflow_dispatch`. It also runs when changes are pushed to the repository, but only when environment-related files change.

This restriction prevents every minor edit from triggering a potentially expensive container build. Daniel gave the example of correcting a typo in an analysis file. That should not require a full Docker image rebuild.

GitHub Actions has limited free compute. Daniel said the organization has about **1,000 free GitHub Actions minutes per month**. Current builds take about two minutes, but builds had taken about 30 minutes the previous year. Many unnecessary 30-minute builds could quickly exhaust the available allowance.

The workflow identifies the environment-related files that should trigger an image rebuild. A manual rebuild remains possible when needed.

### Docker Hub publication and multi-architecture tags

The workflow creates an image name from the user’s Docker Hub username and repository name. It uses secrets rather than putting credentials in the workflow file.

The workflow:

- Checks out the repository.
- Converts the needed naming values to lowercase because Docker Hub does not allow capital letters in image names.
- Logs into Docker Hub.
- Builds an image for each target architecture.
- Tags and pushes the architecture-specific images.
- Combines them under one image name through Docker Buildx.
- Updates the Docker Compose file with the new image reference.

Daniel explained that the separate ARM and AMD images are bundled so a single Docker pull command can select the correct architecture automatically.

### Image versioning and the problem with `latest`

The course tags images with the first seven characters of the Git commit hash. Daniel said tags could also use explicit version numbers such as `4.6.2` or `4.6.3`.

He cautioned against relying on `:latest`. **`latest` only points to the most recently tagged image, not necessarily the most recently built image.** If a newly built image is not explicitly retagged as `latest`, pulling `latest` can return an older image.

The course does not allow `latest` because it undermines stable, reproducible environments. A project that updates every few weeks should usually use a specific known version rather than an automatically interpreted “latest” version.

## GitHub repository secrets and access tokens

The Actions workflow initially failed to log into Docker Hub because the required secrets were missing. Daniel showed where to configure them:

1. Open the repository’s Settings page, not the account settings page.
2. Open **Secrets and Variables**.
3. Choose the Actions secrets area.
4. Select **New Repository Secret**.
5. Enter the exact secret name expected by the workflow and its value.

The workflow expects `DOCKER_USERNAME` and `DOCKER_PASSWORD`. The username secret holds the Docker Hub username. The password secret can hold a Docker Hub password, but a personal access token is required if two-factor authentication is enabled.

Daniel said the current workflow name `DOCKER_PASSWORD` should eventually become `DOCKER_TOKEN` to better reflect its purpose. For now, the secret name must match what the workflow references. If the workflow expects a mistyped name, the secret would need the same exact name to work.

**A secret’s value is visible only when it is entered.** GitHub allows users to replace or recreate the secret later, but it does not display the saved value again.

Daniel connected this practice to remote services generally:

- GitHub often uses personal access tokens instead of account passwords.
- Docker Hub may require a token rather than a password.
- AWS, Google, Snowflake, Databricks, dashboard platforms, and similar services use comparable secret-storage patterns.
- Code should read credentials from environment variables rather than hardcoding them into source files.

For Python, Daniel referred to retrieving environment variables through the `os` module, including `os.getenv` or environment access through `os.environ`. R has equivalent functions for reading environment variables.

He suggested that code can read a required environment variable and prompt a user if it is missing. This separates credentials from code while still allowing automated execution.

Once the Docker Hub secrets are in place, the GitHub Action can authenticate, push the image to Docker Hub, and make an automated commit back to the repository with the updated image hash. Students should not be surprised if the GitHub Actions bot commits directly to the main branch or to a pull request.

## Running reports inside the container

Daniel showed how to execute commands in the container through Docker Compose. A command follows the pattern:

`docker compose exec analysis-m <command>`

For report rendering, the project needs to use UV because normal Python is not installed directly in the container. The relevant pattern is `uv run quarto render ...`, rather than invoking Python-dependent rendering commands outside UV.

**Rendering through `uv run` ensures the report uses the container’s managed Python environment.** All computation for that render occurs inside the container rather than on the host machine.

This gives students more confidence that a container built locally can run elsewhere. It also prepares them for GitHub Actions, which will later automate project execution.

Daniel connected the course sequence:

- Students created reports that include code.
- Students created Docker containers for reproducible environments.
- Students are now adding automation.
- The next stage is breaking code into smaller pieces and using automation to ensure the full pipeline still runs.

He described this as a learning exercise in refactoring. A common path is to first make a project work end to end, then divide it into smaller components. With experience, people may start with modular pieces from the beginning.

## Data validation for next week

Daniel introduced data validation as the next week’s task. A project may have data loading, preprocessing, modeling, and separate model pipelines. Before those steps can be trusted, the project needs to test whether assumptions about the data are true.

Students may already be checking assumptions manually through filtering, tables of unique values, Pandas operations such as `value_counts`, or tidyverse counts. The next assignment will use data-validation libraries to formalize those checks.

Daniel said two likely tools are Pointblank and Pandera. His preference is to perform as many checks as possible with Pointblank, then use Pandera for anything Pointblank does not cover. Students may choose differently.

### Adding Pointblank and Palmer Penguins through UV

The Pointblank example required packages that were not yet installed. Daniel used:

- `uv add pointblank`
- `uv add palmerpenguins`

Using `uv add` updates both `pyproject.toml` and the lock file, including package dependencies. This makes the dependencies part of the project’s managed environment.

### Pointblank checks and validation reports

Pointblank accepts a data set, a set of checks, and thresholds that determine whether problems produce warnings, errors, or critical results.

The package can visualize missing data. It groups rows to show where missingness appears in a data set. This can help identify patterns when data was collected sequentially. Daniel gave a hypothetical example in which the first 30 penguins might have missing measurements because the collection process was still being figured out.

**Missingness can have a systematic cause, so its location in the data can matter.**

Pointblank supports different validation rules:

- **Missing-value checks**: A column may be expected to have zero missing values, or it may permit some missingness.
- **Categorical-value checks**: A column can be checked against the set of expected categories.
- **Numeric-range checks**: Numeric values can be required to fall within specified lower and upper bounds.
- **Row-distinctness checks**: Rows can be tested to determine whether they are unique.

Thresholds can distinguish acceptable deviations from warning, error, and critical conditions. A missingness check may use a threshold of zero if no values should be missing. Other checks may permit a small amount of deviation.

### Deferred evaluation and the `interrogate` step

Pointblank lets users define several validation rules before running them. The rules do not calculate until the final `interrogate` step.

Daniel compared this to lazy evaluation and to the final `collect` operation in database work. The system can defer computation until it has all the required instructions and can apply optimizations.

The general process is:

1. Supply the data set.
2. Define the checks relevant to the analysis.
3. Run the validation through `interrogate`.
4. Review the resulting report.
5. Investigate and fix failures.

Daniel’s example intentionally omitted one penguin species from the expected categorical values. The resulting report showed a critical failure because Gentoo values appeared even though the expected set only included Adelie and Chinstrap. The example illustrated the value of early checks that reveal mistaken assumptions.

### Passing and failing data for pipeline work

Daniel said Pointblank is especially useful because it can produce separate data frames for passing and failing rows.

**Validation can allow a project to pass usable data to teammates while problematic records are still being investigated.** A data-validation and cleaning contributor can provide the rows that pass the checks so other team members can continue work on model fitting, train-test splits, regression, or other analysis.

The validation work can continue in parallel. As issues are corrected, the passing data set can be updated over time without blocking the rest of the project.

Pointblank also exists for R. Daniel said the approach is almost the same, with R using pipes rather than Python’s dot-based method chaining. The next week’s assignment will specify required checks, and students can choose between available packages based on which makes those checks easier to implement.
