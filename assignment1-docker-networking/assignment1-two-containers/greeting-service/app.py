from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/greet', methods=['POST'])
def greet():
    """Receive a name and return a greeting message"""
    try:
        data = request.get_json()
        name = data.get('name', '')
        
        if not name:
            return jsonify({'error': 'Name is required'}), 400
        
        # Create greeting message
        greeting = f"Hello, {name}! 👋"
        
        print(f"[Greeting Service] Received name: {name}")
        print(f"[Greeting Service] Sending greeting: {greeting}")
        
        return jsonify({
            'greeting': greeting,
            'name': name,
            'service': 'greeting-service'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'greeting-service'})

if __name__ == '__main__':
    print("[Greeting Service] Starting on port 5001...")
    app.run(host='0.0.0.0', port=5001, debug=True)
