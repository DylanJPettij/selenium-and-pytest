
from selenium import webdriver
from selenium.webdriver.common.by import By
from utilities import getExecutionDuration

def mount() -> webdriver:
    options = webdriver.ChromeOptions()
    options.page_load_strategy = 'eager'
    options.add_argument('--headless')
    driver = webdriver.Chrome(options = options)    
    return driver

def unmount(driver: webdriver) -> None:
    driver.quit()



@getExecutionDuration
def getWeather(driver: webdriver,zipcode) -> str:
    
    try:
        driver.get("https://www.wunderground.com/weather/us/in/{zipcode}".format(zipcode=zipcode))
        element = driver.find_element(By.XPATH, '/html/body/app-root/app-today/one-column-layout/wu-header/sidenav/mat-sidenav-container/mat-sidenav-content/div[2]/section/div[3]/div[1]/div/div[1]/div[1]/lib-city-current-conditions/div/div[2]/div/div/div[2]/lib-display-unit/span/span[1]')
        if(element.text.isdigit() == True):
            return int(element.text)
    except Exception as e:
        print("Error occurred:", e)
        return None
    

@getExecutionDuration
def calculator(x: int, y: int, symbol: str) -> int:   
    
    if type(x) != int or type(y) != int:
        return None

    if y == 0 and symbol == "/":
        print("Error: Division by zero is not allowed.")
        return None
    
    match symbol:
        case "+":
            return x + y
        case "-":
            return x - y
        case "*":
            return x * y
        case "/":
            return x / y
        case _:
            print("Invalid operation symbol.")
            return None
   

def main():
    choice = ""
    symbols = ['+', '-', '*', '/']
    while choice != "4":
        print("1. Get Weather")
        print("2. Use Calculator")
        print("3. Option 3")
        print("4. Exit", end="\n\n")
        choice = input("What would you like to do?: ")
        match choice:
            case "1":
                driver = mount()
                zipcode = input("Enter your zipcode to get the local weather: ")
                if zipcode.isdigit() == False or (len(zipcode) != 5):
                    while zipcode.isdigit() == False or (len(zipcode) != 5):
                        zipcode = input("Enter a correct zipcode: ")
                temp = getWeather(driver, zipcode)
                print(temp)
                unmount(driver)                
            case "2":
                runAgain = True
                while runAgain != False:


                    x = input("Enter first number: ")
                    if x.isdigit() == False:
                        while x.isdigit() == False:
                            print("Invalid input, please enter an integer.")
                            x = input("Enter first number: ")
                    
                    x = int(x)

                    y = input("Enter second number: ")
                    if y.isdigit() == False:
                        while y.isdigit() == False:
                            print("Invalid input, please enter an integer.")
                            y = input("Enter second number: ")

                    y = int(y)
                    
                    symbol = input("Enter operation (+, -, *, /): ")
                    if symbol not in symbols:
                        print("Invalid operation symbol try again.")
                        while symbol not in symbols:
                            symbol = input("Enter operation (+, -, *, /): ")
                            if symbol not in symbols:
                                print("Invalid operation symbol try again.")

                    
                    result = calculator(x,y,symbol)
                    if result is not None:
                        print(f"The result of {x} {symbol} {y} is: {result}", end="\n\n")
                    
                    choice = input("Would you like to perform another calculation? (yes/no): ").strip().lower()
                    if choice not in ["yes","no"]:
                        while choice not in ["yes","no"]:
                            print("Invalid option, please try again.")
                            choice = input("Would you like to perform another calculation? (yes/no): ").strip().lower()
                    if choice == "no":
                        runAgain = False

            case "3":
                print("Option 3 selected.")
            case "4":
                print("Exiting...")           
            case _:
                print("Invalid option, please try again.")
        
       
    

if __name__ == "__main__":
    main()