"""Build Statistics Handout 10."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_a import *
from content_b import part4, part5, part6
from content_c import part7, part8, part9
try:
    from content_d import mixed, summary, answers, chitable, ttable
    TAIL = (mixed, summary, answers, chitable, ttable)
except ImportError:
    TAIL = ()

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Handout_10_Chi_Square_and_Inference_for_Slope.pdf")


def story(m):
    s = front(m)
    for f in (part1, part2, part3, part4, part5, part6, part7, part8, part9) + TAIL:
        s += f()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Handout 10  |  Chi-Square Tests and Inference for Slope",
          "Statistics Handout 10: Chi-Square Tests and Inference for Slope")
    print("built", out, Marker.registry)
