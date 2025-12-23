from fastapi import FastAPI, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from .pdf_reader import extract_text_from_bytes
from .quiz_generator import generate_offline_quizzes

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Serve simple HTML frontend
@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <html>
        <head>
            <title>Offline Quiz App</title>
            <style>
                body { font-family: Arial; padding: 30px; }
                h1 { color: #2c3e50; }
                input[type=file] { margin: 10px 0; }
                .quiz { margin-bottom: 20px; background: #f1f1f1; padding: 10px; border-radius: 5px; }
                .question { font-weight: bold; }
                .answer { margin-top: 5px; color: green; }
            </style>
        </head>
        <body>
            <h1>Upload PDF to generate quizzes</h1>
            <form id="uploadForm" enctype="multipart/form-data">
                <input type="file" id="pdfFile" name="pdf" accept=".pdf">
                <input type="submit" value="Upload">
            </form>
            <div id="quizzes"></div>
            
            <script>
                const form = document.getElementById('uploadForm');
                form.addEventListener('submit', async (e) => {
                    e.preventDefault();
                    const fileInput = document.getElementById('pdfFile');
                    const file = fileInput.files[0];
                    if (!file) return alert("Select a PDF file!");

                    const formData = new FormData();
                    formData.append("pdf", file);

                    const response = await fetch("/upload_pdf", {
                        method: "POST",
                        body: formData
                    });

                    const quizzes = await response.json();
                    const container = document.getElementById("quizzes");
                    container.innerHTML = "";
                    quizzes.forEach((q, i) => {
                        const div = document.createElement("div");
                        div.className = "quiz";
                        div.innerHTML = `<div class="question">${i+1}. ${q.question}</div>
                                         <div class="answer">${q.answer}</div>`;
                        container.appendChild(div);
                    });
                });
            </script>
        </body>
    </html>
    """

@app.post("/upload_pdf")
async def upload_pdf(pdf: UploadFile):
    content = await pdf.read()
    text = extract_text_from_bytes(content)
    quizzes = generate_offline_quizzes(text)
    return quizzes
