import random

def get_random_quote():
    quotes = [
        ("Just do it. -Nike")
        ("I would if I could, but I can't so I won't. -The little engine")
        ("We're talking about practice? -Allen Iverson")
        ("Your talent for perception is staggering, Captain Hastings. -Hercule Poirot")
        ("Listen, if you didn't know you're scammed, you're too fucking dumb to keep this job. If you did know, you're in on it. Either way you're out -Ace Rothstein")
        ("You're the all-singing, all-dancing crap of the world -Tyler Durden")
        ("Leave the gun, take the cannolis. -Peter Clemenza")
        ("It rubs the lotion on its skin or else it gets the hose again. -Buffalo Bill")
        ("Well I'm all broken up about that man's rights. -Harry Callahan")
        ("Look at that big ol' grizzly bear. -Royal Tennenbaum")
 ]

    quote, author = random.choice(quotes)
    print(f'"{quote}" - {author}') 

if __name__ == "__main__":
    get_random_quote()


  