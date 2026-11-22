# Q1: Coffee Shop - Temperature Exceptions
 
class TooHotCoffeeCupException(Exception):
    """Raised when coffee temperature is 85 or above."""
    def __init__(self):
        super().__init__("Too Hot Coffee Cup")
 
 
class TooColdCoffeeCupException(Exception):
    """Raised when coffee temperature is 65 or below."""
    def __init__(self):
        super().__init__("Too Cold Coffee Cup")
 
 
def serve_coffee(temperature):
    # Standard temperature range: 66 to 84
    if temperature >= 85:
        raise TooHotCoffeeCupException()
    if temperature <= 65:
        raise TooColdCoffeeCupException()
    print(f"Coffee served at {temperature} degrees. Enjoy your coffee!")
 
 
def main():
    try:
        temp = float(input("Enter coffee temperature: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
 
    try:
        serve_coffee(temp)
    except TooHotCoffeeCupException as ex:
        print("Exception:", ex)
    except TooColdCoffeeCupException as ex:
        print("Exception:", ex)
    finally:
        print("Order processed.")
 
 
if __name__ == "__main__":
    main()
