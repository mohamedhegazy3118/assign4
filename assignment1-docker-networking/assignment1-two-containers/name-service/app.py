from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

# Get greeting service URL from environment variable or use default
GREETING_SERVICE_URL = os.environ.get('GREETING_SERVICE_URL', 'http://greeting-service:5001')

@app.route('/')
def index():
    """Render the main page with name input form"""
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit_name():
    """Receive name from client and send to greeting service"""
    try:
        data = request.get_json()
        name = data.get('name', '')
        
        if not name:
            return jsonify({'error': 'Name is required'}), 400
        
        # Send request to greeting service
        response = requests.post(
            f'{GREETING_SERVICE_URL}/greet',
            json={'name': name},
            timeout=10
        )
        
        if response.status_code == 200:
            return jsonify(response.json())
        else:
            return jsonify({'error': 'Greeting service error'}), 500
            
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Could not connect to greeting service: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
