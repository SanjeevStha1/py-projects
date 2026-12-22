import random

def check_guess(num,ans):
    if num == ans:
        return 0 # same
    elif num < ans:
        return 1 # higher
    else:
        return -1 #lower
def main():
    ans = random.randint(1,1000)
    count = 0
    while True:
        try:
            num = int(input("Guess (1-1000): "))
            if 1<=num<=1000:
                result = check_guess(num,ans)
                count +=1
                if result == 0:
                    print(f"Correct in {count} tries.")
                    break
                elif result == -1:
                    print("Lower")
                else:
                    print("Higher")
            else:
                print("Guess between 1 and 1000.")
                continue        
        except ValueError:
            print("Enter an integer value.")

if __name__ == "__main__":
    main()