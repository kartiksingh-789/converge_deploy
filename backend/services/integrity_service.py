import random

class IntegrityService:
    @staticmethod
    def analyze_code(code_text):
        """
        Calculates a placeholder AI-generated code probability score.
        """
        # Simple heuristic or simulated score
        ai_probability = round(random.uniform(0.1, 0.9), 2)
        originality_score = round(1.0 - ai_probability, 2)
        
        if ai_probability > 0.7:
            level = "Low" # Low integrity / High AI likelihood
        elif ai_probability > 0.4:
            level = "Medium"
        else:
            level = "High"
            
        return {
            "ai_probability": ai_probability,
            "originality_score": originality_score,
            "integrity_level": level
        }
