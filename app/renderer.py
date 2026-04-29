from pyfiglet import Figlet
from rich.console import Console
from rich.theme import Theme


class TextRenderer:
    custom_theme = Theme(
        {
            "banner": "yellow",
            "tool_call": "blue",
            "tool_response": "blue",
            "agent": "green",
            "error": "red",
            "step": "magenta",
            "prompt": "yellow",
            "input": "yellow",
            "debug": "magenta",
        }
    )

    def __init__(
        self, font: str = "5lineoblique", width: int = 100, console: Console = None
    ):
        self.fig = Figlet(font=font, width=width)
        self.console = console or Console(theme=self.custom_theme)

    def print(self, markup: str, **kwargs) -> None:
        self.console.print(markup, **kwargs)

    def render_banner(self, text: str) -> str:
        return self.fig.renderText(text)

    def render_tool_call(self, tool_name: str, args: str) -> str:
        return f"[tool_call]Tool Call: {tool_name}\nArgs: {args}[/tool_call]"

    def render_tool_response(self, response: str) -> str:
        return f"[tool_response]Tool Response:\n{response}[/tool_response]"

    def render_model_response(self, text: str) -> str:
        return f"[agent]Agent: {text}[/agent]"

    def render_error(self, message: str) -> str:
        return f"[error]Error: {message}[/error]"

    def render_step(self, step: str) -> str:
        return f"[step]Step: {step}[/step]"

    def render_debug(self, content: str) -> str:
        return f"[debug]content: {content}[/debug]"
