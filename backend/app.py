from fastapi import FastAPI, Request
import json
import time
from mcp_wrapper import mcp_client
from chat_mapper import map_chat_to_tool

app = FastAPI()
LOG_FILE = "logs.json"


def log_action(tool, target, status):
    try:
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append({
        "time": time.strftime("%H:%M:%S"),
        "tool": tool,
        "target": target,
        "status": status
    })

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)


@app.get("/tools")
async def get_tools():
    tools = await mcp_client.list_tools()
    return tools


@app.post("/tool/{tool_name}")
async def execute_tool(tool_name: str, request: Request):
    params = await request.json()

    try:
        result = await mcp_client.call_tool(tool_name, params)
        log_action(tool_name, str(params), "Success")
        return {"success": True, "result": result}
    except Exception as e:
        log_action(tool_name, str(params), "Failed")
        return {"success": False, "error": str(e)}


@app.post("/chat")
async def chat(request: Request):
    body = await request.json()
    message = body.get("message", "")

    tools = await mcp_client.list_tools()
    tool, args = map_chat_to_tool(message, tools)

    if not tool:
        return {"reply": "Command not mapped to any MCP tool."}

    result = await mcp_client.call_tool(tool["name"], args)

    return {
        "tool": tool["name"],
        "arguments": args,
        "result": result
    }


@app.get("/logs")
def logs():
    try:
        with open(LOG_FILE, "r") as f:
            return json.load(f)
    except:
        return []


@app.get("/status")
def status():
    return {"mcp": "Connected"}
