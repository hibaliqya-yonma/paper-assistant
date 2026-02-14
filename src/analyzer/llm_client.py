"""
LLM Client - 统一的大模型调用接口
"""
import os
from typing import Optional, Dict, Any
from dataclasses import dataclass

import openai
import anthropic
from dotenv import load_dotenv

load_dotenv()


@dataclass
class LLMConfig:
    """LLM 配置"""
    provider: str  # "openai", "anthropic", "local"
    model: str
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    temperature: float = 0.3
    max_tokens: int = 4000


class LLMClient:
    """统一的 LLM 客户端"""
    
    def __init__(self, config: Optional[LLMConfig] = None):
        self.config = config or self._default_config()
        self._init_client()
    
    def _default_config(self) -> LLMConfig:
        """从环境变量加载默认配置"""
        model = os.getenv("DEFAULT_MODEL", "claude-3-5-sonnet-20241022")
        
        if "claude" in model.lower():
            return LLMConfig(
                provider="anthropic",
                model=model,
                api_key=os.getenv("ANTHROPIC_API_KEY")
            )
        else:
            return LLMConfig(
                provider="openai",
                model=model,
                api_key=os.getenv("OPENAI_API_KEY")
            )
    
    def _init_client(self):
        """初始化对应的客户端"""
        if self.config.provider == "anthropic":
            self.client = anthropic.Anthropic(api_key=self.config.api_key)
        elif self.config.provider == "openai":
            self.client = openai.OpenAI(
                api_key=self.config.api_key,
                base_url=self.config.base_url
            )
        else:
            raise ValueError(f"Unknown provider: {self.config.provider}")
    
    def analyze(self, prompt: str) -> Dict[str, Any]:
        """分析论文内容"""
        if self.config.provider == "anthropic":
            return self._call_claude(prompt)
        else:
            return self._call_openai(prompt)
    
    def _call_claude(self, prompt: str) -> Dict[str, Any]:
        """调用 Claude"""
        system_prompt = "You are a professional research paper analyzer. Always respond with valid JSON."
        
        response = self.client.messages.create(
            model=self.config.model,
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
            system=system_prompt,
            messages=[{"role": "user", "content": prompt}]
        )
        
        content = response.content[0].text
        return self._parse_json_response(content)
    
    def _call_openai(self, prompt: str) -> Dict[str, Any]:
        """调用 OpenAI"""
        response = self.client.chat.completions.create(
            model=self.config.model,
            messages=[
                {"role": "system", "content": "You are a professional research paper analyzer. Always respond with valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=self.config.temperature,
            max_tokens=self.config.max_tokens,
            response_format={"type": "json_object"}
        )
        
        content = response.choices[0].message.content
        return self._parse_json_response(content)
    
    def _parse_json_response(self, content: str) -> Dict[str, Any]:
        """解析 JSON 响应"""
        import json
        
        # 尝试提取 JSON（防止模型输出 markdown 代码块）
        content = content.strip()
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        
        content = content.strip()
        
        try:
            return json.loads(content)
        except json.JSONDecodeError as e:
            print(f"JSON parse error: {e}")
            print(f"Content: {content[:500]}...")
            return {"error": "Failed to parse response", "raw": content}
