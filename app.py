from flask import Flask, render_template, request, jsonify
import json
from gtts import gTTS
import os

app = Flask(__name__)

# --------------------------
# Load District Contact Info
# --------------------------
with open("data/legal_aid_contacts.json", "r", encoding="utf-8") as f:
    legal_contacts = json.load(f)

# --------------------------
# Law Information Database
# --------------------------
laws = {
    "child": {
        "law": "Protection of Children from Sexual Offences (POCSO) Act",
        "section": "Sections 3 to 10 – Protection against sexual offences involving children",
        "year": "2012",
        "desc": "இந்த சட்டம் குழந்தைகளை பாலியல் துன்புறுத்தலிலிருந்து பாதுகாக்கிறது."
    },
    "women": {
        "law": "Protection of Women from Domestic Violence Act",
        "section": "Sections 3 to 12 – Protection and legal remedies for women",
        "year": "2005",
        "desc": "இந்த சட்டம் பெண்களை குடும்ப வன்முறையிலிருந்து பாதுகாக்கும் நோக்கத்துடன் உருவாக்கப்பட்டது."
    },
    "property": {
        "law": "Transfer of Property Act",
        "section": "Sections 5 to 53 – Sale, mortgage, lease, gift, and exchange of property",
        "year": "1882",
        "desc": "இந்த சட்டம் சொத்து பரிமாற்றம், விற்பனை, மற்றும் கொடை பற்றிய விதிகளை வகுக்கிறது."
    },
    "marriage": {
        "law": "Hindu Marriage Act",
        "section": "Sections 5 to 13 – Conditions, registration, divorce, and maintenance",
        "year": "1955",
        "desc": "இந்த சட்டம் திருமணம் மற்றும் விவாகரத்து தொடர்பான விதிகளை வகுக்கிறது."
    },
    "labour": {
        "law": "Labour Welfare Act",
        "section": "Sections 2 to 25 – Labour rights and welfare",
        "year": "1947",
        "desc": "இந்த சட்டம் தொழிலாளர்களின் நலன்கள் மற்றும் உரிமைகளை பாதுகாக்கிறது."
    }
}

# --------------------------
# Routes
# --------------------------
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_answer', methods=['POST'])
def get_answer():
    data = request.get_json()
    law_input = data.get("law", "").lower()
    district_input = data.get("district", "").title()

    # Find law info
    if law_input in laws:
        info = laws[law_input]

        # Base law info in required format
        answer = f"""
        📜 சட்டம்: {info['law']} ({info['year']})<br>
        📖 பிரிவு: {info['section']}<br>
        📅 ஆண்டு: {info['year']}<br>
        📘 விளக்கம்: {info['desc']}<br><br>
        """

        # Add district contact info
        if district_input in legal_contacts:
            c = legal_contacts[district_input]
            answer += f"""
            📍 District Legal Aid Office ({district_input})<br>
            🏛️ {c['office']}<br>
            ☎️ Phone: {c['phone']}<br>
            📞 Toll-Free: {c['toll_free']}<br>
            ✉️ Email: {c['email']}
            """
        else:
            answer += f"📍 {district_input} மாவட்டத்திற்கான சட்ட உதவி எண் இல்லை."

        # Tamil Voice output
        tamil_text = f"{info['law']} சட்டத்தின் கீழ் {district_input} மாவட்ட சட்ட உதவி அலுவலகத்தின் விவரங்கள் வழங்கப்பட்டுள்ளன."
        tts = gTTS(text=tamil_text, lang='ta')
        tts.save("static/voice.mp3")

    else:
        answer = "மன்னிக்கவும், அந்த சட்டத்திற்கான தகவல் இல்லை."

    return jsonify({"answer": answer})


if __name__ == "__main__":
    if not os.path.exists("static"):
        os.makedirs("static")
    app.run(debug=True)