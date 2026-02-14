def test_import():
    """测试基本导入"""
    from src.analyzer import PaperAnalyzer
    from src.fetcher import ArxivFetcher
    assert PaperAnalyzer is not None
    assert ArxivFetcher is not None
