def generate_summary(text):
    """
    Simple sentence-based summarizer for testing.
    Returns the first 2 sentences of the input text.
    """
    # Split text into sentences (basic split by '. ')
    sentences = text.split('. ')
    
    # Take first 2 sentences
    summary = '. '.join(sentences[:2])
    
    # Ensure summary ends with a period
    if not summary.endswith('.'):
        summary += '.'
    
    return summary
