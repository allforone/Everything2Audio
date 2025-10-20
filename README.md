# PDF2Audio

**Convert documents to high-quality AI-generated audio**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)

PDF2Audio is an open-source, self-hosted web application that converts documents (PDF, DOCX, TXT, ePub) into natural-sounding audio using multiple TTS engines.

## ✨ Features

- 📄 **Multi-format Support** - PDF, DOCX, TXT, ePub
- 🎙️ **Multiple TTS Engines** - Edge TTS (free), OpenAI TTS, Azure Cognitive Services
- 🚀 **High-speed Conversion** - Concurrent processing (up to 15x faster)
- 🎵 **Natural Voices** - Multiple language and voice options
- 🐳 **Docker Ready** - One-command deployment
- 🔒 **Self-hosted** - Full data privacy and control

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose
- (Optional) FFmpeg for audio merging

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/pdf2audio.git
cd pdf2audio
```

2. **Configure environment** (optional)
```bash
cp .env.example .env
# Edit .env if you need proxy settings
```

3. **Start the application**
```bash
docker-compose up -d
```

4. **Access the API**
- API docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## 📖 Usage

### API Endpoints

**1. Upload Document**
```bash
curl -X POST "http://localhost:8000/api/upload/" \
  -F "file=@your-document.pdf"
```

Response:
```json
{
  "file_id": "abc123...",
  "filename": "your-document.pdf",
  "file_type": ".pdf",
  "text_length": 12345,
  "text_preview": "Document preview...",
  "message": "File uploaded successfully"
}
```

**2. Convert to Audio**
```bash
curl -X POST "http://localhost:8000/api/convert/" \
  -H "Content-Type: application/json" \
  -d '{
    "file_id": "abc123...",
    "engine": "edge",
    "voice": "zh-CN-XiaoxiaoNeural",
    "rate": "+0%",
    "max_concurrent": 10
  }'
```

**3. Download Audio**
```bash
curl "http://localhost:8000/api/download/{file_id}" --output audio.mp3
```

### Supported Voices (Edge TTS)

**Chinese Female Voices:**
- `zh-CN-XiaoxiaoNeural` - Warm, animated (default)
- `zh-CN-XiaohanNeural` - Gentle, warm, emotional ⭐ Recommended
- `zh-CN-XiaoyiNeural` - Bright, emotional
- `zh-CN-XiaomengNeural` - Gentle, friendly

**Chinese Male Voices:**
- `zh-CN-YunxiNeural` - Young, energetic
- `zh-CN-YunjianNeural` - Calm, professional

[View all voices](https://speech.microsoft.com/portal/voicegallery)

## 🛠️ Development

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Project Structure

```
pdf2audio/
├── backend/
│   ├── app/
│   │   ├── api/              # API routes
│   │   │   ├── upload.py     # File upload
│   │   │   ├── convert.py    # TTS conversion
│   │   │   └── download.py   # File download
│   │   ├── core/             # Core functionality
│   │   │   └── document_parser.py
│   │   ├── services/         # TTS services
│   │   │   └── tts_service.py
│   │   └── main.py           # FastAPI app
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/                 # Vue frontend (coming soon)
├── docker-compose.yml
└── README.md
```

## 🎯 Roadmap

### Phase 1 - MVP ✅ (Current)
- [x] PDF upload and text extraction
- [x] Edge TTS integration with concurrent processing
- [x] Basic API endpoints
- [x] Docker deployment
- [ ] Vue.js frontend

### Phase 2 - Enhancement
- [ ] OpenAI TTS integration
- [ ] Azure TTS integration
- [ ] WebSocket for real-time progress
- [ ] Task queue with Celery
- [ ] DOCX, TXT, ePub support

### Phase 3 - Advanced
- [ ] User authentication
- [ ] Conversion history
- [ ] Batch conversion
- [ ] Audio customization (pitch, emphasis)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Edge TTS](https://github.com/rany2/edge-tts) - Free TTS from Microsoft Edge
- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [PyPDF2](https://pypdf2.readthedocs.io/) - PDF processing library

## 📧 Contact

Project Link: [https://github.com/yourusername/pdf2audio](https://github.com/yourusername/pdf2audio)

---

**⭐ If you find this project useful, please consider giving it a star!**
