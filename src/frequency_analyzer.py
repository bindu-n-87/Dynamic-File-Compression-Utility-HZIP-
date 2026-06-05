from collections import Counter


def calculate_frequency(text):
    """
    Calculates character frequencies.

    Args:
        text (str): Input text

    Returns:
        dict: Character frequency table
    """

    frequency = Counter(text)

    return dict(frequency)