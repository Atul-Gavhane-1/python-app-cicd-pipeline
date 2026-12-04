import os
import platform
import socket
import time

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)
START = time.time()

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Python CI/CD Pipeline | Atul Gavhane</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,sans-serif;background:linear-gradient(135deg,#0f172a,#1e1b4b);color:#e2e8f0;min-height:100vh;padding:48px 16px;text-align:center}
main{max-width:760px;margin:auto}
h1{font-size:clamp(1.8rem,5vw,2.8rem);background:linear-gradient(90deg,#38bdf8,#a78bfa);-webkit-background-clip:text;background-clip:text;color:transparent}
.badge{display:inline-block;margin-bottom:16px;padding:6px 14px;border-radius:99px;background:#064e3b;color:#6ee7b7;font-size:.85rem}
p{margin-top:10px;color:#94a3b8}
.flow,.grid{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:32px}
.flow span{padding:10px 14px;border:1px solid #6366f1;border-radius:8px;animation:glow 5s infinite}
.flow span:nth-child(2){animation-delay:1s}.flow span:nth-child(3){animation-delay:2s}.flow span:nth-child(4){animation-delay:3s}
@keyframes glow{10%{background:#4f46e5;transform:translateY(-4px)}25%{background:transparent;transform:none}}
.card{flex:1 1 200px;padding:18px;border-radius:12px;background:#ffffff0d;border:1px solid #ffffff1a;overflow-wrap:anywhere}
.card small{display:block;color:#94a3b8;margin-bottom:6px}
footer{margin-top:40px;font-size:.85rem;color:#64748b}
a{color:#38bdf8}
</style>
</head>
<body>
<main>
<span class="badge">&#9679; Live</span>
<h1>Python App CI/CD Pipeline</h1>
<p>Code push &rarr; automatic deployment on AWS EC2</p>
<div class="flow"><span>GitHub Push</span><span>Webhook</span><span>Jenkins</span><span>Target Server</span></div>
<div class="grid">
<div class="card"><small>Server</small>{{ host }}</div>
<div class="card"><small>Python</small>{{ py }}</div>
<div class="card"><small>Uptime</small><b id="up">...</b></div>
</div>
<footer>Built by Atul Gavhane &middot; <a href="https://github.com/Atul-Gavhane-1/python-app-cicd-pipeline">Source code</a></footer>
</main>
<script>
async function tick(){
  try{
    const d=await (await fetch('/health')).json();
    const s=d.uptime;
    document.getElementById('up').textContent=Math.floor(s/3600)+'h '+Math.floor(s%3600/60)+'m '+s%60+'s';
  }catch(e){document.getElementById('up').textContent='offline';}
}
tick();setInterval(tick,5000);
</script>
</body>
</html>"""


@app.route("/")
def home():
    return render_template_string(PAGE, host=socket.gethostname(), py=platform.python_version())


@app.route("/health")
def health():
    return jsonify(status="ok", uptime=int(time.time() - START))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))