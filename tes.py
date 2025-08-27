import turtle

t = turtle.Turtle()
t.speed(0)  # Kecepatan maksimal

while True:
    for _ in range(3):  # Segitiga
        t.forward(100)
        t.left(120)
    t.right(10)  # Memutar seluruh gambar sedikit supaya terlihat efek terus bergerak
