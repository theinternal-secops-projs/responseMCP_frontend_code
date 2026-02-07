```markdown
# ResponseMCP Lightweight UI Console

A lightweight local web UI for interacting with a **ResponseMCP (Model Context Protocol) server**.  
This project provides a simple **chat-style + tool-driven interface** to execute real MCP tools (such as device isolation, queries, etc.) via a FastAPI backend.

Designed to be:

- Minimal  
- Fast  
- Easy to run locally  
- Easy to extend later  

No heavy frameworks. No complex setup.

---

## Features

### Implemented (Steps 1–3)

- Chat → MCP tool execution  
- Dynamic MCP tool discovery  
- Automatic parameter input from MCP schema  
- Pretty JSON result viewer (syntax highlighted)  
- Tool descriptions + grouping  
- Lightweight FastAPI backend  
- SSE-based MCP integration  
- Local execution logs  
- Clean dark UI  

---

## Architecture

```

Browser UI
↓
FastAPI Backend
↓
MCP SSE Client (Python)
↓
ResponseMCP Server
↓
Microsoft Defender APIs

```

---

## Project Structure

```

response-ui/
│
├── backend/
│   ├── app.py
│   ├── mcp_wrapper.py
│   ├── chat_mapper.py
│   ├── logs.json
│   ├── requirements.txt
│   └── .env (optional)
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
└── README.md

```

---

## Prerequisites

You must have:

- Python 3.9+  
- Your **ResponseMCP server running**  
- Azure credentials configured in the MCP project (`.env`)  
- Defender API permissions working  

---

## Setup & Run

### 1. Start your ResponseMCP server

From your original project, ensure:

- `.env` contains Azure credentials  
- MCP server running  
- SSE endpoint reachable (usually `/sse`)  

Example:

```

python server.py

```

---

### 2. Setup Backend

```

cd response-ui/backend
pip install -r requirements.txt

```

If your MCP endpoint is different, edit `.env`:

```

MCP_URL=[http://localhost:8000/sse](http://localhost:8000/sse)

```

---

### 3. Start Backend

```

uvicorn app:app --reload

```

Backend runs at:

```

[http://localhost:8000](http://localhost:8000)

```

---

### 4. Open UI

Open in browser:

```

response-ui/frontend/index.html

```

No frontend server required.

---

## How to Use

### Chat

You can type commands like:

```

Echo hello
Find device WIN10-01
Isolate device WIN10-01

```

System will:

- Map chat → MCP tool  
- Execute via MCP  
- Display structured result  

---

### Tool Panel

Right panel shows all MCP tools dynamically.

For each tool:

1. Fill required parameters  
2. Click **Run**  
3. Result shown in JSON viewer  

---

### Logs

Bottom panel shows executed actions:

- Tool used  
- Parameters  
- Status  
- Timestamp  

Stored locally in:

```

backend/logs.json

```

---

## Configuration

### Change MCP Endpoint

Edit:

```

backend/.env

```

Example:

```

MCP_URL=[http://localhost:8000/sse](http://localhost:8000/sse)

```

---

## Troubleshooting

### Tools not loading

Check:

- MCP server running  
- Correct SSE endpoint  
- Backend console for errors  

---

### MCP connection failed

Verify:

- Azure credentials valid  
- Defender API permissions OK  
- MCP server logs  

---

### Tool execution fails

Check:

- Correct parameters  
- MCP tool schema  
- Backend console error  

---

## Security Notes

This UI is **local-use oriented**.

For production, you should add:

- Authentication  
- Role-based access  
- Approval workflow for critical actions  
- TLS / HTTPS  
- Audit logging  
- Rate limiting  

---

## Roadmap (Next Steps)

Planned features:

- Approval before isolate / kill  
- Defender connection status  
- Live streaming MCP responses  
- Tool auto-refresh  
- Better chat parser  
- JSON collapse/expand viewer  
- UI authentication  
- Production deployment option  

---

## License

Use freely for learning, research, and internal projects.
```
