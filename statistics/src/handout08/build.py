"""Build Statistics Handout 8."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_a import *
from content_b import part4, part5, part6
from content_c import part7, part8, part9
from content_d import mixed, summary, answers

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Handout_08_Inference_for_Proportions.pdf")


def story(m):
    s = front(m)
    for f in (part1, part2, part3, part4, part5, part6, part7, part8, part9, mixed, summary, answers):
        s += f()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Handout 8  |  Inference for Proportions",
          "Statistics Handout 8: Inference for Proportions")
    print("built", out, Marker.registry)
