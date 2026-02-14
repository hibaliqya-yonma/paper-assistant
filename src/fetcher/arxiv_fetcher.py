"""
ArXiv Fetcher - 从 arXiv 下载论文
"""
import os
from pathlib import Path
from typing import Optional
import arxiv


class ArxivFetcher:
    """arXiv 论文获取器"""
    
    def __init__(self, download_dir: Optional[str] = None):
        self.download_dir = Path(download_dir or os.getenv("PAPERS_DIR", "./papers"))
        self.download_dir.mkdir(parents=True, exist_ok=True)
    
    def download(self, arxiv_id: str) -> Path:
        """下载 arXiv 论文"""
        # 清理 arXiv ID
        arxiv_id = arxiv_id.strip()
        if "arxiv.org" in arxiv_id:
            # 从 URL 提取 ID
            arxiv_id = arxiv_id.split("/")[-1]
            if "v" in arxiv_id:  # 移除版本号
                arxiv_id = arxiv_id.split("v")[0]
        
        print(f"Downloading arXiv:{arxiv_id}...")
        
        search = arxiv.Search(id_list=[arxiv_id])
        paper = next(search.results())
        
        # 下载 PDF
        output_path = self.download_dir / f"{arxiv_id}.pdf"
        paper.download_pdf(dirpath=self.download_dir, filename=f"{arxiv_id}.pdf")
        
        print(f"Downloaded to: {output_path}")
        return output_path
    
    def get_metadata(self, arxiv_id: str) -> dict:
        """获取论文元数据"""
        search = arxiv.Search(id_list=[arxiv_id])
        paper = next(search.results())
        
        return {
            "title": paper.title,
            "authors": [str(a) for a in paper.authors],
            "abstract": paper.summary,
            "published": paper.published.isoformat(),
            "categories": paper.categories,
            "pdf_url": paper.pdf_url,
            "entry_id": paper.entry_id
        }
