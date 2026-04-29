import os
import asyncio
from pprint import pprint
from pyfiglet import Figlet
from colorama import Fore
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools
from .prompts import WEB_AGENT_SYSTEM_PROMPT

load_dotenv()

mcp_servers = {
    "playwright": {
        "transport": "stdio",
        "command": "npx",
        "args": ["@playwright/mcp@latest"],
    }
}


@wrap_tool_call
async def handle_tool_errors(request, handler):
    """Handle tool execution errors with custom messages."""
    try:
        return await handler(request)
    except Exception as e:
        return ToolMessage(
            content=f"Tool error: Please check your input and try again. ({str(e)})",
            tool_call_id=request.tool_call["id"],
        )


async def main() -> None:
    fig = Figlet(font="5lineoblique", width=100)
    mcp_client = MultiServerMCPClient(mcp_servers)
    async with mcp_client.session("playwright") as session:
        tools = await load_mcp_tools(session)

        model = ChatGoogleGenerativeAI(
            model="gemini-flash-lite-latest",
            api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=0.3,
        )
        agent = create_agent(
            model=model,
            tools=tools,
            system_prompt=WEB_AGENT_SYSTEM_PROMPT,
            middleware=[handle_tool_errors],
        )

        messages = []

        print(fig.renderText("W3 Pilot"))
        print(Fore.YELLOW + "Type your commands or 'quit' to exit." + Fore.RESET)

        while True:
            user_input = input(Fore.LIGHTYELLOW_EX + "\nYou: " + Fore.RESET)
            if user_input.lower() == "quit":
                break
            messages.append({"role": "user", "content": user_input})
            try:
                async for chunk in agent.astream(
                    {"messages": messages}, stream_mode="updates", version="v2"
                ):
                    if chunk["type"] == "updates":
                        for step, data in chunk["data"].items():
                            print(Fore.MAGENTA + f"Step: {step}" + Fore.RESET)
                            if step == "model":
                                block = data["messages"][-1].content_blocks[0]
                                if block["type"] == "tool_call":
                                    print(
                                        Fore.BLUE
                                        + f"Tool Call: {block['name']}\nArgs: {block['args']}"
                                        + Fore.BLUE
                                    )
                                elif block["type"] == "text":
                                    print(
                                        Fore.GREEN
                                        + f"Agent: {block['text']}"
                                        + Fore.RESET
                                    )
                                else:
                                    pprint(block)

                            elif step == "tools":
                                print(Fore.BLUE + "Tool Response:" + Fore.RESET)
                                block = data["messages"][-1].content_blocks[0]
                                if block["type"] == "text":
                                    print(Fore.BLUE + block["text"] + Fore.RESET)
                                else:
                                    pprint(block)
                            else:
                                print(
                                    Fore.LIGHTMAGENTA_EX
                                    + f"content: {data['messages'][-1].content_blocks}"
                                    + Fore.RESET
                                )
            except Exception as e:
                print(f"Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
