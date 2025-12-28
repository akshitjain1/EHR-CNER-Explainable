import re
import logging
import config

logger = logging.getLogger(__name__)

def highlight_entities(text, entities):
    """
    Highlight entities with labels and confidence badges
    """
    try:
        explained_text = text

        # Sort longer entities first (important!)
        entities = sorted(entities, key=lambda x: len(x["text"]), reverse=True)

        for ent in entities:
            if ent["confidence"] < config.CONFIDENCE_THRESHOLD:
                continue

            pattern = r'\b' + re.escape(ent["text"]) + r'\b'
            
            # Get confidence badge
            confidence_badge = get_confidence_badge(ent["confidence"])
            
            # Get entity color
            entity_color = config.ENTITY_COLORS.get(ent["label"], config.ENTITY_COLORS["DEFAULT"])

            explained_text = re.sub(
                pattern,
                f"<span style='background-color: {entity_color}; padding: 2px 6px; border-radius: 3px; font-weight: bold;'>{ent['text']}</span> <sup style='color: #666;'>({ent['label']} {confidence_badge})</sup>",
                explained_text
            )

        return explained_text
    except Exception as e:
        logger.error(f"Error highlighting entities: {str(e)}")
        return text

def get_confidence_badge(confidence):
    """
    Return emoji badge based on confidence level
    """
    if confidence >= 0.9:
        return "🟢"
    elif confidence >= 0.75:
        return "🟡"
    else:
        return "🟠"

def get_entity_summary(entities):
    """
    Generate a summary of extracted entities by type
    """
    from collections import Counter
    
    entity_counts = Counter([e["label"] for e in entities])
    return dict(entity_counts)
