from __future__ import annotations

from fastapi import UploadFile


def validate_pdf_upload(file: UploadFile) -> None:
    if not file.filename:
        raise ValueError("Dosya adı bulunamadı.")

    if not file.filename.lower().endswith(".pdf"):
        raise ValueError("Yalnızca PDF dosyaları kabul edilir.")

    content_type = (file.content_type or "").lower()
    if content_type and content_type not in ("application/pdf", "application/x-pdf"):
        raise ValueError("Geçersiz içerik türü; PDF bekleniyor.")