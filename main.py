import os
from dotenv import load_dotenv
from google import genai
from argparse import ArgumentParser
# from google.genai import types

parser = ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

messages = [
    genai.types.Content(role="user", parts=[genai.types.Part(text=args.user_prompt)])
]

response = client.models.generate_content(model="gemini-2.5-flash", contents=messages)


if response.usage_metadata is None:
    raise RuntimeError("usage_metadata is 'None', possible failed API request.")

print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

print(response.text)

# def main():
#     print("Hello from ai-agent-python!")
#
#
# if __name__ == "__main__":
#     main()
