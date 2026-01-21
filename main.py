import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from tools import calculator, note_taker, note_reader


load_dotenv()


def create_agent():
    """create and congiguring the agent"""

    LLM = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        temperature=0.7,
        api_key=os.getenv("GEMINI_API_KEY"),
    )

    tools = [calculator, note_taker, note_reader]

    prompt = ChatPromptTemplate.from_meesages(
        [
            (
                "system",
                f"You are a helpful assistant with access to the tools provided. Tools: {tools}. use the appropriate tool when needed to help the user.",
                ("human", "{user_input}"),
                ("placeholder", "{agent_scratchpad}"),
            )
        ]
    )

    agent = create_tool_calling_agent(LLM, tools, prompt)
    agent_executer = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=5,
    )

    return agent_executer


def main():
    """Main entry point for the agent."""
    print(" LangSmith Agent Demo")
    print(f"LangSmith Tracing: {os.getenv('LANGCHAIN_TRACING_V2')}")
    print(f"Project: {os.getenv('LANGCHAIN_PROJECT')}")

    agent_client = create_agent()
    test_queries = [
        "Calculate 25 * 4 + 10",
        "Save a note: 'Meeting with team at 3pm tomorrow'",
        "Save another note: 'Buy groceries: milk, eggs, bread'",
        "Read all my notes",
        "Calculate the square of 12",
    ]

    for i, query in enumerate(test_queries, 1):
        print(f"\n{'=' * 60}")
        print(f"🔍 Query {i}: {query}")
        print("=" * 60)

        try:
            result = agent_client.invoke({"input": query})
            print(f"\n ANSWER:\n{result['output']}")
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")

    print("✨ Check LangSmith dashboard for traces!")
    print(f" https://smith.langchain.com")
    print(f"\n{'=' * 60}")
    print(f" Project: {os.getenv('LANGCHAIN_PROJECT')}")


if __name__ == "__main__":
    main()
