import parse
def main():
    try:
        while True:
            result = input("Provide an input: ")
            if result:
                parse.main(result)
    except KeyboardInterrupt:
        print("Stopped.")