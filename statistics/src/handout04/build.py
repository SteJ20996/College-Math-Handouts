"""Build Statistics Handout 4."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_a import *
from content_b import part5, part6, part7, part8, part9
from content_c import mixed, summary, answers
from content_a import appendix

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Handout_04_Collecting_Data.pdf")


def story(m):
    s = front(m)
    for f in (part1, part2, part3, part4, part5, part6, part7, part8, part9, mixed, summary, appendix, answers):
        s += f()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Handout 4  |  Collecting Data", "Statistics Handout 4: Collecting Data")
    print("built", out, Marker.registry)
