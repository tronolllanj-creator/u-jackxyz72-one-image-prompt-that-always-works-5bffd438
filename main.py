import os

TEXT = "[subject] at golden hour, side-lit 35mm lens low angle, one long shadow across the foreground\none long shadow across the foreground"

def main():
    content = f'{TEXT}{chr(10)}'
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Invalid content length or content")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception:
        pass
    print(out_path)
    print(len(content))

if __name__ == "__main__":
    main()
