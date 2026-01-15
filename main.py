import os
from dotenv import load_dotenv
from google import genai
from argparse import ArgumentParser
from google.genai import types
from prompts import system_prompt
from functions.get_files_info import schema_get_files_info
from call_function import available_functions, call_function


def main():
    parser = ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0,
            ),
        )

        function_responses = []

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
                for part in candidate.content.parts:
                    if part.function_call:
                        result = call_function(part.function_call)
                        function_responses.append(result.parts[0])
        if function_responses:
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            print("Final response:")
            print(response.text)
            break

    else:
        print("Maximum iterations reached without a final response")


if __name__ == "__main__":
    main()
