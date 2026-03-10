# CrewAI QA POC

A small proof-of-concept using [CrewAI](https://github.com/joaomdmoura/crewai) to explore **multi-agent collaboration** with a QA-themed workflow.

## What it does

1. **QA Analyst** agent: takes a user story or requirement and generates structured test cases (positive, negative, edge).
2. **QA Reviewer** agent: reviews those test cases for coverage and clarity, and suggests improvements. It receives the analyst’s output as **context**.

You can change the requirement in `main.py` and re-run to try different inputs.

## Concepts you’ll see

- **Agents**: role, goal, backstory (in `config/agents.yaml`).
- **Tasks**: description, expected output, assigned agent; the review task uses **context** from the generate task (`config/tasks.yaml`).
- **Crew**: runs tasks in **sequential** order and passes context between them (`crew.py`).

## Setup

1. **Python**: 3.10–3.13.

2. **Install dependencies** (from repo root):

   ```bash
   cd crewai-qa-poc
   uv venv
   source .venv/bin/activate   # or .venv\Scripts\activate on Windows
   uv pip install -e .
   ```

   Or with pip:

   ```bash
   pip install -e .
   ```

3. **Environment**: copy `.env.example` to `.env` and set your **AWS Bedrock** credentials:

   ```bash
   cp .env.example .env
   # Edit .env and set:
   #   AWS_ACCESS_KEY_ID=your_access_key
   #   AWS_SECRET_ACCESS_KEY=your_secret_key
   #   AWS_DEFAULT_REGION=us-east-1   # or your Bedrock region
   ```

   The crew is configured to use **AWS Bedrock** with **Amazon Nova Lite** (on-demand). Credentials can be from IAM user keys, `~/.aws/credentials`, or env vars. See [CrewAI AWS Bedrock](https://docs.crewai.com/concepts/llms#aws-bedrock) for other models and options.

## Run

From the **project root** `crewai-qa-poc/` (required so CrewAI can write its task-output DB to `.crewai_storage/` and avoid "attempt to write a readonly database" errors):

```bash
# Ensure .env is loaded (e.g. in activated venv)
python -m crewai_qa_poc.main
```

Or after `pip install -e .`:

```bash
crewai-qa-poc
```

Output appears in the console. If the review task is configured with `output_file`, the report is also written to `output/test_cases_and_review.md` (create `output/` if needed).

## Project layout

- `src/crewai_qa_poc/config/agents.yaml` – QA Analyst and QA Reviewer agents.
- `src/crewai_qa_poc/config/tasks.yaml` – generate task and review task (with context).
- `src/crewai_qa_poc/crew.py` – crew definition and wiring.
- `src/crewai_qa_poc/main.py` – entry point and sample requirement.
- `src/crewai_qa_poc/tools/` – custom tools. The QA Analyst has **read_requirement_file**: reads a user story from a text file (e.g. `requirements_samples/sample_requirement.txt`). Pass a file path as the requirement in `main.py` to have the agent use the tool.
- `requirements_samples/` – sample requirement files you can pass as the requirement input to try the tool.

## Extending

- **Use a different Bedrock model**: edit `config/agents.yaml` and change the `llm` value (e.g. `bedrock/amazon.nova-micro-v1:0` for Nova Micro). See [CrewAI Bedrock models](https://docs.crewai.com/concepts/llms#aws-bedrock).
- **Requirement from file**: in `main.py`, set `inputs["requirement"]` to a path like `"requirements_samples/sample_requirement.txt"`; the analyst will use the tool to load it.
- Change the requirement in `main.py` or add CLI args to pass it.
- Add more agents or tasks (e.g. a “prioritizer” that orders test cases) and chain them with `context`.
