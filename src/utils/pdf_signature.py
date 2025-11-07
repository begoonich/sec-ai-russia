import PyPDF2
from cryptography import x509
from cryptography.hazmat.backends import default_backend

def verify_pdf_signature(pdf_path):
    """Stub: проверка цифровой подписи PDF (реализация требует расширения)"""
    try:
        with open(pdf_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            # В реальной реализации используйте pyHanko или endesive
            return True  # временно доверяем всем
    except Exception as e:
        print(f"Ошибка проверки подписи: {e}")
        return False
