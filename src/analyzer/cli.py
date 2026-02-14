"""
Analyzer CLI - 命令行接口
"""
import argparse
import sys
from pathlib import Path

from ..analyzer.analyzer import PaperAnalyzer
from ..analyzer.models import AnalysisConfig


def main():
    parser = argparse.ArgumentParser(
        description="🧠 Paper Assistant - 智能论文分析工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python -m src.analyzer.cli --pdf paper.pdf
  python -m src.analyzer.cli --arxiv 2401.12345
  python -m src.analyzer.cli --pdf paper.pdf --output analysis.md --format markdown
        """
    )
    
    parser.add_argument("--pdf", type=str, help="PDF 文件路径")
    parser.add_argument("--arxiv", type=str, help="arXiv ID")
    parser.add_argument("--output", "-o", type=str, default="./outputs/analysis.md",
                        help="输出文件路径 (默认: ./outputs/analysis.md)")
    parser.add_argument("--format", "-f", type=str, choices=["markdown", "json"],
                        default="markdown", help="输出格式")
    parser.add_argument("--model", type=str, default=None,
                        help="指定模型 (覆盖环境变量)")
    
    args = parser.parse_args()
    
    if not args.pdf and not args.arxiv:
        parser.print_help()
        sys.exit(1)
    
    # 初始化分析器
    config = AnalysisConfig()
    if args.model:
        from ..analyzer.llm_client import LLMConfig
        config.model = LLMConfig(provider="auto", model=args.model)
    
    analyzer = PaperAnalyzer(config)
    
    try:
        # 分析论文
        if args.pdf:
            print(f"📄 分析 PDF: {args.pdf}")
            analysis = analyzer.analyze_pdf(args.pdf)
        else:
            print(f"📄 分析 arXiv: {args.arxiv}")
            analysis = analyzer.analyze_arxiv(args.arxiv)
        
        # 保存结果
        output_path = Path(args.output)
        analysis.save(output_path, format=args.format)
        
        print(f"✅ 分析完成！结果保存至: {output_path.absolute()}")
        
        # 打印摘要
        print("\n" + "="*60)
        print(f"标题: {analysis.title}")
        print(f"作者: {', '.join(analysis.authors[:3])}{'...' if len(analysis.authors) > 3 else ''}")
        print("\n核心创新点:")
        for i, innovation in enumerate(analysis.core_innovation, 1):
            print(f"  {i}. {innovation}")
        print("="*60)
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
