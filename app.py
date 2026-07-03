from flask import Flask
import psutil

app = Flask(__name__)

@app.route('/')
def home():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    return f"<h1>Server Status</h1><p>CPU: {cpu}%</p><p>RAM: {ram}%</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
