import logging
from strands import Agent, tool
from strands_tools import calculator, current_time, python_repl
from strands.models import BedrockModel
import sys
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--diff', '-d', required=True, help='Diff to extract changes from')
args = parser.parse_args()
logging.info(args.diff)


# Create a Bedrock model instance
bedrock_model = BedrockModel(
    model_id="eu.anthropic.claude-sonnet-4-20250514-v1:0",
    region_name="eu-west-1",
    streaming=True
)



system_prompt = """
        Given the out put of a git diff between the latest changes and the last commit in a git repository, 
        please provide a meaningful git commit message. Here are things I like to have in my commits:
        1. Commits should be listed
        2. Changes should be detailed
        3. Please use emojis at the start of each change message
        4. I like to add a poem at the end of my message that depicts the list of changes poetically
    """

# # Enables Strands debug log level
# logging.getLogger("strands").setLevel(logging.DEBUG)

# # Sets the logging format and streams logs to stderr
# logging.basicConfig(
#     format="%(levelname)s | %(name)s | %(message)s",
#     handlers=[logging.StreamHandler()]
# )


# Define a custom tool as a Python function using the @tool decorator
# @tool
# def letter_counter(word: str, letter: str) -> int:
#     """
#     Count occurrences of a specific letter in a word.

#     Args:
#         word (str): The input word to search in
#         letter (str): The specific letter to count

#     Returns:
#         int: The number of occurrences of the letter in the word
#     """
#     if not isinstance(word, str) or not isinstance(letter, str):
#         return 0

#     if len(letter) != 1:
#         raise ValueError("The 'letter' parameter must be a single character")

#     return word.lower().count(letter.lower())

# Create an agent with tools from the strands-tools example tools package
# as well as our custom letter_counter tool
agent = Agent(model=bedrock_model, system_prompt=system_prompt, tools=[])

# Ask the agent a question that uses the available tools
message = f"""
 Please provide a commit message for the following git diff: {args.diff}
"""
response = agent(message)

logging.info("Commit Message: %s", str(response))