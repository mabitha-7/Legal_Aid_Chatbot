# ⚖️ Legal Aid Chatbot

## 📌 Project Overview

The **Legal Aid Chatbot** is a web-based application designed to provide users with basic legal information and connect them with district-level legal aid services.

This chatbot simplifies access to legal knowledge by offering category-based law details and localized legal support, along with Tamil voice assistance for better accessibility.

---

## 🎯 Objectives

* To provide easy access to basic legal information
* To help users identify relevant laws based on their needs
* To connect users with nearby legal aid centers
* To support regional users through Tamil voice output
* To build a simple and user-friendly legal assistance system

---

## 🧠 Features

* ⚖️ Category-based legal information (e.g., women, child, property)
* 🏛️ District-wise legal aid contact details
* 🔊 Tamil Text-to-Speech (TTS) support
* 💬 Simple chatbot-like interaction
* 📁 JSON-based structured legal data
* ⚡ Fast response using Flask backend

---

## 🛠️ Technologies Used

* **Frontend:** HTML, CSS
* **Backend:** Python (Flask)
* **Database:** JSON files

### Libraries

* Flask
* gTTS (Google Text-to-Speech)

---

## 📂 Project Structure

```
Legal_Aid_Chatbot/
│
├── data/                      # Dataset files
├── static/                    # CSS, JS, audio files
├── templates/                 # HTML templates
│
├── app.py                     # Main Flask application
├── laws.json                  # Legal information data
├── district_contacts.json     # District-wise contacts
├── legal_aid_centers.json     # Legal aid center details
├── convert_to_json.py         # Data conversion script
├── voice.mp3                  # Generated audio file
│
└── README.md
```

---

## ⚙️ How It Works

1. User selects or enters:

   * Legal category (e.g., women, child, property)
   * District name

2. The request is sent to the Flask backend

3. The system processes:

   * Retrieves law details from dataset
   * Fetches district-specific legal aid contacts

4. The chatbot responds with:

   * Law name, section, and description
   * Legal aid center contact details
   * Tamil voice output using TTS

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/mabitha-7/Legal_Aid_Chatbot.git
cd Legal_Aid_Chatbot
```

### 2️⃣ Install Dependencies

```bash
pip install flask gtts
```

### 3️⃣ Run the Application

```bash
python app.py
```

### 4️⃣ Open in Browser

```
http://127.0.0.1:5000/
```

---

## 💡 Example Inputs

* "women law"
* "child protection"
* "property dispute"
* "Chennai legal aid"

---

## 📊 Output

* 📖 Legal information (law name, section, description)
* 🏛️ Legal aid contact details (district-wise)
* 🔊 Tamil voice response

---

## ⚠️ Limitations

* Limited to predefined legal dataset
* No advanced NLP or AI-based understanding
* Requires internet for Text-to-Speech
* Static data (not dynamically updated)

---

## 🔮 Future Enhancements

* 🤖 AI-based chatbot with NLP
* 🌐 Multi-language support
* 🎤 Voice input (Speech-to-Text)
* 📱 Mobile-friendly or app version
* ☁️ Deployment on cloud platforms

---

## 👩‍💻 Author

**Mabitha M**
B.Tech Artificial Intelligence and Machine Learning

---

## 📜 License

This project is for educational purposes only.
