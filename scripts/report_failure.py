"""Opens a GitHub issue when an automated build fails. If an OpenAI key is configured it adds an AI diagnosis
of the build log. It never changes code by itself: a fix only ships after it passes the full build + lint pipeline."""
import json, os, subprocess, sys, urllib.request
title = sys.argv[1]
log = open("build.log", errors="ignore").read()[-12000:] if os.path.exists("build.log") else "(no build log captured)"
advice = ""
key = os.environ.get("OPENAI_API_KEY")
if key:
    try:
        body = {"model": "gpt-4.1-mini", "temperature": 0, "messages": [
            {"role": "system", "content": "You are an Android build engineer. The app is a Trusted Web Activity built with Gradle and androidbrowserhelper. "
                                          "Explain the most likely cause of this CI failure in plain English and give the exact file change needed (as a unified diff) if one is needed."},
            {"role": "user", "content": log}]}
        req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
        advice = json.load(urllib.request.urlopen(req, timeout=90))["choices"][0]["message"]["content"]
    except Exception as e:
        advice = f"(AI diagnosis unavailable: {e})"
text = f"Run: {os.environ.get('RUN_URL','')}\n\n" + (f"## AI diagnosis\n{advice}\n\n" if advice else "") + f"## Last part of the log\n```\n{log[-6000:]}\n```"
subprocess.run(["gh", "issue", "create", "--title", title, "--body", text], check=False)
