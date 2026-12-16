import sys


def hex_to_c_array(hex_str: str, lsb: bool = False) -> str:
    # Clean common separators or 0x prefixes
    cleaned = hex_str.strip().replace("0x", "").replace(":", "").replace(" ", "")
    raw_bytes = bytes.fromhex(cleaned)

    if lsb:
        raw_bytes = raw_bytes[::-1]

    formatted = ", ".join(f"0x{b:02x}" for b in raw_bytes)
    return f"{{ {formatted} }};"


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--lsb"]
    use_lsb = "--lsb" in sys.argv[1:]

    key_input = args[0] if args else input("Enter ChirpStack HEX key: ")
    print(hex_to_c_array(key_input, lsb=use_lsb))
