# GitHub Commit Message Generator 🚀

An AI-powered tool that generates meaningful, structured, and poetic commit messages from git diffs using Claude Sonnet 4.

## Features ✨

- **Intelligent Analysis**: Analyzes git diffs to understand code changes
- **Structured Messages**: Generates commit messages with detailed change descriptions
- **Emoji Integration**: Adds relevant emojis to categorize changes
- **Poetic Summaries**: Includes creative poems that poetically describe the changes
- **AWS Bedrock Integration**: Uses Claude Sonnet 4 via AWS Bedrock for high-quality output
- **Ollama Support**: Alternative local model support (commented out by default)

## Prerequisites 📋

- Python 3.12+
- AWS credentials configured (for Bedrock)
- Required Python packages (see installation)

## Installation 🔧

1. Clone the repository:
```bash
git clone <repository-url>
cd github-commit-generator
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install strands strands-tools
```

## Usage 💻

Generate a commit message by passing a git diff:

```bash
python agent.py --diff "$(git diff)"
```

Or using the short form:
```bash
python agent.py -d "$(git diff)"
```

### Example Workflow

```bash
# Make some changes to your code
git add .

# Generate commit message
python agent.py --diff "$(git diff --cached)"

# Use the generated message for your commit
git commit -m "Generated message here"
```

## Configuration ⚙️

### AWS Bedrock Setup
The tool uses AWS Bedrock with Claude Sonnet 4. Ensure your AWS credentials are configured:
- Region: `eu-west-1`
- Model: `eu.anthropic.claude-sonnet-4-20250514-v1:0`

### Alternative: Ollama (Local)
To use a local Ollama model instead, uncomment lines 22-26 in `agent.py` and comment out the Bedrock configuration.

## Commit Message Style 📝

The generated commit messages follow this structure:
1. **Listed Changes**: Each change is clearly itemized
2. **Detailed Descriptions**: Comprehensive explanation of modifications
3. **Emoji Categories**: Visual indicators for change types
4. **Poetic Summary**: A creative poem capturing the essence of changes

## Project Structure 📁

```
github-commit-generator/
├── agent.py           # Main application script
├── .gitignore        # Git ignore file
├── venv/             # Virtual environment
├── repl_state/       # REPL state directory
└── README.md         # This file
```

## Dependencies 📦

- **strands**: AI agent framework
- **strands-tools**: Additional tools for the agent
- **AWS Bedrock**: Claude Sonnet 4 model access

## Contributing 🤝

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request



## Author 👤

Indroneel Ray