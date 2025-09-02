from typing import Dict, Any, Optional
from agents.enhanced_classifier_agent import EnhancedClassifierAgent
from agents.problem_analyzer_agent import ProblemAnalyzerAgent
from agents.solution_strategist_agent import SolutionStrategistAgent
from agents.verification_learning_agent import VerificationLearningAgent
from agents.solution_explaining_agent import SolutionExplainingAgent
from agents.student_agent import StudentAgent
from utils.problem_parser import parse_problem
from knowledge_base import KnowledgeBase
from config import config

class SimpleOrchestrator:
    def __init__(self):
        """Initialize the orchestrator with all necessary agents"""
        self.classifier = EnhancedClassifierAgent()
        self.student = StudentAgent()
        self.analyzer = ProblemAnalyzerAgent()
        self.strategist = SolutionStrategistAgent()
        self.verifier = VerificationLearningAgent()
        self.explainer = SolutionExplainingAgent()
        self.knowledge_base = KnowledgeBase()
        
        # Validate configuration
        self.llm_enabled = config.validate()
        
    def health_check(self) -> Dict[str, str]:
        """Check the health status of all components"""
        status = {
            "orchestrator": "healthy",
            "llm_integration": "enabled" if self.llm_enabled else "disabled",
            "classifier": "ready",
            "analyzer": "ready",
            "strategist": "ready",
            "verifier": "ready",
            "explainer": "ready",
            "openai_model": config.OPENAI_MODEL if self.llm_enabled else "N/A",
            "debug_mode": str(config.DEBUG_MODE),
            "log_level": config.LOG_LEVEL
        }
        
        return status
    
    def solve_problem(self, problem_text: str) -> Dict[str, Any]:
        """Main method to solve a math olympiad problem using enhanced workflow"""
        try:
            # Step 1: Parse and present the problem
            parsed_problem = parse_problem(problem_text)
            student_problem = self.student.present_problem(parsed_problem)
            
            # Step 2: Enhanced classification using LLM
            classification = self.classifier.get_detailed_classification(student_problem)
            
            # Step 3: Problem analysis
            analysis = self.analyzer.analyze(student_problem["text"])
            
            # Step 4: Solution strategy
            solution = self.strategist.strategize(student_problem["text"], analysis)
            
            # Step 5: Solution verification
            verification = self.verifier.verify(
                student_problem["text"], 
                solution["attempted_solution"]
            )
            
            # Step 6: Solution explanation
            explanation = self.explainer.explain(
                student_problem["text"], 
                solution, 
                verification
            )
            
            # Step 7: Update knowledge base
            self._update_knowledge_base(solution, analysis, classification)
            
            return {
                "classification": classification,
                "analysis": analysis,
                "solution": solution,
                "verification": verification,
                "explanation": explanation,
                "student_problem": student_problem,
                "success": True
            }
            
        except Exception as e:
            return {
                "error": str(e),
                "success": False
            }
    
    def _update_knowledge_base(self, solution: Dict, analysis: Dict, classification: Dict):
        """Update the knowledge base with new information"""
        try:
            # Add solution patterns
            if "strategies" in solution:
                self.knowledge_base.contribute(
                    "SolutionStrategistAgent", 
                    "pattern", 
                    solution["strategies"]
                )
            
            # Add domain-specific knowledge
            if "domain" in classification:
                self.knowledge_base.contribute(
                    "EnhancedClassifierAgent", 
                    "domain", 
                    classification["domain"]
                )
            
            # Add key concepts
            if "key_concepts" in classification:
                for concept in classification["key_concepts"]:
                    self.knowledge_base.contribute(
                        "EnhancedClassifierAgent", 
                        "concept", 
                        concept
                    )
                    
        except Exception as e:
            print(f"[Orchestrator] Failed to update knowledge base: {e}")
    
    def get_classification_only(self, problem_text: str) -> Dict[str, Any]:
        """Get only the classification for a problem"""
        try:
            parsed_problem = parse_problem(problem_text)
            student_problem = self.student.present_problem(parsed_problem)
            return self.classifier.get_detailed_classification(student_problem)
        except Exception as e:
            return {
                "error": str(e),
                "success": False
            }
    
    def get_available_domains(self) -> list:
        """Get list of available domains for classification"""
        return self.classifier.get_available_domains()
    
    def add_domain_keywords(self, domain: str, keywords: list):
        """Add new keywords for a domain"""
        self.classifier.add_domain_keywords(domain, keywords)
