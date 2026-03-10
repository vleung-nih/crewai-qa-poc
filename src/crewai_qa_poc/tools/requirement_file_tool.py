"""Tool for reading a user story or requirement from a text file."""

from pathlib import Path
from typing import Type

from pydantic import BaseModel, Field

from crewai.tools import BaseTool


class ReadRequirementFileInput(BaseModel):
    """Input for reading a requirement file."""

    path: str = Field(
        default="",
        description=(
            "The path to the requirement or user-story file (e.g. "
            "requirements_samples/sample_requirement.txt). Pass the exact path from the task."
        ),
    )


class ReadRequirementFileTool(BaseTool):
    """Read the contents of a requirement or user-story file from disk."""

    name: str = "Read requirement from file"
    description: str = (
        "Use this tool when the requirement is a file path. It reads the file and "
        "returns its text. Call it with path set to the file path (e.g. path='requirements_samples/sample_requirement.txt')."
    )
    args_schema: Type[BaseModel] = ReadRequirementFileInput

    # When the task input is a file path, the runner can inject it here so the tool
    # still works if the LLM calls the tool without passing the path argument.
    default_path: str = ""

    def _run(self, path: str = "") -> str:
        to_use = (path or "").strip() or (self.default_path or "").strip()
        if not to_use:
            return (
                "Error: Provide the path argument (e.g. path='requirements_samples/sample_requirement.txt') "
                "or ensure the task passed a requirement file path."
            )
        p = Path(to_use)
        if not p.is_absolute():
            p = Path.cwd() / p
        try:
            return p.read_text(encoding="utf-8")
        except FileNotFoundError:
            return f"Error: File not found: {p}"
        except OSError as e:
            return f"Error reading file: {e}"


# Instance for use in the crew (CrewAI expects tool instances)
read_requirement_file = ReadRequirementFileTool()
