from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    #return f"Hello World! I am running nicely inside a container. Host: {os.uname().nodename if hasattr(os, 'uname') else 'Windows'}"
    return "🔥 CI/CD is working! and tested"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
