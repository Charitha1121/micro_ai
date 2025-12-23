async function uploadPDF() {
    const file = document.getElementById("pdfInput").files[0];
    if (!file) return alert("Select a PDF first");

    const formData = new FormData();
    formData.append("pdf", file);

    const response = await fetch("http://127.0.0.1:8000/upload_pdf", {
        method: "POST",
        body: formData
    });

    const quizzes = await response.json();
    renderQuizzes(quizzes);
}

function renderQuizzes(quizzes) {
    const container = document.getElementById("quizContainer");
    container.innerHTML = "";

    for (const [chunk, quiz] of Object.entries(quizzes)) {
        const div = document.createElement("div");
        div.innerHTML = `<h3>${chunk}</h3>`;
        quiz.questions.forEach((q, idx) => {
            div.innerHTML += `<p>Q${idx+1}: ${q.question}<br>Answer: ${q.answer}</p>`;
        });
        container.appendChild(div);
    }
}
