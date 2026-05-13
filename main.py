from dottenv import load_dotenv # Load environment variables from .env file
import os 
load_dotenv() # Load the .env file
def main():
    print("Hello from langchain-course!")
    # print(os.environ.get("OPENAI_API_KEY")) # Print the OPENAI_API_KEY environment variable


if __name__ == "__main__":
    main()
