import os

from dotenv import load_dotenv

load_dotenv()


def print_hi(name):
    print(f"Hi, {name}")
    print(os.getenv("OPENAI_API_KEY"))


if __name__ == "__main__":
    print_hi("PyCharm")
