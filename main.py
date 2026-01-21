import os
from dotenv import load_dotenv

load_dotenv()


def main():
    """Main entry point for the agent."""
    print(" LangSmith Agent Demo")
    print(f"LangSmith Tracing: {os.getenv('LANGCHAIN_TRACING_V2')}")
    print(f"Project: {os.getenv('LANGCHAIN_PROJECT')}")


if __name__ == "__main__":
    main()
