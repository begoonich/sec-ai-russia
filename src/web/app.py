from flask import Flask, request, render_template, send_file
import os
from src.ai_engine.doc_analyzer import analyze_document
from src.utils.report_exporter import export_compliance_report

app = Flask(__name__)
UPLOAD_FOLDER = 'data/user_uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "Нет файла", 400
    file = request.files['file']
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)
    result = analyze_document(path)
    report = export_compliance_report(result)
    return send_file(report, as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
