"""
Fact-Check Analyzer Service
Main analysis engine for fact-checking
"""
from typing import List, Dict, Any
from flask import current_app

from app.models import Document, FactCheckResult
from app.services.groq_service import GroqService
from app.services.vector_store import VectorStore


class FactCheckAnalyzer:
    """Main fact-checking analysis engine."""
    
    def __init__(self, vector_store: VectorStore, groq_service: GroqService):
        self.vector_store = vector_store
        self.groq = groq_service
        self.documents: List[Document] = []
    
    def add_document(self, document: Document):
        """Add a document to the analyzer."""
        self.documents.append(document)
    
    def add_documents(self, documents: List[Document]):
        """Add multiple documents."""
        self.documents.extend(documents)
    
    def analyze(self) -> FactCheckResult:
        """Perform complete fact-checking analysis."""
        current_app.logger.info("Starting fact-check analysis...")
        
        # Step 1: Extract facts, opinions, speculations
        current_app.logger.info("Step 1: Extracting facts and opinions...")
        facts_by_source = {}
        all_opinions = []
        
        for doc in self.documents:
            extraction = self.groq.extract_facts(
                doc.content[:4000],
                f"{doc.source_name} ({doc.source_type})"
            )
            
            facts_by_source[doc.source_name] = extraction.get("facts", [])
            
            for opinion in extraction.get("opinions", []):
                all_opinions.append(f"{doc.source_name}: {opinion}")
            
            for spec in extraction.get("speculations", []):
                all_opinions.append(f"{doc.source_name} (speculation): {spec}")
        
        # Step 2: Detect bias
        current_app.logger.info("Step 2: Analyzing source bias...")
        bias_warnings = []
        
        for doc in self.documents:
            bias = self.groq.detect_bias(doc.content[:3000], doc.source_name)
            
            direction = bias.get("bias_direction", "center")
            score = bias.get("bias_score", 0)
            
            if score > 30 or direction != "center":
                bias_warnings.append(f"{doc.source_name}: {direction} (score: {score}/100)")
        
        # Step 3: Identify conflicts
        current_app.logger.info("Step 3: Identifying conflicts...")
        conflicts = self.groq.identify_conflicts(facts_by_source)
        
        # Step 4: Verify facts
        current_app.logger.info("Step 4: Verifying facts...")
        verified_facts = self._verify_facts(facts_by_source)
        
        # Step 5: Generate summary
        current_app.logger.info("Step 5: Generating summary...")
        sources_info = [
            {"source_name": doc.source_name, "source_type": doc.source_type}
            for doc in self.documents
        ]
        summary = self.groq.generate_summary(verified_facts, sources_info)
        
        # Step 6: Calculate confidence
        current_app.logger.info("Step 6: Calculating confidence...")
        analysis_data = {
            "num_sources": len(self.documents),
            "num_verified_facts": len(verified_facts),
            "num_conflicts": len(conflicts),
            "num_opinions": len(all_opinions),
            "avg_credibility": sum(d.credibility_weight for d in self.documents) / max(len(self.documents), 1),
            "source_types": [d.source_type for d in self.documents],
            "has_major_sources": any(d.credibility_weight > 0.8 for d in self.documents)
        }
        confidence_score, confidence_explanation = self.groq.calculate_confidence(analysis_data)
        
        # Step 7: Identify missing info
        missing_info = self._identify_missing_info(verified_facts)
        
        # Compile sources
        sources_used = [f"{doc.source_name} - {doc.url}" for doc in self.documents]
        
        current_app.logger.info("Analysis complete!")
        
        return FactCheckResult(
            summary=summary,
            verified_facts=verified_facts,
            conflicts=conflicts,
            opinions_detected=all_opinions[:10],
            bias_warnings=bias_warnings,
            confidence_score=confidence_score,
            confidence_explanation=confidence_explanation,
            sources_used=sources_used,
            missing_information=missing_info
        )
    
    def _verify_facts(self, facts_by_source: Dict[str, List[str]]) -> List[str]:
        """Verify facts appearing in multiple sources or from credible sources."""
        verified = []
        all_facts = []
        
        for source, facts in facts_by_source.items():
            doc = next((d for d in self.documents if d.source_name == source), None)
            weight = doc.credibility_weight if doc else 0.7
            
            for fact in facts:
                all_facts.append({"fact": fact, "source": source, "weight": weight})
        
        fact_counts = {}
        for item in all_facts:
            key = item["fact"].lower()[:100]
            
            if key not in fact_counts:
                fact_counts[key] = {
                    "full_fact": item["fact"],
                    "count": 0,
                    "total_weight": 0,
                    "sources": []
                }
            
            fact_counts[key]["count"] += 1
            fact_counts[key]["total_weight"] += item["weight"]
            fact_counts[key]["sources"].append(item["source"])
        
        for key, data in fact_counts.items():
            score = (data["count"] * 0.3) + (data["total_weight"] * 0.7)
            if score >= 0.7 or data["count"] >= 2:
                verified.append(data["full_fact"])
        
        return verified[:15]
    
    def _identify_missing_info(self, verified_facts: List[str]) -> List[str]:
        """Identify missing information."""
        missing = []
        facts_text = " ".join(verified_facts).lower()
        
        checks = [
            ("date/time", ["when", "date", "time", "year", "month"]),
            ("location", ["where", "location", "place", "city", "country"]),
            ("attribution", ["who", "said", "stated", "according"]),
            ("quantitative data", ["how many", "number", "count", "percentage"])
        ]
        
        for name, keywords in checks:
            if not any(kw in facts_text for kw in keywords):
                missing.append(f"No clear {name} information found")
        
        return missing