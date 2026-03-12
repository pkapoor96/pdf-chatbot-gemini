# PDF Chatbot with Gemini

A simple Streamlit app that lets users upload a PDF and ask questions about its contents using the Gemini API.

## Features

- Upload a PDF file through the sidebar
- Extract text from the PDF using `pdfplumber`
- Ask questions about the uploaded document
- Uses Gemini to answer based only on PDF content
- Shows a fallback message if the answer is not found in the PDF

## Tech Stack

- Python
- Streamlit
- pdfplumber
- python-dotenv
- Google GenAI SDK

## Project Structure

```bash
.
├── app.py
├── .env
├── requirements.txt
└── README.md

```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/pdf-chatbot-gemini.git
cd pdf-chatbot-gemini
```

### Create a Virtual Environment

```bash
python -m venv venv

Mac/Linux:
source venv/bin/activate

Windows:
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Environment Variables

```bash
GEMINI_API_KEY=your_api_key_here
```

---

## ⚙️ Running the Application

```bash
streamlit run chatbot.py
```

Then open the local URL displayed in your terminal (usually):
http://localhost:8501