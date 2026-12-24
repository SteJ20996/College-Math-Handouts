"""Build Statistics Handout 2."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_a import *
from content_b import part5, part6, part7, part8
from content_c import mixed, summary, appendix, answers

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Handout_02_Normal_Distribution.pdf")


def story(m):
    s = front(m)
    for f in (part1, part2, part3, part4, part5, part6, part7, part8, mixed, summary, appendix, answers):
        s += f()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Handout 2  |  Measuring Position and the Normal Distribution",
          "Statistics Handout 2: Measuring Position and the Normal Distribution")
    print("built", out, Marker.registry)
