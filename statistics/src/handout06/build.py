"""Build Statistics Handout 6."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_a import *
from content_b import part5, part6, part7
from content_c import part8, part9, part10
from content_d import mixed, summary, answers

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Handout_06_Random_Variables_Binomial_Geometric.pdf")


def story(m):
    s = front(m)
    for f in (part1, part2, part3, part4, part5, part6, part7, part8, part9, part10, mixed, summary, answers):
        s += f()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Handout 6  |  Random Variables",
          "Statistics Handout 6: Random Variables, Binomial and Geometric Distributions")
    print("built", out, Marker.registry)
