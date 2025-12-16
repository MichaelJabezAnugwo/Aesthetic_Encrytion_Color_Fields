# Encrypted Color Fields (Processing.py)

**Aesthetic Encryption Series – Experiment 002**

This project explores the intersection of cryptography and visual art by transforming encrypted text into abstract color grids using Processing.py. It’s part of a broader investigation into **aesthetic encryption** — a concept where encrypted data becomes a medium of expression rather than just protection.

---

## Concept

Instead of decoding encrypted data, this sketch **visualizes it** — turning a string of text into a unique, non-reversible color field. Each colored block represents a fragment of the input, creating a visual fingerprint of the message. The goal is to explore how secrecy, identity, and digital language can be experienced visually.

---

## Tools Used

- **Processing.py** – Python mode in [Processing](https://processing.org/)
- **Built-in Python functions** – For character encoding and color mapping
- **No external libraries** – Ensures full compatibility with Processing’s simplified Python environment

---

## Why Processing.py?

We chose **Processing.py** because it offers:
- A visual-first coding environment ideal for creative exploration
- Python syntax, which is beginner-friendly and familiar
- Real-time rendering and easy export of visuals
- A perfect balance between **code and canvas**, allowing us to prototype visual ideas quickly

This makes it ideal for early-stage experiments in generative art and encrypted aesthetics.

---

## 🔢 Why ASCII Instead of `hashlib`?

Originally, we planned to use `hashlib` to generate SHA-256 hashes. However, **Processing.py does not support external Python libraries like `hashlib`**. To stay within its constraints, we used a creative workaround:

- Each character in the input string is converted to its **ASCII value** (e.g., `"A"` → `65`)
- These numeric values are then mapped to RGB color channels using modular arithmetic
- This approach still produces **unique, repeatable, and non-obvious visuals** — aligning with the spirit of encryption, even if not cryptographically secure

This method allows us to treat **text as data**, and **data as color** — a poetic reinterpretation of encryption.

---

## How It Works

1. The input string (e.g., `"secrecy is beautiful"`) is converted into a list of ASCII values.
2. These values are looped and padded to ensure a consistent grid size.
3. Each group of 3 values is mapped to an RGB color.
4. A grid of 8×4 colored rectangles is drawn, each representing a segment of the input.
5. The result is a unique, abstract color field — a visual echo of the encrypted phrase.

---

## 📸 Example Output

![img.png](img.png)

---

## File Structure

aesthetic-encryption-color-fields

├── color_grid.pyde         # Processing.py sketch

├── img.png              # Screenshot of generated visual

├── README.md               # Project description and documentation



---

## How to Run

1. Download and install [Processing](https://processing.org/download/)
2. Launch Processing and switch to **Python mode** (top-right dropdown)
3. Open `color_grid.pyde` in Processing
4. Click **Run** ▶️ to generate the visual
5. Change the `text_input` string to explore different outputs
6. Add `saveFrame("output.png")` to export your visuals

---

## Why This Matters

This experiment is part of a larger effort to reimagine encryption as a **creative act**. By treating encrypted data as a source of visual rhythm and color, we open new ways to experience secrecy, identity, and digital expression.

It’s not about decrypting the message — it’s about **feeling** it.

---

## Related Projects

- [Visual Hash Generator (Bar Chart)](https://github.com/michaeljabezanugwo/aesthetic-encryption-bar-charts)  
  The first experiment in this series, using SHA-256 and matplotlib.

---

## Author

**Michael**  
Cybersecurity Professional & creative coder  

---

## License

MIT License — feel free to remix, expand, or build upon this work.
