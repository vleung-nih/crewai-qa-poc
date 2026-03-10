#!/usr/bin/env python3
"""Run the QA crew: pass a requirement, get test cases + review."""

from pathlib import Path

from dotenv import load_dotenv

# Load .env from current working directory (run from project root)
load_dotenv()

# Force CrewAI to use a writable directory for its SQLite task-output DB.
# Avoids "attempt to write a readonly database" when the default (appdirs) path isn't writable.
_crewai_storage = Path(__file__).resolve().parent.parent.parent / ".crewai_storage"
_crewai_storage.mkdir(parents=True, exist_ok=True)
import crewai.utilities.paths as _crewai_paths  # noqa: E402
_crewai_paths.db_storage_path = lambda: str(_crewai_storage)

from crewai_qa_poc.crew import CrewaiQaPocCrew  # noqa: E402


OUTPUT_FILE = "output/test_cases_and_review.md"


def run():
    """Run the crew with a sample requirement."""
    Path("output").mkdir(exist_ok=True)

    # Pass a file path so the agent uses read_requirement_file to load the text.
    # When it's a path, we inject it into the tool so the tool still works if the LLM omits the path argument.
    requirement = "requirements_samples/sample_requirement.txt"
    inputs = {"requirement": requirement}
    crew_instance = CrewaiQaPocCrew(requirement_file_path=requirement)
    result = crew_instance.crew().kickoff(inputs=inputs)
    print("\n--- Crew finished ---\n")
    print(result)

    # Write combined report: test cases (analyst) + review (reviewer)
    if result.tasks_output and len(result.tasks_output) >= 2:
        test_cases = result.tasks_output[0].raw
        review = result.tasks_output[1].raw
        combined = (
            "# Test Cases\n\n"
            f"{test_cases}\n\n"
            "---\n\n"
            "# Review\n\n"
            f"{review}\n"
        )
        Path(OUTPUT_FILE).write_text(combined, encoding="utf-8")
        print(f"\nCombined report written to {OUTPUT_FILE}")

    return result


if __name__ == "__main__":
    run()
