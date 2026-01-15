import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["directory"],
    ),
)


def get_files_info(working_directory, directory="."):
    try:
        # 1. Resolve absolute working directory
        working_dir_abs = os.path.abspath(working_directory)

        # 2. Build normalized target directory path
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # 3. Ensure target_dir is inside working_dir_abs
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # 4. Ensure target_dir is actually a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # 5. Build a list of info lines for each item
        lines = []
        for name in os.listdir(target_dir):
            item_path = os.path.join(target_dir, name)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            lines.append(f"- {name}: file_size={size} bytes, is_dir={is_dir}")

        # Join lines into a single string
        return "\n".join(lines)

    except Exception as e:
        # 6. Catch any unexpected errors
        return f"Error: {e}"
