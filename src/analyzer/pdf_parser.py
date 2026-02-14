"""
PDF Parser - PDF 文本提取
"""
from pathlib import Path
from typing import Union
import fitz  # PyMuPDF


class PDFParser:
    """PDF 解析器"""
    
    def extract_text(self, pdf_path: Union[str, Path]) -> str:
        """从 PDF 提取文本"""
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        
        text_parts = []
        
        with fitz.open(pdf_path) as doc:
            for page_num, page in enumerate(doc, 1):
                text = page.get_text()
                text_parts.append(f"\n--- Page {page_num} ---\n{text}")
        
        full_text = "\n".join(text_parts)
        
        # 基础清理
        full_text = self._clean_text(full_text)
        
        return full_text
    
    def _clean_text(self, text: str) -> str:
        """清理文本"""
        # 移除多余空白
        lines = text.split('\n')
        cleaned_lines = []
        
        for line in lines:
            line = line.strip()
            # 跳过页眉页脚中的页码
            if line.isdigit() and len(line) < 5:
                continue
            if line:
                cleaned_lines.append(line)
        
        return '\n'.join(cleaned_lines)
    
    def extract_metadata(self, pdf_path: Union[str, Path]) -> dict:
        """提取 PDF 元数据"""
        with fitz.open(pdf_path) as doc:
            return dict(doc.metadata)
