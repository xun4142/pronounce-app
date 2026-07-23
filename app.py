from flask import Flask, render_template_string

app = Flask(__name__)

HTML_LAYOUT = """
<!DOCTYPE html>
<html>
<head>
    <title>Pronounce & Meaning App</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    
    <!-- Home Screen & Browser App Icon Settings -->
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%230f172a'/><text y='.9em' font-size='70' x='15'>🔤</text></svg>">
    <link rel="apple-touch-icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%230f172a'/><text y='.9em' font-size='70' x='15'>🔤</text></svg>">

    <link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet">
    <style>
        body { 
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; 
            text-align: center; 
            padding: 30px 15px; 
            /* Peaceful Dark Night Sky Gradient */
            background: #020208;
            background-image: 
                radial-gradient(2px 2px at 20px 30px, #ffffff, rgba(0,0,0,0)),
                radial-gradient(2px 2px at 40px 70px, rgba(255,255,255,0.8), rgba(0,0,0,0)),
                radial-gradient(1px 1px at 90px 40px, #ffffff, rgba(0,0,0,0)),
                radial-gradient(2px 2px at 160px 120px, rgba(255,255,255,0.9), rgba(0,0,0,0)),
                radial-gradient(1.5px 1.5px at 230px 190px, #ffffff, rgba(0,0,0,0)),
                radial-gradient(2px 2px at 300px 60px, rgba(255,255,255,0.7), rgba(0,0,0,0)),
                radial-gradient(at 50% 0%, rgba(15, 23, 42, 0.8) 0px, transparent 75%),
                radial-gradient(at 50% 100%, rgba(2, 6, 23, 1) 0px, transparent 100%);
            background-repeat: repeat;
            background-size: 350px 350px, 350px 350px, 350px 350px, 350px 350px, 350px 350px, 350px 350px, 100% 100%, 100% 100%;
            background-attachment: fixed;
            color: #e0e6ed;
            min-height: 100vh;
            margin: 0;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            box-sizing: border-box;
        }
        .header-tag {
            font-size: 14px;
            color: #38bdf8;
            letter-spacing: 2px;
            text-transform: uppercase;
            margin-bottom: 25px;
            font-weight: 600;
            text-shadow: 0 0 12px rgba(56, 189, 248, 0.4);
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }
        .designer-name {
            font-family: 'Great Vibes', cursive;
            text-transform: none;
            font-size: 28px;
            color: #ffd700;
            text-shadow: 0 0 10px rgba(255, 215, 0, 0.6);
            margin-left: 4px;
            font-weight: normal;
        }
        .card { 
            background: rgba(10, 15, 26, 0.85); 
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            padding: 35px 25px; 
            border-radius: 24px; 
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.9), 0 0 1px rgba(255, 255, 255, 0.1); 
            width: 100%;
            max-width: 380px; 
            border: 1px solid rgba(56, 189, 248, 0.15);
            box-sizing: border-box;
        }
        h2 { 
            color: #ffffff; 
            font-size: 22px;
            font-weight: 700;
            margin-top: 0;
            margin-bottom: 25px; 
            letter-spacing: 0.5px;
        }
        input { 
            padding: 16px; 
            width: 100%; 
            font-size: 18px; 
            background-color: rgba(5, 8, 15, 0.95);
            color: #ffd700;
            border: 1px solid rgba(255, 255, 255, 0.15); 
            border-radius: 12px; 
            margin-bottom: 20px; 
            outline: none; 
            text-align: center;
            font-weight: 600;
            box-sizing: border-box;
            transition: all 0.3s ease;
        }
        input::placeholder {
            color: #64748b;
            font-weight: 400;
        }
        input:focus { 
            border-color: #38bdf8; 
            box-shadow: 0 0 15px rgba(56, 189, 248, 0.25);
        }
        button { 
            padding: 16px 25px; 
            font-size: 15px; 
            background: linear-gradient(135deg, #0284c7, #2563eb, #1d4ed8); 
            color: #ffffff; 
            border: none; 
            border-radius: 12px; 
            cursor: pointer; 
            font-weight: 700; 
            width: 100%; 
            letter-spacing: 0.5px;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            box-shadow: 0 6px 20px rgba(37, 99, 235, 0.35);
        }
        button:active {
            transform: scale(0.98);
        }
        .result-box { 
            margin-top: 25px; 
            text-align: left;
            background: rgba(6, 10, 20, 0.9);
            padding: 20px;
            border-radius: 14px;
            border: 1px solid rgba(255, 255, 255, 0.08);
        }
        .label {
            font-size: 11px;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            margin-bottom: 6px;
            font-weight: 600;
        }
        .value {
            font-size: 20px; 
            font-weight: 700; 
            margin-bottom: 16px;
            word-wrap: break-word;
            line-height: 1.4;
        }
    </style>
</head>
<body>
    <div class="header-tag">
        🌾 CREATE BY <span class="designer-name">Hari Rao</span> 🌾
    </div>
    <div class="card">
        <h2>🔤 Pronounce & Meaning</h2>
        <input type="text" id="wordInput" placeholder="Koyi bhi English word likho...">
        <br>
        <button onclick="getData()">Check Details</button>
        
        <div id="outputContainer" style="display:none;">
            <div class="result-box">
                <div class="label">Pronunciation / उच्चारण (हिंदी):</div>
                <div class="value" id="pronounceResult" style="color: #38bdf8;"></div>
                
                <div class="label">Hindi Meaning / अर्थ:</div>
                <div class="value" id="meaningResult" style="color: #f8fafc; margin-bottom: 0;"></div>
            </div>
        </div>
    </div>

    <script>
        async function getData() {
            let text = document.getElementById('wordInput').value.trim();
            if(!text) return;
            
            let container = document.getElementById('outputContainer');
            container.style.display = "block";
            document.getElementById('pronounceResult').innerText = "Loading...";
            document.getElementById('meaningResult').innerText = "Loading...";
            
            try {
                let resMeaning = await fetch(`https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=hi&dt=t&q=${encodeURIComponent(text)}`);
                let dataMeaning = await resMeaning.json();
                let meaningText = dataMeaning[0][0][0];

                let resPronounce = await fetch(`https://inputtools.google.com/request?text=${encodeURIComponent(text)}&itc=hi-t-i0-und&num=1`);
                let dataPronounce = await resPronounce.json();
                
                let pronounceText = text;
                if (dataPronounce[0] === 'SUCCESS' && dataPronounce[1][0][1].length > 0) {
                    pronounceText = dataPronounce[1][0][1][0];
                } else {
                    pronounceText = meaningText;
                }

                document.getElementById('pronounceResult').innerText = pronounceText;
                document.getElementById('meaningResult').innerText = meaningText;
            } catch (err) {
                document.getElementById('pronounceResult').innerText = "Error Aaya";
                document.getElementById('meaningResult').innerText = "Internet Check Karein";
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_LAYOUT)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
