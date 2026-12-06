"""Currency Converter — by Shabd Vyas. Uses exchangerate.host free API."""
import json, sys, urllib.request

def convert(amount, from_cur, to_cur):
    url = f"https://api.exchangerate.host/convert?from={from_cur}&to={to_cur}&amount={amount}"
    with urllib.request.urlopen(url) as r:
        data = json.load(r)
    print(f"{amount} {from_cur} = {data['result']:.2f} {to_cur}")

if __name__ == "__main__":
    if len(sys.argv) >= 4:
        convert(float(sys.argv[1]), sys.argv[2].upper(), sys.argv[3].upper())
    else:
        print("Usage: python currency.py 100 USD INR")
