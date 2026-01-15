import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        norm_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = (
            os.path.commonpath([working_dir_abs, norm_file_path]) == working_dir_abs
        )

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(norm_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not norm_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", norm_file_path]

        if isinstance(args, list):
            command.extend(args)

        completed_command = subprocess.run(
            command, cwd=working_directory, capture_output=True, text=True, timeout=30
        )

        if not completed_command.returncode == 0:
            return f"Process exited with code {completed_command.returncode}"
        if completed_command.stdout is None or completed_command.stderr is None:
            return "No output produced"
        return f"STDOUT: {completed_command.stdout}\nSTDERR: {completed_command.stderr}"

    except Exception as e:
        return f"Error: executing Python file: {e}"
