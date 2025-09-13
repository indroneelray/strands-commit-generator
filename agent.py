import logging
from strands import Agent, tool
from strands_tools import calculator, current_time, python_repl
from strands.models import BedrockModel
import sys
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--diff', '-d', required=True, help='Diff to extract changes from')
args = parser.parse_args()
logging.log(args.diff)


# Create a Bedrock model instance
bedrock_model = BedrockModel(
    model_id="eu.amazon.nova-pro-v1:0",
    region_name="eu-west-1",
    streaming=True
)



system_prompt = """
        Given the out put of a git diff between the latest changes and the last commit in a git repository, 
        please provide a meaningful git commit message. Here are things I like to have in my commits:
        1. Commits should be listed
        2. Changes should be detailed
        3. Please use emojis at the start of each change message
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
message = """
"The User's goal is to view all initiatives.\n(2) The tool result has provided a list of initiatives.\n(3) The best action plan is to format the response in JSON with markdown content and references.\n(4) The action plan is complete.\n(5) No additional actions are needed.\n(6) No additional information is required.\n(7) I have everything I need to provide the final response.\n\n\n{\n  \"markdown\": \"## List of All Initiatives\\n\\n### Draft Initiatives\\n1. **Thijs' Test Initiative**\\n   - Status: `DRAFT`\\n   - Created: 2023-08-03\\n\\n2. **Theme relations**\\n   - Status: `DRAFT`\\n   - Created: 2023-10-16\\n\\n3. **Testing new duration**\\n   - Status: `DRAFT`\\n   - Source: OPERATIONS AND MAINTENANCE\\n   - Created: 2023-10-18\\n\\n4. **New DUration example initiative**\\n   - Status: `DRAFT`\\n   - Created: 2023-10-18\\n\\n5. **Radar love2**\\n   - Status: `DRAFT`\\n   - Created: 2023-11-01\\n\\n6. **New Testing editor1**\\n   - Status: `DRAFT`\\n   - Created: 2024-04-29\\n\\n7. **Testing first time BON creation description**\\n   - Status: `DRAFT`\\n   - Created: 2024-04-30\\n\\n8. **Something something somehting**\\n   - Status: `DRAFT`\\n   - Created: 2025-03-25\\n\\n9. **Quick add test - 1743773275503**\\n   - Status: `DRAFT`\\n   - Created: 2025-04-04\\n\\n10. **Quick add test - 1743773342097**\\n    - Status: `DRAFT`\\n    - Created: 2025-04-04\\n\\n11. **Initiative 3510**\\n    - Status: `DRAFT`\\n    - Created: 2025-05-27\\n\\n### Active Initiatives\\n1. **Testing new create form**\\n   - Status: `ACTIVE`\\n   - Source: VISION\\n   - Created: 2023-10-25\\n\\n2. **Test New Initiative**\\n   - Status: `ACTIVE`\\n   - Source: VISION\\n   - Created: 2023-11-14\\n\\n### Summary\\n- **Total Initiatives**: 13\\n- **Draft**: 11\\n- **Active**: 2\",\n  \"references\": [\n    {\n      \"type\": \"INITIATIVE\",\n      \"id\": \"01H6XTTAK67P9T6EFV7A6DF74S\"\n    },\n    {\n      \"type\": \"INITIATIVE\",\n      \"id\": \"01HCW9P8HGAJPZYF49WVNM8YSX\"\n    },\n    {\n      \"type\": \"INITIATIVE\",\n      \"id\": \"01HD17DR9WHMRQWB12B346A3Q6\"\n    },\n    {\n      \"type\": \"INITIATIVE\",\n      \"id\": \"01HD1FMXCSTB29YZY8XW4P5Z9G\"\n    },\n    {\n      \"type\": \"INITIATIVE\",\n      \"id\": \"01HDKBZDR1MZPGM17ZC75XZH25\"\n    },\n    {\n      \"type\": \"INITIATIVE\",\n      \"id\": \"01HE5TDNZ50EVC58F1H74Y32KW\"\n    },\n    {\n      \"type\": \"INITIATIVE\",\n      \"id\": \"01HF70733J2A6Z4QNS3QX2RYM6\"\n    },\n    {\n      \"type\": \"INITIATIVE\",\n      \"id\": \"01HWMQERMSG44WVY7P1R4Z9AX8\"\n    },\n","sessionId":"ebcaa305-8549-45b4-8912-a2fcbfc33d1c","responseId":"a495fa6d-abe2-44ed-b647-f0e928de3106"
"""
response = agent(message)

logging.info("Response: %s", str(response))