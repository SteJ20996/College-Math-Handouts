"""Build Statistics Midterm 2. Run: HANDOUT_BUILD=/tmp/m2build python3 figures.py && HANDOUT_BUILD=/tmp/m2build python3 build.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exam_q import front, section1, section2
from back import formulas, ztables, ttable, chitable
from answers import answers, credits
from lib import build, Marker

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Midterm_2_Handouts_6-10.pdf")


def story(m):
    s = front(m)
    for f in (section1, section2, formulas, ztables, ttable, chitable, answers, credits):
        s += f()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Midterm Exam 2  |  Handouts 6 to 10", "Statistics Midterm Exam 2 (Handouts 6 to 10)")
    print("built", out, Marker.registry)
