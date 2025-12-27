# Import the custom chatbot class
from ParallelUniverseAI import ParallelUniverseAI

def main():
    # Create a new instance of ParallelUniverseAI
    chatbot = ParallelUniverseAI(name="Parallel Universe AI")

    # Start the chat interaction
    chatbot.interact_with_user()

if __name__ == "__main__":
    # Run the chatbot
    main()