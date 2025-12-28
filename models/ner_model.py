from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline
import config
import logging
import os

# Configure logging
if not os.path.exists(config.LOG_DIR):
    os.makedirs(config.LOG_DIR)

logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(config.LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class ClinicalNER:
    def __init__(self):
        try:
            logger.info(f"Initializing ClinicalNER with model: {config.MODEL_NAME}")
            self.tokenizer = AutoTokenizer.from_pretrained(config.MODEL_NAME)
            self.model = AutoModelForTokenClassification.from_pretrained(config.MODEL_NAME)

            self.ner_pipeline = pipeline(
                "ner",
                model=self.model,
                tokenizer=self.tokenizer,
                aggregation_strategy="simple"
            )
            logger.info("ClinicalNER initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize ClinicalNER: {str(e)}")
            raise RuntimeError(f"Model initialization failed: {str(e)}")

    def extract_entities(self, text):
        """
        Extract and clean clinical entities from text
        """
        try:
            if not text or not text.strip():
                logger.warning("Empty text provided for entity extraction")
                return []
            
            logger.info(f"Extracting entities from text of length: {len(text)}")
            raw_entities = self.ner_pipeline(text)

            cleaned_entities = []
            for ent in raw_entities:
                text_ent = ent["word"].replace(" ##", "").strip()

                # Filter meaningless fragments
                if len(text_ent) < 3:
                    continue

                cleaned_entities.append({
                    "text": text_ent,
                    "label": ent["entity_group"],
                    "confidence": round(ent["score"], 3)
                })

            logger.info(f"Extracted {len(cleaned_entities)} entities")
            return cleaned_entities
        except Exception as e:
            logger.error(f"Error during entity extraction: {str(e)}")
            return []
