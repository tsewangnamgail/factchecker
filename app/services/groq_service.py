"""
Groq LLM Service
Handles all Groq API interactions for inference
"""
import json
import re
from typing import Dict, Any, List, Tuple
from groq import Groq
from flask import current_app


class GroqService:
    """Handles Groq API interactions."""
    
    def __init__(self, api_key: str = None):
        api_key = api_key or current_app.config.get('GROQ_API_KEY')
        if not api_key:
            raise ValueError("Groq API key is required")
        
        self.client = Groq(api_key=api_key)
        self.model = current_app.config.get('GROQ_MODEL', 'llama-3.1-70b-versatile')
    
    def _call_llm(self, system_prompt: str, user_prompt: str, 
                  temperature: float = 0.1, max_tokens: int = 4096) -> str:
        """Make a call to the Groq LLM."""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            current_app.logger.error(f"Groq API error: {e}")
            raise
    
    def _parse_json(self, text: str) -> Dict[str, Any]:
        """Extract and parse JSON from text."""
        try:
            json_match = re.search(r'\{.*\}', text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except json.JSONDecodeError:
            pass
        return {}
    
    def extract_facts(self, content: str, source_info: str) -> Dict[str, Any]:
        """Extract factual statements from content."""
        system_prompt = """You are a fact extraction specialist. Analyze the content and extract:
1. Factual statements (objective, verifiable claims)
2. Opinions (subjective views)
3. Speculative statements (predictions, unconfirmed claims)

Return as valid JSON:
{
    "facts": ["fact1", "fact2"],
    "opinions": ["opinion1", "opinion2"],
    "speculations": ["speculation1"]
}"""

        user_prompt = f"""Analyze content from {source_info}:

{content[:4000]}

Return ONLY valid JSON."""

        response = self._call_llm(system_prompt, user_prompt)
        result = self._parse_json(response)
        
        return {
            "facts": result.get("facts", []),
            "opinions": result.get("opinions", []),
            "speculations": result.get("speculations", [])
        }
    
    def detect_bias(self, content: str, source_name: str) -> Dict[str, Any]:
        """Detect potential bias in content."""
        system_prompt = """Analyze for media bias:
1. Political leaning (left, center-left, center, center-right, right)
2. Emotional/loaded language
3. One-sided presentation
4. Missing perspectives

Return as valid JSON:
{
    "bias_direction": "center",
    "bias_indicators": [],
    "loaded_language": [],
    "missing_perspectives": [],
    "bias_score": 0
}"""

        user_prompt = f"""Analyze content from {source_name} for bias:

{content[:3000]}

Return ONLY valid JSON."""

        response = self._call_llm(system_prompt, user_prompt)
        result = self._parse_json(response)
        
        return {
            "bias_direction": result.get("bias_direction", "center"),
            "bias_indicators": result.get("bias_indicators", []),
            "loaded_language": result.get("loaded_language", []),
            "missing_perspectives": result.get("missing_perspectives", []),
            "bias_score": result.get("bias_score", 0)
        }
    
    def identify_conflicts(self, facts_by_source: Dict[str, List[str]]) -> List[str]:
        """Identify conflicting information across sources."""
        system_prompt = """Compare facts from different sources and identify conflicts:
- Contradictory numbers/statistics
- Different dates/timelines
- Conflicting names/attributions
- Opposing claims

Return as valid JSON:
{
    "conflicts": [
        {
            "topic": "what",
            "source1_claim": "claim1",
            "source2_claim": "claim2",
            "sources_involved": ["source1", "source2"]
        }
    ]
}"""

        user_prompt = f"""Compare these facts:

{json.dumps(facts_by_source, indent=2)}

Return ONLY valid JSON."""

        response = self._call_llm(system_prompt, user_prompt)
        result = self._parse_json(response)
        
        conflicts = []
        for c in result.get("conflicts", []):
            conflict_str = f"{c.get('topic', 'Unknown')}: {c.get('source1_claim', '')} vs {c.get('source2_claim', '')} ({', '.join(c.get('sources_involved', []))})"
            conflicts.append(conflict_str)
        
        return conflicts
    
    def generate_summary(self, verified_facts: List[str], 
                        sources_info: List[Dict[str, str]]) -> str:
        """Generate a neutral, factual summary."""
        system_prompt = """Create a concise, neutral summary based ONLY on the verified facts provided.
Rules:
1. Use only provided facts - no external information
2. Complete neutrality - no opinion
3. Objective language
4. Order by importance
5. Be concise but comprehensive"""

        sources_str = "\n".join([f"- {s['source_name']} ({s['source_type']})" for s in sources_info])
        facts_str = "\n".join([f"- {fact}" for fact in verified_facts])

        user_prompt = f"""Based on these verified facts, create a neutral summary:

VERIFIED FACTS:
{facts_str}

SOURCES:
{sources_str}

Write a neutral, factual summary paragraph."""

        return self._call_llm(system_prompt, user_prompt, temperature=0.2)
    
    def calculate_confidence(self, analysis_data: Dict[str, Any]) -> Tuple[int, str]:
        """Calculate confidence score and explanation."""
        system_prompt = """Calculate a confidence score (0-100) based on:
1. Number of corroborating sources
2. Source credibility
3. Information consistency
4. Presence of conflicts
5. Verified vs unverified information

Return as valid JSON:
{
    "confidence_score": 75,
    "explanation": "Brief explanation"
}"""

        user_prompt = f"""Assess confidence:

{json.dumps(analysis_data, indent=2)}

Return ONLY valid JSON."""

        response = self._call_llm(system_prompt, user_prompt)
        result = self._parse_json(response)
        
        return (
            result.get("confidence_score", 50),
            result.get("explanation", "Unable to determine confidence")
        )