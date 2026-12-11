#!/usr/bin/env python3
"""Smoothie Recipe Maker - build custom smoothies and estimate calories."""
import argparse

BASES = {"milk": (150, 100), "yogurt": (100, 90), "almond milk": (30, 60),
         "coconut water": (20, 100), "orange juice": (110, 100)}
FRUITS = {"banana": 105, "mango": 100, "strawberry": 50, "blueberry": 80,
          "apple": 95, "pineapple": 80, "peach": 60}
EXTRAS = {"honey": 65, "peanut butter": 95, "oats": 70, "chia seeds": 60,
          "protein powder": 120, "cocoa powder": 12, "spinach": 7}


def build(base, fruits, extras):
    base = base.lower()
    if base not in BASES:
        return f"Unknown base '{base}'. Available: {', '.join(sorted(BASES))}."
    calories, per_100ml = BASES[base]
    lines = [f"\nYour Smoothie (base: {base}, {per_100ml} ml):"]
    total = calories
    for fruit in fruits:
        f = fruit.lower()
        if f in FRUITS:
            total += FRUITS[f]
            lines.append(f"  + {fruit.title()}: {FRUITS[f]} kcal")
        else:
            lines.append(f"  ! Unknown fruit '{fruit}' skipped (try: {', '.join(sorted(FRUITS))})")
    for extra in extras:
        e = extra.lower()
        if e in EXTRAS:
            total += EXTRAS[e]
            lines.append(f"  + {extra.title()}: {EXTRAS[e]} kcal")
        else:
            lines.append(f"  ! Unknown extra '{extra}' skipped (try: {', '.join(sorted(EXTRAS))})")
    lines.append(f"\nEstimated total: {total} kcal")
    if total < 200:
        lines.append("Light and refreshing - great as a snack.")
    elif total < 350:
        lines.append("A balanced smoothie - good for breakfast.")
    else:
        lines.append("A filling meal smoothie - keeps you full for hours.")
    return "\n".join(lines)


def demo():
    print(build("milk", ["banana", "strawberry"], ["honey", "oats"]))
    print(build("yogurt", ["mango"], ["chia seeds"]))


def main():
    ap = argparse.ArgumentParser(description="Build a custom smoothie and estimate calories.")
    ap.add_argument("--base", default="milk", help="Base liquid (default: milk)")
    ap.add_argument("--fruits", nargs="*", default=["banana"], help="Fruits to add")
    ap.add_argument("--extras", nargs="*", default=[], help="Extras to add")
    ap.add_argument("--demo", action="store_true", help="Show demo smoothies")
    ap.add_argument("--list", action="store_true", help="List bases, fruits and extras")
    args = ap.parse_args()
    if args.demo:
        demo()
        return
    if args.list:
        print("Bases: " + ", ".join(sorted(BASES)))
        print("Fruits: " + ", ".join(sorted(FRUITS)))
        print("Extras: " + ", ".join(sorted(EXTRAS)))
        return
    print(build(args.base, args.fruits, args.extras))


if __name__ == "__main__":
    main()
