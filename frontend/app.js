const chatBox = document.getElementById("chatBox");
const chatInput = document.getElementById("chatInput");
const toolsDiv = document.getElementById("tools");
const logsDiv = document.getElementById("logs");

function syntaxHighlight(json) {
  if (typeof json != "string") {
    json = JSON.stringify(json, undefined, 2);
  }

  return json.replace(
    /("(\\u[\da-fA-F]{4}|\\[^u]|[^\\"])*"(\s*:)?|\b(true|false|null)\b|-?\d+)/g,
    function (match) {
      let cls = "json-number";
      if (/^"/.test(match)) {
        if (/:$/.test(match)) cls = "json-key";
        else cls = "json-string";
      } else if (/true|false/.test(match)) cls = "json-boolean";
      else if (/null/.test(match)) cls = "json-null";
      return `<span class="${cls}">${match}</span>`;
    }
  );
}

function formatJSON(obj) {
  return `<pre class="json">${syntaxHighlight(obj)}</pre>`;
}

chatInput.addEventListener("keypress", async (e) => {
  if (e.key === "Enter") {
    const msg = chatInput.value;
    chatInput.value = "";

    appendChat("You", msg);

    const res = await fetch("http://localhost:8000/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ message: msg })
    });

    const data = await res.json();
    appendChat("System", formatJSON(data));
  }
});

function appendChat(sender, html) {
  chatBox.innerHTML += `<div><b>${sender}</b>${html}</div>`;
  chatBox.scrollTop = chatBox.scrollHeight;
}

async function loadTools() {
  const res = await fetch("http://localhost:8000/tools");
  const tools = await res.json();

  toolsDiv.innerHTML = "";

  tools.forEach(tool => {
    const container = document.createElement("div");
    container.innerHTML = `<div class="group-title">${tool.name}</div>`;

    const inputs = {};

    if (tool.input_schema && tool.input_schema.properties) {
      for (const key in tool.input_schema.properties) {
        const input = document.createElement("input");
        input.placeholder = key;
        input.className = "param";
        container.appendChild(input);
        inputs[key] = input;
      }
    }

    const btn = document.createElement("button");
    btn.innerText = "Run";

    btn.onclick = async () => {
      const params = {};
      for (const key in inputs) {
        params[key] = inputs[key].value;
      }

      const res = await fetch(`http://localhost:8000/tool/${tool.name}`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(params)
      });

      const data = await res.json();
      appendChat("Tool Result", formatJSON(data));
    };

    container.appendChild(btn);
    toolsDiv.appendChild(container);
  });
}

loadTools();
