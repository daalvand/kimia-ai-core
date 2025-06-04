# Standard library
import csv
import json
import pathlib
from typing import Callable, Optional

# Third-party libraries
import docx2txt
import openpyxl
import pymupdf
import pytesseract
import xlrd
import yaml
from bs4 import BeautifulSoup
from openpyxl.utils.exceptions import InvalidFileException
from PIL import Image
from pptx import Presentation


class UnsupportedFileTypeError(Exception):
    """Raised when the file extension is not supported by FileReader."""

    pass


class FileProcessingError(Exception):
    """Raised when an error occurs during file reading or parsing."""

    pass


class FileReader:
    """
    A “universal” reader that auto‐detects file type by extension,
    invokes the appropriate handler, and returns both content and
    the detected file type. Raises specific exceptions on failure.
    Supported extensions:
      .docx, .doc, .pdf, .xlsx, .xls, .txt, .csv, .tsv, .md,
      .pptx, .png, .jpg, .jpeg, .json, .yaml, .yml, .html, .htm
    """

    @staticmethod
    def read_file(file_path: str) -> tuple[str, str]:
        """
        Auto‐detects the file extension and reads accordingly.
        Returns:
            Tuple[str, str]: (content, detected_extension)
        Raises:
            FileNotFoundError: If the file does not exist.
            UnsupportedFileTypeError: If the extension is unsupported.
            FileProcessingError: If any handler fails to read the file.
        """
        path_obj = pathlib.Path(file_path)
        if not path_obj.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        ext = path_obj.suffix.lower().lstrip(".")
        handler = FileReader._get_handler(ext)
        if not handler:
            raise UnsupportedFileTypeError(f"Unsupported file extension: '{ext}'")

        try:
            content = handler(path_obj)
            return content, ext
        except (UnsupportedFileTypeError, FileProcessingError):
            raise
        except Exception as e:
            raise FileProcessingError(f"Exception while reading '{file_path}': {e}")

    @staticmethod
    def _get_handler(key: str) -> Optional[Callable[[pathlib.Path], str]]:
        return {
            "docx": FileReader._read_docx,
            "doc": FileReader._read_doc,
            "pdf": FileReader._read_pdf,
            "xlsx": FileReader._read_xlsx,
            "xls": FileReader._read_xls,
            "txt": FileReader._read_txt,
            "csv": FileReader._read_csv,
            "tsv": FileReader._read_tsv,
            "md": FileReader._read_md,
            "pptx": FileReader._read_pptx,
            "png": FileReader._read_image_ocr,
            "jpg": FileReader._read_image_ocr,
            "jpeg": FileReader._read_image_ocr,
            "json": FileReader._read_json,
            "yaml": FileReader._read_yaml,
            "yml": FileReader._read_yaml,
            "html": FileReader._read_html,
            "htm": FileReader._read_html,
        }.get(key)

    @staticmethod
    def _read_docx(path: pathlib.Path) -> str:
        try:
            text = docx2txt.process(str(path))
            return text.strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to read .docx via docx2txt: {e}")

    @staticmethod
    def _read_doc(path: pathlib.Path) -> str:
        try:
            text = docx2txt.process(str(path))
            return text.strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to read .doc file: {e}")

    @staticmethod
    def _read_pdf(path: pathlib.Path) -> str:
        try:
            with pymupdf.open(str(path)) as doc:
                pages = [page.get_text() for page in doc]
            return " ".join(pages).strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to read PDF: {e}")

    @staticmethod
    def _read_xlsx(path: pathlib.Path) -> str:
        try:
            wb = openpyxl.load_workbook(str(path), data_only=True)
            lines = []
            for sheet_name in wb.sheetnames:
                sheet = wb[sheet_name]
                for row in sheet.iter_rows(values_only=True):
                    row_vals = ["" if cell is None else str(cell) for cell in row]
                    lines.append(" ".join(row_vals))
            return "\n".join(lines).strip()

        except InvalidFileException:
            raise FileProcessingError(f"Invalid Excel (.xlsx) file: {path}")
        except Exception as e:
            raise FileProcessingError(f"Unable to read .xlsx file: {e}")

    @staticmethod
    def _read_xls(path: pathlib.Path) -> str:
        try:
            book = xlrd.open_workbook(str(path))
            lines = []
            for i in range(book.nsheets):
                sheet = book.sheet_by_index(i)
                for r in range(sheet.nrows):
                    lines.append(" ".join(str(val) for val in sheet.row_values(r)))
            return "\n".join(lines).strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to read .xls file: {e}")

    @staticmethod
    def _read_txt(path: pathlib.Path) -> str:
        try:
            return path.read_text(encoding="utf-8", errors="ignore").strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to read .txt file: {e}")

    @staticmethod
    def _read_tsv(path: pathlib.Path) -> str:
        return FileReader._read_csv(path, "\t")

    @staticmethod
    def _read_csv(path: pathlib.Path, delimiter: str = ",") -> str:
        try:
            lines = []
            with path.open(newline="", encoding="utf-8", errors="ignore") as f:
                reader = csv.reader(f, delimiter=delimiter)
                for row in reader:
                    lines.append(" ".join(cell for cell in row if cell is not None))
            return "\n".join(lines).strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to read .csv/.tsv file: {e}")

    @staticmethod
    def _read_md(path: pathlib.Path) -> str:
        try:
            return path.read_text(encoding="utf-8", errors="ignore").strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to read .md file: {e}")

    @staticmethod
    def _read_pptx(path: pathlib.Path) -> str:
        try:
            pres = Presentation(str(path))
            texts = []
            for slide in pres.slides:
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        texts.append(shape.text)
            return "\n".join(texts).strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to read .pptx file: {e}")

    @staticmethod
    def _read_image_ocr(path: pathlib.Path) -> str:
        try:
            img = Image.open(str(path))
            return pytesseract.image_to_string(img).strip()
        except Exception as e:
            raise FileProcessingError(f"Unable to OCR image: {e}")

    @staticmethod
    def _read_json(path: pathlib.Path) -> str:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            return json.dumps(data, indent=2)
        except Exception as e:
            raise FileProcessingError(f"Unable to read .json file: {e}")

    @staticmethod
    def _read_yaml(path: pathlib.Path) -> str:
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
            return yaml.dump(data, sort_keys=False)
        except Exception as e:
            raise FileProcessingError(f"Unable to read .yaml/.yml file: {e}")

    @staticmethod
    def _read_html(path: pathlib.Path) -> str:
        try:
            html = path.read_text(encoding="utf-8", errors="ignore")
            soup: BeautifulSoup = BeautifulSoup(html, "html.parser")  # add type hint
            return soup.get_text(separator=" ", strip=True)
        except Exception as e:
            raise FileProcessingError(f"Unable to read .html/.htm file: {e}")
