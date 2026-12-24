"""Build Statistics Midterm 1 (handouts 1-5)."""
import sys, os
os.environ.setdefault("HANDOUT_BUILD", "/tmp/midterm1_build")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures
figures.all_figs()
from exam_c import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Midterm_1_Handouts_1-5.pdf")


def story(m):
    return cover(m) + section1() + section2() + reference() + answers() + sources()


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Midterm Exam 1  |  Handouts 1\u20135", "Statistics Midterm Exam 1: Handouts 1-5")
    print("built", out, Marker.registry)
