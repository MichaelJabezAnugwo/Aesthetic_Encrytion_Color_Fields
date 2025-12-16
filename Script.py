def setup():
    size(400, 400)
    noStroke()
    text_input = "secrecy is beautiful"

    # Convert each character to ASCII value
    values = [ord(c) for c in text_input]

    # Pad or loop to fill 32 values
    while len(values) < 32:
        values += values

    values = values[:32]

    # Draw a grid of colored squares
    cols = 8
    rows = 4
    w = width / cols
    h = height / rows

    for i in range(rows):
        for j in range(cols):
            idx = (i * cols + j) % len(values)
            r = (values[idx] * 3) % 256
            g = (values[(idx + 1) % len(values)] * 5) % 256
            b = (values[(idx + 2) % len(values)] * 7) % 256
            fill(r, g, b)
            rect(j * w, i * h, w, h)