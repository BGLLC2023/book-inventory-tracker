import secrets
from datetime import datetime, timedelta, timezone

def generate_token(num_words=4, separator='-'):
    """
    Generates a secure passphrase by selecting random words from a list
    using the secrets module.
    """

    word_list = [
    "apple", "banana", "cherry", "date", "elderberry", "fig", "grape",
    "honeydew", "kiwi", "lemon", "mango", "nectarine", "orange", "papaya",
    "quince", "raspberry", "strawberry", "tangerine", "watermelon", "apricot"
]

    if len(word_list) < num_words:
        raise ValueError("Word list is too short")

    words = [secrets.choice(word_list) for _ in range(num_words)]
    return separator.join(words)




def get_expiration_date(minutes: int = 15) -> datetime:
    return datetime.now(timezone.utc) + timedelta(minutes=minutes)