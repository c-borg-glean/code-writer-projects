# Code Writer Test Projects

A test project for demonstrating **Glean Code Writer** — an AI-powered code action in Glean Assistant, Agents, and Slack that debugs, edits code, addresses comments, and opens draft pull requests end-to-end with enterprise-grade security and admin controls. No local setup required.

## What is Code Writer?

Code Writer proposes and applies small, targeted code changes by opening **draft pull requests** in GitHub. It can:

- Fix bugs and resolve stack traces
- Implement new features and refactor code
- Update documentation and error messages
- Address PR review comments

## Connecting This Repo to Glean Code Writer

### 1. Install the Glean GitHub App
- Go to your GitHub org settings
- Install the [Glean GitHub App](https://github.com/apps/glean-github-app-oauth) for your organization
- Grant **read and write access** to this repository

### 2. Configure the GitHub Connector
- In the Glean **Admin Console**, go to **Data Sources**
- Add or configure **GitHub** as a data source
- Ensure this repository is included in the crawl scope
- Wait for the initial crawl to complete

### 3. Set Up the Code Writer Action Pack
- In the Admin Console, go to **Actions** > click **+ Add**
- Select the **Code generation** action template
- Choose your GitHub data source instance
- Configure authentication (Central OAuth)
- Control access by selecting which users/groups can use Code Writer

### 4. First-Time User Setup
- The first time a user invokes Code Writer, they will be prompted to connect their personal GitHub account via OAuth
- After that, tokens refresh automatically

## Example Prompts to Try

Try these prompts in Glean Assistant or Slack:

- *"Use Code Writer to fix the divide-by-zero bug in `src/calculator.py` and open a draft PR."*
- *"Add input validation to the `create_user` method in `src/user_manager.py` and open a draft PR."*
- *"Add type hints to all functions in `src/utils.py` and open a draft PR with the changes."*
- *"The `test_divide_by_zero` test is failing — use Code Writer to fix the underlying bug and open a draft PR."*
- *"Update the README with a project architecture section and open a draft PR."*

## Project Structure

```
code-writer-projects/
├── README.md
├── requirements.txt
├── .gitignore
├── .github/
│   └── PULL_REQUEST_TEMPLATE.md
├── src/
│   ├── calculator.py       # Basic calculator (has a deliberate divide-by-zero bug)
│   ├── user_manager.py     # Simple user management
│   └── utils.py            # Helper utility functions
└── tests/
    ├── test_calculator.py   # Calculator tests (includes test that catches the bug)
    └── test_user_manager.py # User manager tests
```

## Running Tests

```bash
pip install -r requirements.txt
pytest tests/ -v
```
