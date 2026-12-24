"""Build the Statistics Final Exam. Run: python3 figures.py && python3 build.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import build, Marker
from content_q import cover, section1, section2
from tables import formula_sheet, table_a, table_b, table_c
from content_k import section_key, scoring, credits

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Statistics_Final_Exam_Handouts_1-10.pdf")


def story(m):
    s = cover(m)
    for f in (section1, section2, formula_sheet, table_a, table_b, table_c, section_key, scoring, credits):
        s += f()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    build(out, story, "Statistics Final Exam  |  Handouts 1\u201310", "Statistics Final Exam: Handouts 1-10")
    print("built", out, Marker.registry)
