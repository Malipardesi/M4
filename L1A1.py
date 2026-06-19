import requests

def get_random_joke():
    """"Fetches a random joke from the Official Joke API."""
    
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    if response.status_code == 200:
        print(f"full jason response: {response.json()}")



        joke = response.json()
        return f"{joke['setup']} - {joke['punchline']}"
    else:
        return "Failed to fetch a joke. Please try again later."
def main():
    
        print("Welcome to the Joke Generator!")
        while True:
            user_input = input("Press Enter to get a joke or type 'exit' to quit: ")
            if user_input.lower() == 'exit':
                print("Goodbye!")
                break
            else:
                print(get_random_joke())
if __name__ == "__main__":
    main()