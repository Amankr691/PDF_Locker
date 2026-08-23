#!/usr/bin/env python
# coding: utf-8

# In[3]:


import os

# templates folder banana
os.makedirs('templates', exist_ok=True)

html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LuxePDF | Professional PDF Tools</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <style>
        body { font-family: 'Poppins', sans-serif; background-color: #020617; color: #f8fafc; }
        .glass { background: rgba(30, 41, 59, 0.7); backdrop-filter: blur(12px); border: 1px solid rgba(255,255,255,0.1); }
        .hero-gradient { background: radial-gradient(circle at top right, #1e3a8a 0%, #020617 50%); }
        .loader {
            border: 4px solid #1e293b; border-top: 4px solid #3b82f6;
            border-radius: 50%; width: 40px; height: 40px; animation: spin 1s linear infinite;
        }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        .drop-zone.active { border-color: #3b82f6; background: rgba(59, 130, 246, 0.1); transform: scale(1.02); }
        .transition-all { transition: all 0.3s ease; }
    </style>
</head>
<body class="hero-gradient min-h-screen">

    <nav class="glass sticky top-0 z-50 px-8 py-4 flex justify-between items-center">
        <div class="text-2xl font-bold tracking-tighter text-blue-500">Luxe<span class="text-white">PDF</span></div>
        <div class="hidden md:flex gap-8 text-sm font-medium">
            <a href="/" class="hover:text-blue-400 transition-all">Home</a>
            <a href="#" class="hover:text-blue-400 transition-all">About</a>
            <a href="#" class="hover:text-blue-400 transition-all">JPG to PDF</a>
            <a href="#" class="hover:text-blue-400 transition-all">PNG to PDF</a>
            <a href="/lock-page" class="text-blue-500 font-bold border-b-2 border-blue-500">Lock PDF</a>
            <a href="#" class="hover:text-blue-400 transition-all">Merge</a>
        </div>
        <button class="bg-blue-600 px-5 py-2 rounded-full text-sm font-bold hover:bg-blue-700 transition-all">Login</button>
    </nav>

    {% if page == "home" %}
    <main class="container mx-auto px-6 py-20 flex flex-col md:flex-row items-center justify-between">
        <div class="md:w-1/2">
            <h1 class="text-6xl font-bold leading-tight mb-6">Securing Documents <br><span class="text-blue-500">Redefined.</span></h1>
            <p class="text-gray-400 text-lg mb-8">Professional-grade PDF tools with military-grade encryption. No data storage, no tracking—just pure performance in your browser.</p>
            <div class="flex gap-4">
                <a href="/lock-page" class="bg-blue-600 px-8 py-4 rounded-xl font-bold hover:scale-105 transition-all">Start Locking Now</a>
                <button class="border border-blue-500 px-8 py-4 rounded-xl font-bold text-blue-500 hover:bg-blue-500 hover:text-white transition-all">View All Tools</button>
            </div>
        </div>
        <div class="md:w-1/2 mt-12 md:mt-0 flex justify-center">
            <img src="https://cdni.iconscout.com/illustration/premium/thumb/file-security-illustration-download-in-svg-png-gif-file-formats--safety-folder-data-protection-lock-cyber-pack-network-illustrations-5347209.png" class="relative z-10 w-full max-w-md" style="animation: bounce 3s infinite ease-in-out">
        </div>
    </main>

    {% elif page == "lock" %}
    <section class="container mx-auto px-6 py-12 flex flex-col items-center">
        <div class="text-center mb-10">
            <h2 class="text-4xl font-bold mb-4">🔒 Lock Your PDF</h2>
            <p class="text-gray-400">Set a secure password for your sensitive documents instantly.</p>
        </div>

        <div class="glass w-full max-w-2xl p-10 rounded-3xl shadow-2xl relative overflow-hidden">
            <div id="loadingOverlay" class="absolute inset-0 bg-slate-900/90 z-20 hidden flex-col items-center justify-center">
                <div class="loader mb-4"></div>
                <p class="text-blue-400 font-bold animate-pulse">Encrypting your file...</p>
            </div>

            <form id="lockForm">
                <div id="dropZone" class="drop-zone border-2 border-dashed border-slate-700 p-12 rounded-2xl text-center cursor-pointer transition-all hover:border-blue-500 mb-8">
                    <i class="fa-solid fa-file-shield text-5xl text-blue-500 mb-4"></i>
                    <p class="text-lg font-medium" id="fileNameDisplay">Drag & Drop PDF or <span class="text-blue-500">Browse</span></p>
                    <input type="file" id="fileInput" class="hidden" accept=".pdf">
                </div>

                <div id="passwordSection" class="hidden">
                    <label class="block text-sm font-bold mb-2 text-gray-400">CHOOSE PASSWORD</label>
                    <input type="password" id="passwordInput" placeholder="Minimum 4 characters..." class="w-full bg-slate-800 border border-slate-700 p-4 rounded-xl focus:outline-none focus:border-blue-500 mb-6 transition-all text-white">

                    <div class="flex gap-4">
                        <button type="submit" id="submitBtn" class="flex-1 bg-blue-600 py-4 rounded-xl font-bold hover:bg-blue-700 transition-all shadow-lg shadow-blue-500/20">SUBMIT</button>
                        <button type="button" id="downloadBtn" disabled class="flex-1 bg-emerald-600 py-4 rounded-xl font-bold opacity-50 cursor-not-allowed transition-all">DOWNLOAD</button>
                    </div>
                </div>
            </form>
        </div>
    </section>

    <div id="successModal" class="fixed inset-0 bg-black/80 z-[100] hidden items-center justify-center p-4">
        <div class="bg-slate-800 p-8 rounded-3xl border border-emerald-500 text-center max-w-sm w-full shadow-2xl">
            <div class="w-20 h-20 bg-emerald-500/20 rounded-full flex items-center justify-center mx-auto mb-6">
                <i class="fa-solid fa-check text-4xl text-emerald-500"></i>
            </div>
            <h3 class="text-2xl font-bold mb-2 text-white">Encryption Complete!</h3>
            <p class="text-gray-400 mb-6">Your PDF is now locked. Click download to save.</p>
            <button onclick="closeModal()" class="w-full bg-emerald-600 py-3 rounded-xl font-bold hover:bg-emerald-700 transition-all">OK, Got it</button>
        </div>
    </div>
    {% endif %}

    <script>
        const fileInput = document.getElementById('fileInput');
        const dropZone = document.getElementById('dropZone');
        const fileNameDisplay = document.getElementById('fileNameDisplay');
        const passwordSection = document.getElementById('passwordSection');
        const lockForm = document.getElementById('lockForm');
        const submitBtn = document.getElementById('submitBtn');
        const downloadBtn = document.getElementById('downloadBtn');
        const loadingOverlay = document.getElementById('loadingOverlay');
        const successModal = document.getElementById('successModal');

        let lockedBlobUrl = null;

        if(dropZone) {
            dropZone.onclick = () => fileInput.click();
            fileInput.onchange = (e) => { if(e.target.files.length > 0) handleFile(e.target.files[0]); };
            dropZone.ondragover = (e) => { e.preventDefault(); dropZone.classList.add('active'); };
            dropZone.ondragleave = () => dropZone.classList.remove('active');
            dropZone.ondrop = (e) => {
                e.preventDefault(); dropZone.classList.remove('active');
                if(e.dataTransfer.files.length > 0) { fileInput.files = e.dataTransfer.files; handleFile(e.dataTransfer.files[0]); }
            };
        }

        function handleFile(file) {
            fileNameDisplay.innerHTML = `<span class="text-emerald-500 font-bold">Selected: ${file.name}</span>`;
            passwordSection.classList.remove('hidden');
        }

        if(lockForm) {
            lockForm.onsubmit = async (e) => {
                e.preventDefault();
                const file = fileInput.files[0];
                const password = document.getElementById('passwordInput').value;
                if(!password) { alert("Please enter a password!"); return; }

                loadingOverlay.classList.remove('hidden');
                loadingOverlay.classList.add('flex');

                const formData = new FormData();
                formData.append('pdf_file', file);
                formData.append('password', password);

                try {
                    const response = await fetch('/process-lock', { method: 'POST', body: formData });
                    const blob = await response.blob();
                    lockedBlobUrl = window.URL.createObjectURL(blob);

                    setTimeout(() => {
                        loadingOverlay.classList.add('hidden');
                        successModal.classList.remove('hidden');
                        successModal.classList.add('flex');
                        downloadBtn.disabled = false;
                        downloadBtn.classList.remove('opacity-50', 'cursor-not-allowed');
                    }, 1500); 
                } catch (err) {
                    alert("Error processing PDF");
                    loadingOverlay.classList.add('hidden');
                }
            };

            downloadBtn.onclick = () => {
                const file = fileInput.files[0];
                // Original naam se .pdf hata kar _Locked.pdf jodne ke liye
                const originalName = file.name.substring(0, file.name.lastIndexOf('.'));

                const a = document.createElement('a');
                a.href = lockedBlobUrl;
                a.download = `${originalName}_Locked.pdf`; // Ab ye dynamic naam lega
                document.body.appendChild(a);
                a.click();
                setTimeout(() => location.reload(), 2000);
            };
        }
        function closeModal() { successModal.classList.add('hidden'); }
    </script>
</body>
</html>
"""

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

print("✅ templates/index.html successfully ban gayi hai!")


# In[1]:


import io
import nest_asyncio
from flask import Flask, render_template, request, send_file
from pypdf import PdfReader, PdfWriter

# Jupyter kernel ko allow karne ke liye loop patch
nest_asyncio.apply()

app = Flask(__name__)

@app.route('/')
def index():
    # Home page render karega
    return render_template('index.html', page="home")

@app.route('/lock-page')
def lock_page():
    # Tool section dikhayega
    return render_template('index.html', page="lock")

@app.route('/process-lock', methods=['POST'])
def process_lock():
    file = request.files.get('pdf_file')
    password = request.form.get('password')

    if not file or not password:
        return "Missing file or password", 400

    try:
        # RAM me process karna (0 Disk write policy)
        pdf_reader = PdfReader(io.BytesIO(file.read()))
        pdf_writer = PdfWriter()

        for page in pdf_reader.pages:
            pdf_writer.add_page(page)

        pdf_writer.encrypt(password)

        result_pdf = io.BytesIO()
        pdf_writer.write(result_pdf)
        result_pdf.seek(0)

        # File name se .pdf hata kar _Locked.pdf lagane ke liye
        original_name = file.filename.rsplit('.', 1)[0] 

        return send_file(
            result_pdf,
            as_attachment=True,
            download_name=f"{original_name}_Locked.pdf", # Ab ye 'filename_Locked.pdf' karega
            mimetype="application/pdf"
        )
    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    # Jupyter me reloader ko hamesha False rakhna chahiye
    print("🚀 LuxePDF Live Ho Raha Hai...")
    app.run(port=5000, debug=False, use_reloader=False)


# In[ ]:




