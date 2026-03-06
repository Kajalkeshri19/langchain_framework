# from agents.basic_agent import create_agent
# from utils.logger import setup_logger
#
# logger = setup_logger()
# agent = create_agent()
#
# def run_cli():
#     print("LangChain CLI - type 'exit' to quit")
#     while True:
#         user_input = input("You: ")
#         if user_input.lower() == "exit":
#             break
#         try:
#             response = agent.invoke({"input": user_input})
#             print(f"Agent: {response}")
#         except Exception as e:
#             logger.error(f"Error: {e}")
#
# if __name__ == "__main__":
#     run_cli()

from agents.basic_agent import create_agent

if __name__ == "__main__":
    agent = create_agent()

    # Assign a static session_id (you can generate or manage this per user/session)
    session_id = "user-session-1"

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break

        try:
            # Now passing both input and config with session_id for memory
            response = agent.invoke(
                {"input": user_input, "chat_history": []},
                config={"configurable": {"session_id": session_id}}
            )
            print(f"\nAgent: {response}\n")
        except Exception as e:
            print(f"Error: {e}")
