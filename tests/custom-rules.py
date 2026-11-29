# Rule tests: run with
#   semgrep --test --config .semgrep/custom-rules.yml tests/
import ast
import hashlib
import subprocess

user_input = "example"

# ruleid: python-subprocess-shell-true
subprocess.run("ls " + user_input, shell=True)

# ok: python-subprocess-shell-true
subprocess.run(["ls", user_input], check=True)

# ruleid: python-weak-hash-md5
hashlib.md5(user_input.encode()).hexdigest()

# ok: python-weak-hash-md5
hashlib.sha256(user_input.encode()).hexdigest()

# ruleid: python-eval-call
eval(user_input)

# ok: python-eval-call
ast.literal_eval("[1, 2, 3]")
