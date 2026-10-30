# import logging

# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s %(levelname)s %(name)s: %(message)s",
#     datefmt="%Y-%m-%d %H:%M:%S",
# )
# log = logging.getLogger("app")

# log.info("starting")
# try:
#     1 / 0
# except ZeroDivisionError:
#     log.exception("calculation failed")
# log.info("done")


# validation

def get_age(age):
    if not isinstance(age, int):
        raise ValueError("Age is not a number")
    
    if not 0 <= age <= 120:
        raise ValueError("The number must be between 0 and 120")

    return age * 2


print(get_age(36))


# try and except

def get_value():
    try:
        value = int(input("Enter a value: "))
    except ValueError as error:
        print("Enter a number", error)
    else:
        print(value * 2)
    finally:
        print("Operation Completed")


if __name__ == "__main__":
    get_value()


with open("file.txt", encoding="utf-8") as file:
    file.append("hello world")

