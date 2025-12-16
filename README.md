# AI-Agent

**AI-Agent** is a FastAPI application that allows you to upload PDFs, extract their text, and query the content using a local AI model (Orca Mini 3B). The app runs entirely offline, ensuring that no data leaves your device.

---

## Features

- Upload PDF files and extract text using **PyPDF2**
- Build an in-memory context for querying
- Answer questions using **local Orca Mini 3B** model
- Clean HTML interface powered by **Jinja2**
- Secure data validation with **Pydantic 2.5.3**
- 100% offline; no external data transmission
- Lightweight: runs on systems with ≥8GB RAM
- Future plans: standalone GUI for easier use
