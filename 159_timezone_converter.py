"""
Project 159: World Time Zone Offset Calculator
Concepts: datetime, timezone, timedelta, world time calculation.
"""
from datetime import datetime, timezone, timedelta

OFFSETS = {
    "UTC": 0,
    "London (GMT)": 0,
    "Paris (CET)": 1,
    "Dubai (GST)": 4,
    "New Delhi (IST)": 5.5,
    "Tokyo (JST)": 9,
    "Sydney (AEST)": 10,
    "New York (EST)": -5,
    "San Francisco (PST)": -8
}

def main():
    print("=== WORLD TIME ZONE CONVERTER ===")
    utc_now = datetime.now(timezone.utc)
    print(f"Current UTC Time: {utc_now.strftime('%Y-%m-%d %H:%M:%S')}\n")

    print(f"{'City / Zone':<22} | {'Time':<20} | {'UTC Offset'}")
    print("-" * 55)
    for city, offset in OFFSETS.items():
        local_time = utc_now + timedelta(hours=offset)
        sign = "+" if offset >= 0 else ""
        print(f"{city:<22} | {local_time.strftime('%H:%M:%S (%b %d)'):<20} | UTC {sign}{offset}h")

if __name__ == "__main__":
    main()
