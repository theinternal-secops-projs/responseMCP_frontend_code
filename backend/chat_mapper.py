def map_chat_to_tool(message: str, tools: list):
    msg = message.lower()

    for tool in tools:
        name = tool["name"].lower()

        if "isolate" in msg and "isolate" in name:
            return tool, extract_arg(tool, message)

        if "find" in msg or "get" in msg:
            if "machine" in name or "device" in name:
                return tool, extract_arg(tool, message)

        if "echo" in msg and "echo" in name:
            return tool, {"text": message.replace("echo", "").strip()}

    return None, None


def extract_arg(tool, message):
    props = tool.get("input_schema", {}).get("properties", {})
    if not props:
        return {}

    key = list(props.keys())[0]
    return {key: message.split()[-1]}
