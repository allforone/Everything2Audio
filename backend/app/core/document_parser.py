"""
Document Parser - Extract text from various document formats
"""

from pathlib import Path
import PyPDF2


class DocumentParser:
    """Parse different document formats and extract text"""

    def extract_text(self, file_path: str) -> str:
        """
        Extract text from document based on file extension

        Args:
            file_path: Path to the document file

        Returns:
            Extracted text content

        Raises:
            ValueError: If file format is not supported
            Exception: If text extraction fails
        """
        path = Path(file_path)
        extension = path.suffix.lower()

        if extension == ".pdf":
            return self._extract_from_pdf(file_path)
        elif extension == ".docx":
            return self._extract_from_docx(file_path)
        elif extension == ".txt":
            return self._extract_from_txt(file_path)
        elif extension == ".epub":
            return self._extract_from_epub(file_path)
        else:
            raise ValueError(f"Unsupported file format: {extension}")

    def _extract_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)

                text_content = []
                for page_num in range(total_pages):
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()
                    if text.strip():
                        text_content.append(text)

                return "\n\n".join(text_content)
        except Exception as e:
            raise Exception(f"Failed to extract text from PDF: {str(e)}")

    def _extract_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX file"""
        try:
            import docx
            doc = docx.Document(file_path)
            paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
            return "\n\n".join(paragraphs)
        except Exception as e:
            raise Exception(f"Failed to extract text from DOCX: {str(e)}")

    def _extract_from_txt(self, file_path: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except UnicodeDecodeError:
            # Try with different encoding
            with open(file_path, 'r', encoding='gbk') as file:
                return file.read()
        except Exception as e:
            raise Exception(f"Failed to extract text from TXT: {str(e)}")

    def _extract_from_epub(self, file_path: str) -> str:
        """Extract text from ePub file"""
        try:
            import ebooklib
            from ebooklib import epub
            from bs4 import BeautifulSoup

            book = epub.read_epub(file_path)
            chapters = []

            for item in book.get_items():
                if item.get_type() == ebooklib.ITEM_DOCUMENT:
                    soup = BeautifulSoup(item.get_content(), 'html.parser')
                    text = soup.get_text()
                    if text.strip():
                        chapters.append(text)

            return "\n\n".join(chapters)
        except Exception as e:
            raise Exception(f"Failed to extract text from ePub: {str(e)}")
