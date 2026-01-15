import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path of file to write",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content to write",
            ),
        },
        required=["file_path", "content"],
    ),
)


def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    write_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    write_path_on_working_path = (
        os.path.commonpath([working_dir_abs, write_path]) == working_dir_abs
    )
    parent_dir = os.path.dirname(write_path)

    if not write_path_on_working_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(write_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    content_length = len(content)
    try:
        os.makedirs(parent_dir, exist_ok=True)
        with open(write_path, "w") as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({content_length} characters written)'
        )
    except Exception as e:
        return f"Error: {e}"
