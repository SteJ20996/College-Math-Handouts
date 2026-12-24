"""Build Statistics Handout 3."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_a import *
from content_b import part5, part6, part7, part8
from content_c import mixed, summary, answers

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Handout_03_Two_Variable_Data_and_Regression.pdf")


def story(m):
    s = front(m)
    for f in (part1, part2, part3, part4, part5, part6, part7, part8, mixed, summary, answers):
        s += f()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Handout 3  |  Two-Variable Data and Regression",
          "Statistics Handout 3: Two-Variable Data and Regression")
    print("built", out, Marker.registry)
