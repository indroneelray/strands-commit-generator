import logging
from strands import Agent, tool
from strands_tools import calculator, current_time, python_repl
from strands.models import BedrockModel
from strands.models.ollama import OllamaModel
import sys
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--diff', '-d', required=True, help='Diff to extract changes from')
args = parser.parse_args()
logging.info(args.diff)


# # Create a Bedrock model instance
# model = BedrockModel(
#     model_id="eu.anthropic.claude-sonnet-4-20250514-v1:0",
#     region_name="eu-west-1",
#     streaming=True
# )

# Ollama
model = OllamaModel(
  host="http://localhost:11434",
  model_id="llama3.2:latest"
)



system_prompt = """
        Given the out put of a git diff between the latest changes and the last commit in a git repository, 
        please provide a meaningful git commit message. Here are things I like to have in my commits:
        1. Commits should be listed
        2. Changes should be detailed
        3. Please use emojis at the start of each change message
        4. I like to add a poem at the end of my message that depicts the list of changes poetically
    """

# Create an agent with defined model

agent = Agent(model=model, system_prompt=system_prompt, tools=[])

# Ask the agent a question that uses the available tools
message = f"""
 Please provide a commit message for the following git diff: {args.diff}
"""
response = agent(message)

logging.info("Commit Message: %s", str(response))