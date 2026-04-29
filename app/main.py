import asyncio
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools
from .middlewares import handle_tool_errors
from .prompts import WEB_AGENT_SYSTEM_PROMPT
from .renderer import TextRenderer
from .stream_processor import process_chunk
from .config import config


async def main() -> None:
    renderer = TextRenderer()
    mcp_client = MultiServerMCPClient(config.mcp_servers)
    async with mcp_client.session("playwright") as session:
        tools = await load_mcp_tools(session)

        model = ChatGoogleGenerativeAI(
            model=config.chat_model,
            api_key=config.api_key,
            temperature=config.temperature,
        )
        agent = create_agent(
            model=model,
            tools=tools,
            system_prompt=WEB_AGENT_SYSTEM_PROMPT,
            middleware=[handle_tool_errors],
        )

        messages = []

        renderer.print(renderer.render_banner("W3 Pilot"))
        print("Type your commands or 'quit' to exit.")

        while True:
            user_input = input("\nYou: ")
            if user_input.lower() == "quit":
                break
            messages.append({"role": "user", "content": user_input})
            try:
                async for chunk in agent.astream(
                    {"messages": messages}, stream_mode="updates", version="v2"
                ):
                    process_chunk(renderer, chunk)
            except Exception as e:
                renderer.print(renderer.render_error(str(e)))


if __name__ == "__main__":
    asyncio.run(main())
