"""Quick evaluation test"""
from utils.evaluator import evaluate_model
import json

metrics = evaluate_model()
print(json.dumps(metrics, indent=2))
print("\n" + "="*60)
print("SUMMARY")
print("="*60)
print(f"Accuracy:  {metrics['accuracy']:.1%}")
print(f"Precision: {metrics['precision']:.1%}")
print(f"Recall:    {metrics['recall']:.1%}")
print(f"F1 Score:  {metrics['f1_score']:.1%}")
print(f"\nExpected: {metrics['total_expected']}")
print(f"Detected: {metrics['total_detected']}")
print(f"Predicted: {metrics['total_predicted']}")
