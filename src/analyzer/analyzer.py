"""
Paper Analyzer - 论文分析核心模块
"""
from typing import Optional, Dict, Any
from pathlib import Path
import json

from .models import PaperAnalysis, AnalysisConfig
from .llm_client import LLMClient
from .pdf_parser import PDFParser


class PaperAnalyzer:
    """论文分析器主类"""
    
    def __init__(self, config: Optional[AnalysisConfig] = None):
        self.config = config or AnalysisConfig()
        self.llm = LLMClient(self.config.model)
        self.pdf_parser = PDFParser()
    
    def analyze_pdf(self, pdf_path: str | Path) -> PaperAnalysis:
        """分析 PDF 论文"""
        # 1. 提取文本
        text = self.pdf_parser.extract_text(pdf_path)
        
        # 2. LLM 分析
        analysis = self._analyze_with_llm(text)
        
        return analysis
    
    def analyze_arxiv(self, arxiv_id: str) -> PaperAnalysis:
        """分析 arXiv 论文"""
        from ..fetcher.arxiv_fetcher import ArxivFetcher
        
        fetcher = ArxivFetcher()
        pdf_path = fetcher.download(arxiv_id)
        
        return self.analyze_pdf(pdf_path)
    
    def _analyze_with_llm(self, paper_text: str) -> PaperAnalysis:
        """使用 LLM 分析论文内容"""
        
        # 构建分析 prompt
        prompt = self._build_analysis_prompt(paper_text)
        
        # 调用 LLM
        response = self.llm.analyze(prompt)
        
        # 解析结果
        return PaperAnalysis.from_llm_response(response)
    
    def _build_analysis_prompt(self, paper_text: str) -> str:
        """构建分析 prompt"""
        
        # 如果文本太长，先截断
        max_length = 15000  # 根据模型上下文调整
        if len(paper_text) > max_length:
            # 保留开头和结尾，中间省略
            head = paper_text[:max_length//2]
            tail = paper_text[-max_length//2:]
            paper_text = head + "\n\n[...内容截断...]\n\n" + tail
        
        prompt = f"""你是一个专业的科研论文分析助手。请仔细分析下面的论文内容，并输出结构化的分析结果。

要求：
1. 提取论文的核心创新点（1-3条）
2. 详细描述方法论，包括算法步骤
3. 列出实验设置和关键结果
4. 指出论文的局限性和未来工作
5. 给出代码实现的提示和建议

输出格式必须是 JSON：
{{
    "title": "论文标题",
    "authors": ["作者1", "作者2"],
    "abstract": "摘要",
    "core_innovation": ["创新点1", "创新点2"],
    "methodology": {{
        "overview": "方法概述",
        "algorithm_steps": ["步骤1", "步骤2", "步骤3"],
        "key_equations": ["关键公式描述"]
    }},
    "experimental_setup": {{
        "datasets": ["数据集1", "数据集2"],
        "baselines": ["对比方法1"],
        "metrics": ["评价指标1"]
    }},
    "results": {{
        "main_findings": ["主要发现1"],
        "performance": "性能总结"
    }},
    "limitations": ["局限性1"],
    "implementation_hints": {{
        "difficulty": "easy/medium/hard",
        "key_components": ["组件1"],
        "estimated_time": "预计实现时间",
        "suggested_framework": "推荐框架"
    }}
}}

论文内容：
{paper_text}
"""
        return prompt
