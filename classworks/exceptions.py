def throws() -> None:
    print("throws error")
    raise Exception("This is an exception")



def throw_with_message(message: str) -> None:
   raise ValueError("Message form error")

def main() -> None:
    try:
    #   throws()
        throw_with_message("Custom error message")
    # except:
    #   print("error detected")
    except ValueError as error:
        print(f"Caught an error: {error}")

    except:
        print("Some other error detected")
    finally:
        print("Execution completed")        


# if __name__ == "__main__":
#     main()