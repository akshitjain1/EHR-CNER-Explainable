import json
import logging
from models.ner_model import ClinicalNER
from utils.deidentify import deidentify_text
import config

logger = logging.getLogger(__name__)

def evaluate_model(test_file="data/test_cases.json"):
    """
    Evaluate model performance with precision, recall, F1, and accuracy metrics
    """
    try:
        logger.info(f"Starting model evaluation with {test_file}")
        ner = ClinicalNER()

        with open(test_file, "r") as f:
            cases = json.load(f)

        total = 0  # Total expected entities
        detected = 0  # Correctly detected entities (TP)
        total_predicted = 0  # All predicted entities

        for case in cases:
            text = deidentify_text(case["text"])
            entities = ner.extract_entities(text)
            entities = [e for e in entities if e["confidence"] >= config.CONFIDENCE_THRESHOLD]
            
            predicted = [e["text"].lower() for e in entities]
            total_predicted += len(predicted)

            for exp in case["expected_entities"]:
                total += 1
                exp_lower = exp.lower()
                matched = False
                
                # Check if expected entity matches any predicted entity
                for p in predicted:
                    # Exact match
                    if exp_lower == p:
                        matched = True
                        logger.debug(f"Matched '{exp}' == '{p}'")
                        break
                    # Expected is substring of predicted
                    elif exp_lower in p and len(exp_lower) / len(p) > 0.5:
                        matched = True
                        logger.debug(f"Matched '{exp}' in '{p}'")
                        break
                    # Predicted is substring of expected (tokenization issue)
                    elif p in exp_lower and len(p) / len(exp_lower) > 0.5:
                        matched = True
                        logger.debug(f"Matched '{p}' in '{exp}'")
                        break
                
                # Check if all words from expected entity appear in predicted (multi-word handling)
                if not matched:
                    exp_words = exp_lower.split()
                    if len(exp_words) > 1:
                        joined_predicted = ' '.join(predicted)
                        if all(word in joined_predicted for word in exp_words):
                            matched = True
                            logger.debug(f"Multi-word matched '{exp}'")
                
                if matched:
                    detected += 1

        # Calculate metrics
        accuracy = detected / total if total > 0 else 0
        precision = detected / total_predicted if total_predicted > 0 else 0
        recall = detected / total if total > 0 else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

        metrics = {
            "accuracy": round(accuracy, 3),
            "precision": round(precision, 3),
            "recall": round(recall, 3),
            "f1_score": round(f1, 3),
            "total_expected": total,
            "total_detected": detected,
            "total_predicted": total_predicted
        }
        
        logger.info(f"Evaluation complete: {metrics}")
        return metrics
    
    except FileNotFoundError:
        logger.error(f"Test file not found: {test_file}")
        return {"error": "Test file not found"}
    except Exception as e:
        logger.error(f"Error during evaluation: {str(e)}")
        return {"error": str(e)}
