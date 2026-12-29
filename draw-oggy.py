import math
import turtle

BLUE_MAIN = "#46A8E8"
BLUE_DARK = "#2B7BB9"
CREAM = "#FFEAD6"
PINK = "#FF9EBB"
RED = "#E63946"
GREEN = "#2ECC71"
INK = "#1B2432"


def setup_screen():
    screen = turtle.Screen()
    screen.setup(width=920, height=740)
    screen.bgcolor("#F8FAFC")
    screen.title("Oggy - Clean Step-by-Step Turtle Drawing")
    screen.tracer(1, 10)
    return screen


def make_pen(speed=5, size=3, color=INK):
    t = turtle.Turtle()
    t.speed(speed)
    t.pensize(size)
    t.color(color)
    t.hideturtle()
    return t


def cubic_bezier(p0, p1, p2, p3, steps=24):
    pts = []
    for i in range(steps + 1):
        u = i / steps
        inv = 1.0 - u
        x = (
            (inv**3) * p0[0]
            + 3 * (inv**2) * u * p1[0]
            + 3 * inv * (u**2) * p2[0]
            + (u**3) * p3[0]
        )
        y = (
            (inv**3) * p0[1]
            + 3 * (inv**2) * u * p1[1]
            + 3 * inv * (u**2) * p2[1]
            + (u**3) * p3[1]
        )
        pts.append((x, y))
    return pts


def trace_segments(t, segments, fill_color=None, close_path=True):
    all_pts = []
    for p0, p1, p2, p3, steps in segments:
        seg = cubic_bezier(p0, p1, p2, p3, steps=steps)
        if all_pts:
            all_pts.extend(seg[1:])
        else:
            all_pts.extend(seg)

    if close_path and all_pts and all_pts[0] != all_pts[-1]:
        all_pts.append(all_pts[0])

    t.penup()
    t.goto(all_pts[0])
    t.pendown()
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for pt in all_pts[1:]:
        t.goto(pt)
    if fill_color:
        t.end_fill()


def draw_filled_circle(t, cx, cy, r, fill_color, border_color=INK, size=2.5):
    t.pensize(size)
    t.color(border_color, fill_color)
    t.penup()
    t.goto(cx, cy - r)
    t.setheading(0)
    t.pendown()
    t.begin_fill()
    t.circle(r)
    t.end_fill()


