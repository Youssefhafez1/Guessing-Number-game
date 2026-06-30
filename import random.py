import random 
import rich
from rich.console import Console
rich.print("[bold italic]Hello Friend, Welcome to the gussing number game![/bold italic]".center(100))
difficulty_level = Console().input("""[bold] Choose The difficulty Level:
       1 => easy
       2 => intermediate
       3 => hard 
=> """)
if difficulty_level == "easy" :
    attempts_number = 10
    Console().print(f"[bold] You choose {difficulty_level} , playing it safe ha , Your have {attempts_number} attempts")
elif difficulty_level == "intermediate" :
    attempts_number = 7
    Console().print(f"[bold] You choose {difficulty_level} , Great Choice! ,Your have {attempts_number} attempts")
elif difficulty_level == "hard" :
    attempts_number = 5 
    Console().print(f"[bold] You choose {difficulty_level},hmmmmmmm OKAY!!!,Your have {attempts_number} attempts")          
x = random.randint(0,50)
z= int(input("What is your guess ? => "))
while attempts_number > 1 :
    if z != x:
        if z > x:
            rich.print("[red]lowerrrrr![/red]")
            attempts_number -= 1
            Console().print(f"[bold]The left attempts are {attempts_number}")
        if z < x:
            rich.print("[red]higherrrrrr![/red]")
            attempts_number -= 1
            Console().print(f"[bold]The left attempts are {attempts_number}")
        z = int(Console().input("[red]Try Again : [/red]"))
    else:
        rich.print("[green]Correct![/green]")
        Console().print("[bold green]The Game Ends[/bold green]") 
        break
else : Console().print("[red]NO attempts left")


 