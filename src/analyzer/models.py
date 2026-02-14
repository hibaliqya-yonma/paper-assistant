"""
Models - 数据模型定义
"""
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from pathlib import Path


@dataclass
class Methodology:
    """方法论"""
    overview: str
    algorithm_steps: List[str] = field(default_factory=list)
    key_equations: List[str] = field(default_factory=list)


@dataclass
class ExperimentalSetup:
    """实验设置"""
    datasets: List[str] = field(default_factory=list)
    baselines: List[str] = field(default_factory=list)
    metrics: List[str] = field(default_factory=list)


@dataclass
class Results:
    """实验结果"""
    main_findings: List[str] = field(default_factory=list)
    performance: str = ""


@dataclass
class ImplementationHints:
    """实现提示"""
    difficulty: str = "medium"  # easy, medium, hard
    key_components: List[str] = field(default_factory=list)
    estimated_time: str = ""
    suggested_framework: str = ""


@dataclass
class PaperAnalysis:
    """论文分析结果"""
    title: str = ""
    authors: List[str] = field(default_factory=list)
    abstract: str = ""
    core_innovation: List[str] = field(default_factory=list)
    methodology: Methodology = field(default_factory=Methodology)
    experimental_setup: ExperimentalSetup = field(default_factory=ExperimentalSetup)
    results: Results = field(default_factory=Results)
    limitations: List[str] = field(default_factory=list)
    implementation_hints: ImplementationHints = field(default_factory=ImplementationHints)
    
    @classmethod
    def from_llm_response(cls, data: Dict[str, Any]) -> "PaperAnalysis":
        """从 LLM 响应创建对象"""
        return cls(
            title=data.get("title", ""),
            authors=data.get("authors", []),
            abstract=data.get("abstract", ""),
            core_innovation=data.get("core_innovation", []),
            methodology=Methodology(**data.get("methodology", {})),
            experimental_setup=ExperimentalSetup(**data.get("experimental_setup", {})),
            results=Results(**data.get("results", {})),
            limitations=data.get("limitations", []),
            implementation_hints=ImplementationHints(**data.get("implementation_hints", {}))
        )
    
    def to_markdown(self) -> str:
        """转为 Markdown 格式"""
        md = f"""# {self.title}

**Authors:** {', '.join(self.authors)}

## Abstract

{self.abstract}

## Core Innovations

"""
        for i, innovation in enumerate(self.core_innovation, 1):
            md += f"{i}. {innovation}\n"
        
        md += f"""
## Methodology

### Overview
{self.methodology.overview}

### Algorithm Steps
"""
        for step in self.methodology.algorithm_steps:
            md += f"- {step}\n"
        
        if self.methodology.key_equations:
            md += "\n### Key Equations\n"
            for eq in self.methodology.key_equations:
                md += f"- {eq}\n"
        
        md += f"""
## Experimental Setup

- **Datasets:** {', '.join(self.experimental_setup.datasets)}
- **Baselines:** {', '.join(self.experimental_setup.baselines)}
- **Metrics:** {', '.join(self.experimental_setup.metrics)}

## Results

{self.results.performance}

**Main Findings:**
"""
        for finding in self.results.main_findings:
            md += f"- {finding}\n"
        
        md += f"""
## Limitations

"""
        for limitation in self.limitations:
            md += f"- {limitation}\n"
        
        md += f"""
## Implementation Hints

- **Difficulty:** {self.implementation_hints.difficulty}
- **Estimated Time:** {self.implementation_hints.estimated_time}
- **Suggested Framework:** {self.implementation_hints.suggested_framework}

**Key Components:**
"""
        for comp in self.implementation_hints.key_components:
            md += f"- {comp}\n"
        
        return md
    
    def save(self, output_path: Path, format: str = "markdown"):
        """保存分析结果"""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        if format == "markdown":
            output_path.write_text(self.to_markdown(), encoding="utf-8")
        elif format == "json":
            import json
            output_path.write_text(json.dumps(self.__dict__, indent=2, default=lambda o: o.__dict__), encoding="utf-8")


@dataclass
class AnalysisConfig:
    """分析配置"""
    model: Optional[Any] = None
    max_paper_length: int = 15000
    output_format: str = "markdown"
