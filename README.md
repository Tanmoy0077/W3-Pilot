# W3 Pilot

[![Python Version](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

W3 Pilot is an advanced browser automation agent powered by Playwright and AI. It provides an interactive command-line interface where users can instruct an AI agent to perform web browsing tasks, automate interactions, extract data, and more through natural language commands.

## Features

- **AI-Powered Automation**: Uses Google Gemini models to understand and execute natural language web automation commands
- **Playwright Integration**: Leverages Playwright's robust browser automation capabilities via MCP (Model Context Protocol)
- **Interactive CLI**: Real-time interaction with step-by-step execution feedback
- **Comprehensive Tool Suite**: Supports navigation, form filling, clicking, screenshot capture, network monitoring, and more
- **Error Handling**: Intelligent error recovery and retry mechanisms


## Prerequisites

- Python 3.12 or higher
- Node.js and npm (for Playwright MCP server)
- Google Gemini API key

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Tanmoy0077/W3-Pilot.git
   cd W3-Pilot
   ```

2. **Install Python dependencies:**
   ```bash
   uv pip install -e .
   ```

3. **Install Playwright browsers:**
   ```bash
   npx playwright install
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_API_KEY=your_google_gemini_api_key_here
   ```

## Usage

Run the application:

```bash
python -m app.main
```

You'll see the W3 Pilot banner, and you can start entering commands:

```
W3 Pilot
Type your commands or 'quit' to exit.

You: Navigate to https://github.com and take a screenshot
```

The AI agent will interpret your command and execute it using browser automation tools, providing real-time feedback on each step.

### Example Commands

- "Go to Google and search for 'Python tutorials'"
- "Navigate to my Gmail inbox and check for unread messages"
- "Fill out the contact form on example.com with name 'John Doe', email 'john@example.com', and message 'Hello'"
- "Take a screenshot of the current page"
- "Extract all the links from the current page"

## Architecture

W3 Pilot uses a modular architecture:

- **LangChain**: Orchestrates the AI agent and tool calling
- **MCP (Model Context Protocol)**: Provides standardized tool interfaces
- **Playwright**: Handles browser automation and web interactions
- **Google Gemini**: Powers the language model for understanding user commands

The system prompt guides the agent through systematic web automation with observation, action, and verification phases.

## Todo

- [ ] Add support for multiple LLM providers
- [ ] Improve the terminal user interface and user experience
- [ ] Securely handle sensitive information like passwords and API keys
- [ ] Improve error handling mechanisms
- [ ] Implement configuration management
- [ ] Add tool call limits and retry mechanisms
- [ ] Build the CLI tool


## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Playwright](https://playwright.dev/) for browser automation
- [LangChain](https://www.langchain.com/) for AI orchestration
- [Google Gemini](https://gemini.google.com/) for language models
- [MCP](https://modelcontextprotocol.io/) for standardized tool interfaces</content>
<parameter name="filePath">README.md