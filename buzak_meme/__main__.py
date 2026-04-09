from pathlib import Path

from .random_meme import get_random_meme

if __name__ == "__main__":
    meme = get_random_meme()
    meme.save_meme(Path("buzak.jpg"))
