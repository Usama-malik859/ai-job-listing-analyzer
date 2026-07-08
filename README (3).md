# 📄 AI Job Listing Analyzer

A Streamlit app that lets you upload a job listing (PDF, DOCX, or TXT) and uses a **locally running Ollama model** to:
- Generate a structured summary (title, responsibilities, required skills, salary, location)
- Answer your questions about the listing in a simple chat interface

---

## 🚀 Features
- Upload PDF, DOCX, or TXT job listings
- Automatic text extraction
- AI-generated structured summary
- Ask-a-question chat interface, grounded in the uploaded document
- Runs 100% locally — no external API keys needed (uses Ollama)

---

## 🛠️ Requirements
- Python 3.9+
- [Ollama](https://ollama.com/download) installed and running locally
- A pulled Ollama model (default used here: `llama3`)

---

## ⚙️ Installation

```bash
# 1. Clone this repository
git clone https://github.com/Usama-malik859/YOUR-REPO-NAME.git
cd YOUR-REPO-NAME

# 2. Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Pull the Ollama model
ollama pull llama3

# 5. Run the app
streamlit run document_analyzer.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## 🎬 Demo

> Add your own screenshots/GIF here after running the app locally.

1. **Upload a job listing**
   ![Upload screenshot](demo/upload_screenshot.png)

2. **Generate a summary**
   ![Summary screenshot](demo/summary_screenshot.png)

3. **Ask questions about the listing**
   ![Q&A screenshot](demo/qa_screenshot.png)

### Sample interaction
```
Q: Is this job remote?
A: Yes, the listing specifies this is a fully remote position.

Q: What's the minimum required experience?
A: The listing requires at least 2 years of experience in a similar role.
```

*(Tip: create a `demo/` folder in your repo and drop your screenshots there with the filenames above — GitHub will render them automatically.)*

---

## 📂 Project Structure
```
.
├── document_analyzer.py   # Main Streamlit app
├── requirements.txt       # Python dependencies
├── README.md               # Project documentation
└── demo/                  # Screenshots for the demo section (add your own)
```

---

## 📝 Notes
- The model name (`llama3`) can be changed in `document_analyzer.py` by editing the `MODEL_NAME` variable to any model you've pulled via Ollama (e.g. `mistral`, `phi3`).
- All processing happens locally — your document never leaves your machine.
