from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "saga-producer"})

@app.route('/status')
def status():
    return jsonify({"status": "running", "service": "saga-producer"})

if __name__ == '__main__':
    port = int(os.environ.get('SERVICE_PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=True)
