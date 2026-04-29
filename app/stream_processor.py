from typing import TypedDict, Union
from .errors import UnhandledBlockTypeError, UnhandledStepError


class ToolCall(TypedDict):
    tool_name: str
    args: str


class ModelResponse(TypedDict):
    text: str


class ToolResponse(TypedDict):
    response: str


def process_stream(step, data) -> Union[ModelResponse, ToolCall, ToolResponse]:
    block = data["messages"][-1].content_blocks[0]
    if step == "model":
        if block["type"] == "tool_call":
            return {"tool_name": block["name"], "args": str(block["args"])}
        elif block["type"] == "text":
            return {"text": block["text"]}
        else:
            raise UnhandledBlockTypeError("model", block["type"])

    elif step == "tools":
        if block["type"] == "text":
            return {"response": block["text"]}
        else:
            raise UnhandledBlockTypeError("tools", block["type"])
    else:
        raise UnhandledStepError(step)


def process_chunk(renderer, chunk):
    """Process a chunk and render the output."""
    if chunk["type"] == "updates":
        for step, data in chunk["data"].items():
            renderer.print(renderer.render_step(step))
            block = process_stream(step, data)
            if "tool_name" in block:
                renderer.print(
                    renderer.render_tool_call(block["tool_name"], block["args"])
                )
            elif "response" in block:
                renderer.print(renderer.render_tool_response(block["response"]))
            else:
                renderer.print(renderer.render_model_response(block["text"]))
