import sys

def main():
    if len(sys.argv) != 2:
        sys.exit(1)

    try:
        amount = float(sys.argv[1])
        if amount < 0:
            sys.exit(1)
    except ValueError:
        sys.exit(1)

    bitcoin_price = 97845.0243
    result = amount * bitcoin_price
    print(f"${result:,.4f}")

if __name__ == "__main__":
    main()