def draw_oggy():
    screen = setup_screen()
    t = make_pen(speed=5, size=3, color=INK)

    # ১. লেজ (শরীরের পেছনে আগে আঁকা, যাতে সংযোগ পরিষ্কার থাকে)
    t.pensize(5)
    t.color(BLUE_MAIN)
    tail_pts = cubic_bezier(
        (72, -155), (145, -185), (175, -110), (138, -75), steps=28
    )
    t.penup()
    t.goto(tail_pts[0])
    t.pendown()
    for pt in tail_pts[1:]:
        t.goto(pt)

    # ২. শরীর + পা + হাতের একটানা কন্ট্যুর
    t.pensize(3.2)
    t.color(INK)
    body_segments = [
        # ডান পা থেকে নিচের বডি
        ((62, -210), (86, -245), (38, -262), (18, -238), 16),
        # মাঝের নিচ থেকে বাম পা
        ((18, -238), (0, -228), (-18, -228), (-34, -240), 12),
        ((-34, -240), (-64, -264), (-96, -238), (-74, -205), 16),
        # বাম পাশের শরীর থেকে বাম হাত
        ((-74, -205), (-98, -165), (-95, -120), (-138, -112), 18),
        ((-138, -112), (-166, -106), (-164, -74), (-128, -78), 16),
        ((-128, -78), (-96, -82), (-82, -96), (-68, -78), 14),
        # কাঁধ ঘুরে ডান হাত
        ((-68, -78), (-20, -78), (38, -78), (76, -82), 16),
        ((76, -82), (114, -86), (145, -96), (156, -118), 16),
        ((156, -118), (164, -138), (134, -148), (104, -136), 16),
        ((104, -136), (86, -168), (78, -192), (62, -210), 14),
    ]
    trace_segments(t, body_segments, fill_color=BLUE_MAIN, close_path=True)

    # ৩. পেটের হালকা অংশ
    belly_segments = [
        ((0, -215), (-52, -215), (-58, -132), (0, -126), 22),
        ((0, -126), (58, -132), (52, -215), (0, -215), 22),
    ]
    trace_segments(t, belly_segments, fill_color=CREAM, close_path=True)

    # ৪. মাথা ও কান (একটানা কন্ট্যুর—আলাদা ভেসে থাকা ডিম্বাকৃতি নয়)
    head_segments = [
        # বাম কান
        ((-78, 52), (-118, 128), (-106, 178), (-82, 176), 20),
        ((-82, 176), (-64, 174), (-54, 118), (-44, 92), 18),
        # মাথার ওপর থেকে ডান কান
        ((-44, 92), (-10, 108), (24, 108), (54, 92), 18),
        ((54, 92), (64, 128), (74, 176), (94, 178), 20),
        ((94, 178), (118, 178), (122, 124), (86, 54), 20),
        # ডান গাল ও চিবুক
        ((86, 54), (128, 16), (118, -58), (68, -82), 22),
        ((68, -82), (28, -98), (-28, -98), (-68, -82), 20),
        # বাম গাল
        ((-68, -82), (-118, -58), (-128, 16), (-78, 52), 22),
    ]
    trace_segments(t, head_segments, fill_color=BLUE_MAIN, close_path=True)

    # ৫. কানের ভেতরের গোলাপি অংশ
    left_ear_inner = [
        ((-80, 74), (-102, 128), (-94, 162), (-82, 162), 14),
        ((-82, 162), (-70, 162), (-64, 118), (-80, 74), 14),
    ]
    trace_segments(t, left_ear_inner, fill_color=PINK, close_path=True)

    right_ear_inner = [
        ((86, 74), (72, 118), (78, 162), (92, 162), 14),
        ((92, 162), (104, 162), (106, 126), (86, 74), 14),
    ]
    trace_segments(t, right_ear_inner, fill_color=PINK, close_path=True)

    # ৬. চোখ (সাদা অংশ, সবুজ আইরিস, কালো পিউপিল, সাদা ঝিলিক)
    for ex in (-38, 38):
        eye_segments = [
            ((ex - 28, 22), (ex - 30, 68), (ex + 30, 68), (ex + 28, 22), 18),
            ((ex + 28, 22), (ex + 26, -18), (ex - 26, -18), (ex - 28, 22), 18),
        ]
        trace_segments(t, eye_segments, fill_color="#FFFFFF", close_path=True)
        draw_filled_circle(t, ex, 24, 15, GREEN, size=2.2)
        draw_filled_circle(t, ex, 24, 7, "#111111", size=1.5)
        draw_filled_circle(t, ex - 5, 33, 3.5, "#FFFFFF", border_color="#FFFFFF", size=1)

    # ৭. নাক
    nose_segments = [
        ((-24, 4), (-22, 26), (22, 26), (24, 4), 14),
        ((24, 4), (22, -16), (-22, -16), (-24, 4), 14),
    ]
    trace_segments(t, nose_segments, fill_color=RED, close_path=True)

    # ৮. হাসিমুখ
    t.pensize(3.2)
    t.color(INK)
    mouth_pts = cubic_bezier(
        (-54, -34), (-26, -68), (26, -68), (54, -34), steps=24
    )
    t.penup()
    t.goto(mouth_pts[0])
    t.pendown()
    for pt in mouth_pts[1:]:
        t.goto(pt)

    # ৯. গোঁফ
    t.pensize(2.4)
    for side in (-1, 1):
        for y0, y1 in ((-14, -8), (-28, -26), (-42, -46)):
            t.penup()
            t.goto(side * 42, y0)
            t.pendown()
            t.goto(side * 96, y1)

    screen.mainloop()


if __name__ == "__main__":
    draw_oggy()