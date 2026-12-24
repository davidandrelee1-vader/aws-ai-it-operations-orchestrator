
from bedrock_client import ask_model

prompt = """
You are an IT Operations Engineer.

A production application is returning HTTP 503 errors.

Provide:
1. Possible root causes
2. Diagnostic steps
3. Recommended remediation
"""

result = ask_model(prompt)

print(result)
