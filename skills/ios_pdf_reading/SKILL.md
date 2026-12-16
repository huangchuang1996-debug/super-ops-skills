---
name: ios_pdf_reading
description: 读 iOS Safari/快捷指令生成的 PDF 时用：本机 poppler 会静默丢字，改用 PyMuPDF 提取和渲染。不要凭 poppler 结果判定 PDF 损坏或纯图片。
---

# Read iOS-Generated PDFs

Read PDFs produced by iOS Safari or Shortcuts with PyMuPDF, not poppler (learned 2026-11-07).

- iOS Safari/Shortcuts PDFs use non-embedded CID fonts (Adobe-Japan1). This VM's poppler — `pdftotext`, `pdftoppm`, and the built-in PDF converter — lacks the CMap/language pack and silently drops Japanese glyphs in both text extraction and rendering.

- Extract text and render pages with PyMuPDF instead: create a venv (`python3 -m venv`) and `pip install pymupdf`. Text and rendering come through complete. The venv is ephemeral; recreate it as needed.

- Never conclude an iOS PDF is broken or image-only from a poppler result.
