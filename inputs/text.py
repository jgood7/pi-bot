import parse
def main():
    try:
        while True:
            result = input("Provide an input: ").strip()
            if not result:
                continue
            if result=="quit":
                print("Exiting")
                break
            parse.main(result)
    except KeyboardInterrupt:
        print("Stopped.")