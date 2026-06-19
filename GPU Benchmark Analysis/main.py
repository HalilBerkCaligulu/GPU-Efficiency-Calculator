from colorama import Fore, init
init(autoreset=True)

firstcheck = False
calculations = []

def ces(a, t):
    return (a / t) * 10

noc = None

while not firstcheck:
    try:
        noc = int(input(Fore.GREEN + "Enter the Number of Calculations: "))
        if noc > 0:
            firstcheck = True

            for i in range(noc):

                while True:
                    try:
                        fps = float(input("Enter Average FPS: "))
                        if fps > 0:
                            break
                        else:
                            print(Fore.RED + "Please enter a number greater than zero")
                    except ValueError:
                        print(Fore.RED + "Please Enter a Valid Number")

                while True:
                    try:
                        temp = float(input("Enter Average Temperature of Your GPU: "))
                        if 100 > temp > 0:
                            break
                        else:
                            print(Fore.RED + "Please enter a number between 0 and 100")
                    except ValueError:
                        print(Fore.RED + "Please Enter a Valid Number")

                score = ces(fps, temp)
                calculations.append(score)

                print(f"{Fore.CYAN}Your Efficiency Score:")
                print(f"{Fore.LIGHTCYAN_EX}{score:.2f}")

        else:
            print(Fore.RED + "Invalid Number")

    except ValueError:
        print(Fore.RED + "Please Enter a Valid Number")


print(f"""
{Fore.BLUE}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Your Efficiency Scores:
{Fore.LIGHTBLUE_EX}{[round(x,2) for x in calculations]}

{Fore.BLUE}Highest Efficiency Score:
{Fore.LIGHTBLUE_EX}{max(calculations):.2f}

{Fore.BLUE}Lowest Efficiency Score:
{Fore.LIGHTBLUE_EX}{min(calculations):.2f}

{Fore.BLUE}Average Efficiency Score:
{Fore.LIGHTBLUE_EX}{sum(calculations)/len(calculations):.2f}

{Fore.BLUE}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
""")

input(Fore.LIGHTYELLOW_EX + "\nPress Enter to Exit")