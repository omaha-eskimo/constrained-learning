#!/usr/bin/env python3
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
CARDS_PATH = BASE / "cards.json"
LEDGER_PATH = BASE / "ledger.json"


def load_json(path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_cards():
    return load_json(CARDS_PATH, {})


def load_ledger():
    return load_json(LEDGER_PATH, {})


def save_cards(cards):
    save_json(CARDS_PATH, cards)


def save_ledger(ledger):
    save_json(LEDGER_PATH, ledger)


def ensure_card_exists(cards, card_id):
    if card_id not in cards:
        print(f"Card not found: {card_id}")
        sys.exit(1)


def list_cards():
    cards = load_cards()
    ledger = load_ledger()
    if not cards:
        print("No cards yet.")
        return
    print("Cards:")
    for card_id, info in cards.items():
        balance = ledger.get(card_id, 0)
        print(f"- {card_id}: owner={info.get('owner')} role={info.get('role')} balance={balance}")


def tap_card(card_id):
    cards = load_cards()
    ledger = load_ledger()
    ensure_card_exists(cards, card_id)
    info = cards[card_id]
    balance = ledger.get(card_id, 0)

    print(f"Tapped: {card_id}")
    print(f"Owner: {info.get('owner')}")
    print(f"Role: {info.get('role')}")

    if info.get("role") == "parent":
        print("Action: BOTH LEDs")
        return

    if balance <= 0:
        print("Action: BLOCKED (balance = 0)")
        return

    if card_id == "blue-card":
        print("Action: GREEN LED")
    elif card_id == "red-card":
        print("Action: RED LED")
    else:
        print("Action: UNKNOWN / ERROR")


def add_card(card_id, owner):
    cards = load_cards()
    ledger = load_ledger()
    if card_id in cards:
        print(f"Card already exists: {card_id}")
        sys.exit(1)
    cards[card_id] = {"owner": owner, "role": "guest"}
    ledger[card_id] = 0
    save_cards(cards)
    save_ledger(ledger)
    print(f"Added card: {card_id} for {owner}")


def set_balance(card_id, amount):
    cards = load_cards()
    ledger = load_ledger()
    ensure_card_exists(cards, card_id)
    ledger[card_id] = amount
    save_ledger(ledger)
    print(f"Set balance for {card_id} to {amount}")


def charge(card_id, amount):
    cards = load_cards()
    ledger = load_ledger()
    ensure_card_exists(cards, card_id)
    current = ledger.get(card_id, 0)
    new = current - amount
    if new < 0:
        new = 0
    ledger[card_id] = new
    save_ledger(ledger)
    print(f"Charged {amount} from {card_id}. New balance: {new}")


def deposit(card_id, amount):
    cards = load_cards()
    ledger = load_ledger()
    ensure_card_exists(cards, card_id)
    current = ledger.get(card_id, 0)
    new = current + amount
    ledger[card_id] = new
    save_ledger(ledger)
    print(f"Deposited {amount} to {card_id}. New balance: {new}")


def usage():
    print("Commands:")
    print("  python simulator.py list")
    print("  python simulator.py tap <card_id>")
    print("  python simulator.py add-card <card_id> <owner>")
    print("  python simulator.py set-balance <card_id> <amount>")
    print("  python simulator.py charge <card_id> <amount>")
    print("  python simulator.py deposit <card_id> <amount>")


def main():
    args = sys.argv[1:]
    if not args:
        usage()
        return

    cmd = args[0]
    if cmd == "list":
        list_cards()
    elif cmd == "tap" and len(args) == 2:
        tap_card(args[1])
    elif cmd == "add-card" and len(args) == 3:
        add_card(args[1], args[2])
    elif cmd == "set-balance" and len(args) == 3:
        set_balance(args[1], int(args[2]))
    elif cmd == "charge" and len(args) == 3:
        charge(args[1], int(args[2]))
    elif cmd == "deposit" and len(args) == 3:
        deposit(args[1], int(args[2]))
    else:
        usage()


if __name__ == "__main__":
    main()
