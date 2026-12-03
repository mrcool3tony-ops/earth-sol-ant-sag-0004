from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# Valid demo access keys para sa paid tier (puwedeng ikonekta sa PayMongo/GCash webhook)
VALID_KEYS = {"ANTIPOLO-PRO-2026", "SOL-HEALTH-VIP"}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>EARTH-SOL-ANT-SAG-0004 | Edge Healthcare AI</title>
    <style>
        body { font-family: Arial, sans-serif; background: #0d1117; color: #c9d1d9; margin: 0; padding: 20px; }
        .container { max-width: 720px; margin: auto; background: #161b22; padding: 24px; border-radius: 10px; border: 1px solid #30363d; }
        h1 { color: #58a6ff; margin-bottom: 5px; }
        .badge { background: #238636; color: #fff; padding: 4px 10px; border-radius: 12px; font-size: 12px; }
        .card { background: #0d1117; border: 1px solid #30363d; padding: 15px; border-radius: 8px; margin-top: 15px; }
        input, textarea, select, button { width: 100%; padding: 10px; margin-top: 8px; border-radius: 6px; border: 1px solid #30363d; background: #0d1117; color: #fff; box-sizing: border-box; }
        button { background: #238636; font-weight: bold; cursor: pointer; border: none; }
        button:hover { background: #2ea043; }
        .pro-btn { background: #1f6feb; }
        .disclaimer { font-size: 12px; color: #8b949e; margin-top: 15px; border-top: 1px solid #30363d; padding-top: 10px; }
        #output { margin-top: 15px; padding: 12px; background: #1c2128; border-left: 4px solid #58a6ff; display: none; }
    </style>
</head>
<body>
<div class="container">
    <span class="badge">LIVE • TERMUX & DESKTOP READY</span>
    <h1>EARTH-SOL-ANT-SAG-0004</h1>
    <p>Lightweight Edge Healthcare & Community Triage Assistant by <strong>Antonio Sagansay (Antipolo City)</strong></p>

    <div class="card">
        <h3>1. Select Plan / Access Tier</h3>
        <select id="tier">
            <option value="free">Free Community Triage (Basic Symptom Guide)</option>
            <option value="pro">Pro Clinic / Family Plan (₱199/mo - Full AI Wellness & Priority Logs)</option>
        </select>
        <input type="text" id="license_key" placeholder="Enter Pro License Key (Demo Key: ANTIPOLO-PRO-2026)">
        <button class="pro-btn" onclick="alert('GCash / Maya Payment Gateway Ready! For demo testing, use key: ANTIPOLO-PRO-2026')">Subscribe via GCash / Maya (₱199/mo)</button>
    </div>

    <div class="card">
        <h3>2. Health Symptom & Vitals Check</h3>
        <textarea id="symptoms" rows="3" placeholder="Halimbawa: lagnat 38.5C, ubo, pananakit ng ulo..."></textarea>
        <button onclick="analyzeHealth()">Run Edge Health Triage</button>
        <div id="output"></div>
    </div>

    <div class="disclaimer">
        <strong>Medical Disclaimer:</strong> Ang sistemang ito ay nagbibigay lamang ng pangkalahatang impormasyon at paunang gabay (triage). Hindi ito kapalit ng propesyonal na medikal na pagsusuri. Kung may emergency, pumunta agad sa pinakamalapit na ospital o tumawag sa emergency services.
    </div>
</div>

<script>
async function analyzeHealth() {
    const symptoms = document.getElementById('symptoms').value;
    const tier = document.getElementById('tier').value;
    const key = document.getElementById('license_key').value;
    const out = document.getElementById('output');

    const res = await fetch('/api/triage', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ symptoms, tier, key })
    });
    const data = await res.json();
    out.style.display = 'block';
    out.innerHTML = data.message;
}
</script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/triage', methods=['POST'])
def triage():
    data = request.json or {}
    symptoms = data.get('symptoms', '').lower()
    tier = data.get('tier', 'free')
    key = data.get('key', '').strip()

    if not symptoms:
        return jsonify({"message": "Pakilagay ang nararamdaman o sintomas para masuri."})

    is_pro = (tier == 'pro' and key in VALID_KEYS)
    if tier == 'pro' and not is_pro:
        return jsonify({"message": "<strong>Invalid License Key:</strong> Mag-subscribe sa Pro Plan (₱199/mo) o gamitin ang Free Tier."})

    # Lightweight rule-based edge engine (zero heavy GPU needed for Termux)
    advice = "Uminom ng sapat na tubig, magpahinga, at obserbahan ang temperatura."
    urgency = "LOW / ROUTINE"

    if any(w in symptoms for w in ["hirap huminga", "dibdib", "chest pain", "nahimatay", "dugo"]):
        urgency = "HIGH / EMERGENCY"
        advice = "<strong>AGARANG AKSYON:</strong> Pumunta agad sa pinakamalapit na Emergency Room o tumawag sa emergency services."
    elif any(w in symptoms for w in ["lagnat", "fever", "ubo", "trangkaso"]):
        urgency = "MODERATE"
        advice = "I-monitor ang lagnat kada 4 na oras. Kumonsulta sa Barangay Health Center o doktor kung tumagal nang higit sa 2 araw."

    response = f"<strong>Triage Level:</strong> {urgency}<br><strong>Gabay:</strong> {advice}"
    if is_pro:
        response += "<br><br><strong>[PRO TIER UNLOCKED]</strong><br>• Vitals Tracking Log: Enabled<br>• Telemedicine Referral Note: Ready for Antipolo City Health Office / Partner Clinic."

    return jsonify({"message": response})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
