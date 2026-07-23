from flask import Flask, request, jsonify, render_template_string
import urllib.request
import urllib.parse
import json

app = Flask(__name__)

HTML_LAYOUT = """
<!DOCTYPE html>
<html>
<head>
    <title>Pronounce App</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: Arial, sans-serif; text-align: center; padding: 30px 15px; background: #eef2f5; }
        .card { background: white; padding: 25px; border-radius: 20px; box-shadow: 0 10px 20px rgba(0,0,0,0.1); max-width: 400px; margin: auto; }
        h2 { color: #333; margin-bottom: 20px; }
        input { padding: 14px; width: 85%; font-size: 16px; border: 2px solid #ddd; border-radius: 10px; margin-bottom: 15px; outline: none; }
        input:focus { border-color: #007bff; }
        button { padding: 14px 25px; font-size: 16px; background: #007bff; color: white; border: none; border-radius: 10px; cursor: pointer; font-weight: bold; width: 93%; }
        #result { margin-top: 25px; font-size: 26px; font-weight: bold; color: #28a745; min-height: 35px; }
    </style>
</head>
<body>
    <div class="card">
        <h2>🔤 Pronunciation App</h2>
        <input type="text" id="wordInput" placeholder="Koyi bhi English word likho...">
        <br>
        <button onclick="getPronunciation()">Check Hindi Pronunciation</button>
        <div id="result"></div>
    </div>

    <script>
        async function getPronunciation() {
            let text = document.getElementById('wordInput').value;
            if(!text) return;
            document.getElementById('result').innerText = "Loading...";
            let response = await fetch('/pronounce', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text: text })
            });
            let data = await response.json();
            document.getElementById('result').innerText = data.hindi_pronunciation;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_LAYOUT)

@app.route('/pronounce', methods=['POST'])
def get_pronunciation():
    data = request.get_json()
    english_text = data.get('text', '').strip()
    try:
        url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=hi&dt=t&q=" + urllib.parse.quote(english_text)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        result = json.loads(response.read().decode('utf-8'))
        hindi_pronunciation = result[0][0][0]
    except Exception as e:
        hindi_pronunciation = "Check Internet Connection"
        
    return jsonify({"hindi_pronunciation": hindi_pronunciation})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
