from frame import *
import part1, part2, part3, answers
story=part1.story_front()+part1.story_part1()+part1.story_part2()+part1.story_part3()+part2.story_part4()+part2.story_part5()+part2.story_part6()+part2.story_part7()+part2.story_part8()+part3.story_mixed()+part3.story_summary()+answers.story_answers()
import sys
out=sys.argv[1] if len(sys.argv)>1 else "Statistics_Handout_01_One_Variable_Data.pdf"
d=Doc(out); d.multiBuild(story)
print("built",out)
