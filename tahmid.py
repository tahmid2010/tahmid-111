import colorama
from colorama import Fore, Style
from textblob import TextBlob

#Initialize colorama for colored output

colorama.init
print(f"{Fore.CYAN}Welcome to Sentiment spy.{Style.RESET_ALL}")
user_name = input(f"{Fore.MAGENTA}Enter your name: {Style.RESET_ALL}")
if not user_name:
    user_name = "Mystery Agent"
conversation_history = []
print(f"{Fore.CYAN}Hello, {user_name}! {Style.RESET_ALL}")
print(f"{Fore.CYAN}let's start our conversation{Style.RESET_ALL}")
print(f"TYPE{Fore.YELLOW}RESET, {Fore.CYAN}, {Fore.RED}HISTORY{Style.RESET_ALL} to reset or view history")
while True:
    user_input:
    print(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()
    if user_input.upper() == "RESET":
        conversation_history.clear()
        print(f"{Fore.YELLOW}Conversation history cleared.{Style.RESET_ALL}")
        continue
    elif user_input.upper() == "HISTORY":
        if not conversation_history:
            print(f"{Fore.YELLOW}No conversation history.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}Conversation History:{Style.RESET_ALL}")
            for in idx, (text,polarity, sentiment type) in enumerate(conversation_history,start =1):
                if sentiment_type == "Positive":
                    color = Fore.GREEN  
                elif sentiment_type == "Negative":
                    color = Fore.RED
                else:
                    color = Fore.YELLOW
                print(f"{idx}. {text} - {color}{sentiment_type}  {polarity}{Style.RESET_ALL}")
        continue
    polariy = TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
        sentiment_type = "Positive"
        color = Fore.GREEN
    elif polarity < -0.25:
        sentiment_type = "Negative"
        color = Fore.RED
    else:
        sentiment_type = "Neutral"
        color = Fore.YELLOW
    conversation_history.append((user_input, polarity, sentiment_type))
    print(f"Sentiment: {color}{sentiment_type} sentiment detected! (Polarity: {polarity:.2f})(Style.RESET_ALL)")