import re
import logging

logger = logging.getLogger(__name__)

def deidentify_text(text: str) -> str:
    """
    Masks PHI (Protected Health Information) including names, dates, ages,
    phone numbers, emails, SSNs, MRNs, and addresses.
    This is a simplified de-identification layer for demo purposes.
    """
    try:
        if not text:
            return text
        
        original_length = len(text)
        
        # Names
        text = re.sub(r'Patient Name:\s*[A-Za-z ]+', 'Patient Name: [NAME]', text, flags=re.IGNORECASE)
        text = re.sub(r'Dr\.\s*[A-Z][a-z]+(\s+[A-Z][a-z]+)*', 'Dr. [DOCTOR]', text)
        
        # Age
        text = re.sub(r'Age:\s*\d+', 'Age: [AGE]', text, flags=re.IGNORECASE)
        text = re.sub(r'\b(\d{1,3})\s*years?\s*old\b', '[AGE] years old', text, flags=re.IGNORECASE)
        
        # Dates (multiple formats)
        text = re.sub(r'\d{2}/\d{2}/\d{4}', '[DATE]', text)
        text = re.sub(r'\d{4}-\d{2}-\d{2}', '[DATE]', text)
        text = re.sub(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4}\b', '[DATE]', text, flags=re.IGNORECASE)
        
        # Phone numbers
        text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE]', text)
        text = re.sub(r'\(\d{3}\)\s*\d{3}[-.]?\d{4}', '[PHONE]', text)
        
        # Email addresses
        text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL]', text)
        
        # Social Security Numbers
        text = re.sub(r'\b\d{3}-\d{2}-\d{4}\b', '[SSN]', text)
        
        # Medical Record Numbers
        text = re.sub(r'MRN:\s*\w+', 'MRN: [MRN]', text, flags=re.IGNORECASE)
        text = re.sub(r'Medical Record Number:\s*\w+', 'Medical Record Number: [MRN]', text, flags=re.IGNORECASE)
        
        # Addresses (simplified)
        text = re.sub(r'\b\d+\s+[A-Z][a-z]+\s+(Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr)\b', '[ADDRESS]', text, flags=re.IGNORECASE)
        
        # ZIP codes
        text = re.sub(r'\b\d{5}(-\d{4})?\b', '[ZIP]', text)
        
        logger.info(f"De-identified text: {original_length} -> {len(text)} characters")
        return text
    
    except Exception as e:
        logger.error(f"Error during de-identification: {str(e)}")
        return text
