from frame import *
import figs
from data import *
def A(num,text): return P(f"<b>{num}</b>&nbsp;&nbsp;{text}","item")
def story_answers():
    s=[PageBreak(),P("Answers with Steps","h1")]
    s+=[P("Checkpoint 1","h2"),
        A("1.1","(a) categorical; (b) quantitative, discrete; (c) quantitative, continuous; (d) categorical (a zip code is a label; its average means nothing); "
                "(e) categorical; (f) quantitative, continuous."),
        A("1.2","(a) All 5,000 batteries made that day. (b) The 50 batteries tested. (c) A statistic, because 18.2 hours describes the sample of 50 batteries, not all 5,000."),
        A("1.3","(a) Parameter: it uses all 15 players, the whole group. (b) Statistic: it comes from a sample of 1,000 adults. "
                "(c) Parameter: every car on Monday was counted, and Monday's cars are the whole group of interest."),
        A("1.4","Categorical. The answers are groups (ordered categories), not single numbers, so we cannot average them. The underlying time is quantitative, but the way it is recorded turns it into categories."),
        A("1.5","(a) The 30 cities. (b) 4 variables: state, population, average January temperature, has a subway. (c) State and “has a subway” are categorical. (Population and temperature are quantitative.)")]
    s+=[P("Checkpoint 2","h2"),
        A("2.1","(a) {{40-14-10-6=10}} chose Grapes. (b) Apple {{\\dfrac{14}{40}=0.35}}, Banana {{\\dfrac{10}{40}=0.25}}, Orange {{\\dfrac{6}{40}=0.15}}, Grapes {{\\dfrac{10}{40}=0.25}}; the sum is 1. "
                "(c) Yes. Each student chose exactly one fruit, so the categories make up one whole (100%)."),
        A("2.2","No. Students could choose more than one app, so the categories do not form one whole (the percents add to 170%, not 100%). Use a bar chart with one bar per app showing the percent of students who use it."),
        A("2.3","(a) White (0.30). (b) {{0.10\\times 200=20}} red cars. (c) {{1-(0.30+0.25+0.20)=0.25}}, so 25%. (d) Black: {{0.25\\times 200=50}}; blue: {{0.10\\times 200=20}}; {{50-20=30}} more black cars."),
        A("2.4","(a) The vertical axis starts at 46, not 0, so the small difference looks huge. "
                "(b) {{\\dfrac{52-48}{48}=\\dfrac{4}{48}\\approx 0.083}}, so Store B's sales are only about 8.3% higher. (c) Start the vertical axis at 0.")]
    s+=[P("Checkpoint 3","h2"),
        A("3.1","(a) See the dotplot below. (b) Four students have 2 siblings, one has 3 and one has 4, so 6 students. "
                "(c) The data pile up on the left (0 to 2), with a tail to the right. (This shape is called skewed right; see Part 4.)")]
    s+=Fig(figs.fig_ans_sib(),TW*0.55)
    s+=[A("3.2","(a) Stemplot below. (b) Six students (81, 81, 84, 86, 88, 89). (c) 59 stands a bit apart: the next lowest score is 67.")]
    s+=Stem([("5","9"),("6","7"),("7","2 5 8"),("8","1 1 4 6 8 9"),("9","0 3 5 8")],"8 | 4 means a score of 84")
    s+=[A("3.3","(a) With ordinary stems there would be only four stems (5, 6, 7, 8), and the stems 6 and 7 would each hold 9 or 8 leaves, so the shape is hard to see. "
                "(b) Split stems (leaves 0–4 on the first row, 5–9 on the second):")]
    s+=Stem([("5","8"),("6","1 2 3 4"),("6","6 7 7 8 9"),("7","0 1 2 2 4"),("7","5 7 9"),("8","2"),("8","6")],"7 | 4 means 74 beats per minute")
    s+=[P("The distribution is roughly symmetric with a single peak in the late 60s and early 70s.","sub"),
        A("3.4","(a) The frequency table:")]
    edges=list(range(140,221,10)); cnt=[sum(1 for x in apples if a<=x<a+10) for a in edges[:-1]]
    s+=Tbl([["Weight (g)"]+[f"{a} to<br/>&lt;{a+10}" for a in edges[:-1]]+["Total"],["Frequency"]+[str(c) for c in cnt]+[str(sum(cnt))]],colw=[64]+[48]*8+[38])
    s+=[P("(b) The histogram is shown below. (c) The 13th value is 174 g. The counts so far are {{1+3+5=9}} before 170, and {{9+7=16}} up to 180, so the 13th value is in the bin 170 to &lt;180. "
          "The distribution is roughly symmetric (perhaps slightly skewed right).","sub")]
    s+=Fig(figs.fig_ans_apples(),TW*0.62)
    s+=[A("3.5","(a) {{3+7+11+9+6+3+1=40}} runners. (b) 40 or older: {{6+3+1=10}} runners; {{\\dfrac{10}{40}=0.25}}, so 25%. "
                "(c) The median is between the 20th and 21st ages. Counting up: {{3}}, then {{3+7=10}}, then {{10+11=21}}. So both the 20th and 21st values are in the bin 30 to &lt;35. "
                "(d) No. We only know that the oldest runner is at least 50 and younger than 55; a histogram does not show exact values.")]
    s+=[P("Checkpoint 4","h2"),
        A("4.1","(a) Skewed left: most scores are high, with a few low scores. (b) Skewed right: most incomes are moderate, with a few very large incomes. "
                "(c) Roughly symmetric: most heights are near the middle, with fewer very short or very tall women. (d) Roughly uniform: each digit 0–9 is about equally likely. "
                "(e) Bimodal: one peak for the children's heights and one for the adults' heights."),
        A("4.2","Skew is named for the long tail, not for where most data are. Most data are on the left and the long tail goes to the right, "
                "so the correct sentence is: “The distribution is skewed right, because it has a long tail to the right.”"),
        A("4.3","<b>Shape:</b> apart from one very low value, roughly symmetric (slightly skewed left) with a single peak at 8 hours; most values are between 5.5 and 9.5 hours. "
                "<b>Outliers:</b> 3 hours looks like an outlier, with a clear gap between 3 and 5.5 hours. "
                "<b>Center:</b> the 13th value is 7.5, so the median is 7.5 hours. "
                "<b>Spread:</b> the values go from 3 to 9.5 hours, a range of 6.5 hours (5.5 to 9.5 without the outlier). "
                "<b>Context:</b> a typical student slept about 7.5 hours last night, and one student slept only 3 hours. "
                "(Check with Part 7: Q1 = 6.75, Q3 = 8.25, IQR = 1.5, lower fence = 4.5, so 3 is an outlier.)")]

    s+=[P("Checkpoint 5","h2"),
        A("5.1","Sum {{=48}}, so {{\\bar{x}=\\dfrac{48}{8}=6}}. Ordered: 2, 3, 5, 6, 7, 7, 9, 9. Median {{=\\dfrac{6+7}{2}=6.5}}."),
        A("5.2","The total of all five is {{5\\times 82=410}}. The four known scores add to {{78+85+90+74=327}}. The fifth score is {{410-327=83}}."),
        A("5.3","The median stays 40, because the order of the middle values does not change. The sum grows by {{600-60=540}}, so the mean grows by {{\\dfrac{540}{9}=60}}."),
        A("5.4","(a) The mean (the few very high salaries pull it up). (b) The mean, because it is larger. (c) The median, because it is resistant to the very high salaries."),
        A("5.5","Total points: Class A {{20\\times 75=1500}}, Class B {{30\\times 80=2400}}. Mean {{=\\dfrac{1500+2400}{50}=\\dfrac{3900}{50}=78}}. "
                "It is not 77.5 because the classes have different sizes: Class B has more students, so it counts more.")]
    s+=[P("Checkpoint 6","h2"),
        A("6.1","Ordered: 9, 12, 15, 16, 18, 20, 22, 25, 27, 30. Range {{=30-9=21}}. Median {{=\\dfrac{18+20}{2}=19}}. "
                "Lower half 9, 12, 15, 16, 18 gives {{\\mathrm{Q1}=15}}; upper half 20, 22, 25, 27, 30 gives {{\\mathrm{Q3}=25}}. IQR {{=25-15=10}}."),
        A("6.2","(a) No. It is a square root of a sum of squares, so it is never negative. (b) Only when all the values are the same. "
                "(c) The commute times typically differ from the mean of 24 minutes by about 6.2 minutes."),
        A("6.3","{{\\bar{x}=\\dfrac{30}{6}=5}}. The table:")]
    rows=[["{{x}}","{{x-\\bar{x}}}","{{(x-\\bar{x})^{2}}}"]]+[[str(x),(f"{x-5:+d}" if x!=5 else "0").replace("-","−"),str((x-5)**2)] for x in p62]+[["<b>Sum</b>","<b>0</b>","<b>24</b>"]]
    s+=Tbl(rows,colw=[70,90,110])
    s+=[P("{{s^{2}=\\dfrac{24}{6-1}=4.8}}, so {{s=\\sqrt{4.8}\\approx 2.19}}.","sub"),
        A("6.4","A has the smallest standard deviation (all values equal), then B, then C (two values far from the mean). Check (all three means are 10): "
                "A: {{s=0}}. B: deviations −2, −1, 1, 2, {{s=\\sqrt{\\dfrac{4+1+1+4}{3}}=\\sqrt{\\dfrac{10}{3}}\\approx 1.83}}. "
                "C: deviations −9, 0, 0, 9, {{s=\\sqrt{\\dfrac{81+0+0+81}{3}}=\\sqrt{54}\\approx 7.35}}."),
        A("6.5","One answer: 5, 10, 10, 10, 10, 10, 15. Mean {{=\\dfrac{70}{7}=10}}; range {{=15-5=10}}; "
                "lower half 5, 10, 10 gives {{\\mathrm{Q1}=10}}, upper half 10, 10, 15 gives {{\\mathrm{Q3}=10}}, so IQR {{=0}}. "
                "(Interesting: with IQR 0 both fences are 10, so 5 and 15 count as outliers by the 1.5 × IQR rule.)")]
    s+=[P("Checkpoint 7","h2"),
        A("7.1","IQR {{=10}} and {{1.5\\times 10=15}}. Fences: {{20-15=5}} and {{30+15=45}}. The largest value that is not an outlier is 45 and the smallest is 5 (values exactly on a fence are not outliers).")]
    s+=[A("7.2","(a) Median 31 years; range {{67-18=49}} years; IQR {{42-25=17}} years. (b) About 25% (Q3 = 42 has about 75% of the data at or below it). "
                "(c) {{1.5\\times 17=25.5}}, upper fence {{42+25.5=67.5}}. Since 67 is not greater than 67.5, it is <b>not</b> an outlier. "
                "(d) No. A boxplot shows only the five-number summary, not the mean."),
        A("7.3","(a) IQR {{=50-30=20}}, {{1.5\\times 20=30}}. Fences: {{30-30=0}} and {{50+30=80}}. The maximum 120 is above 80, so there is at least one outlier, and 120 is one. "
                "The minimum 10 is above 0, so there are no low outliers. (Other values between 50 and 120 might also be above 80; we cannot tell from the summary.) "
                "(b) Between Q1 = 30 and Q3 = 50."),
        A("7.4","(a) {{n=10}}. Median {{=\\dfrac{20+21}{2}=20.5}}. Lower half 12, 15, 17, 18, 20 gives {{\\mathrm{Q1}=17}}; upper half 21, 23, 24, 26, 40 gives {{\\mathrm{Q3}=24}}. "
                "Summary: 12, 17, 20.5, 24, 40. (b) IQR {{=7}}, {{1.5\\times 7=10.5}}; fences {{17-10.5=6.5}} and {{24+10.5=34.5}}. 40 is an outlier. "
                "(c) Box from 17 to 24, median at 20.5, whiskers to 12 and 26, and 40 marked separately:")]
    s+=Fig(figs.fig_ans_p71(),TW*0.66)
    s+=[P("Checkpoint 8","h2"),
        A("8.1","The median and the IQR. The distribution is skewed and has outliers; the median and IQR are resistant, while the mean and standard deviation would be pulled up by the very expensive houses."),
        A("8.2","No. The maximum is one student's score and says nothing about the rest of the class. Better: “The median score for Class B (86) is greater than the median for Class A (77), "
                "so a typical student in Class B scored about 9 points higher.” (The means also agree: about 83.6 for B and 76.1 for A.)"),
        A("8.3","<b>Shape:</b> both are roughly symmetric, apart from one high value in the no-fertilizer group. <b>Outliers:</b> the no-fertilizer group has a high outlier at 27 cm (fences 2 and 26); the fertilizer group has none (fences 6 and 38). "
                "<b>Center:</b> the median height with fertilizer (22 cm) is greater than without fertilizer (14 cm). "
                "<b>Spread:</b> the fertilizer group is a little more spread out (IQR 8 cm vs 6 cm). "
                "<b>Conclusion:</b> plants given fertilizer tended to be taller, by about 8 cm in median."),
        A("8.4","(a) Chess: 3, 5, 7, 8, 10, 11, <b>12</b>, 12, 14, 15, 18, 21, 25, median 12 hours. Hiking: 6, 9, 12, 14, 15, 16, <b>18</b>, 19, 20, 22, 24, 27, 41, median 18 hours. "
                "(b) Chess: {{\\mathrm{Q1}=\\dfrac{7+8}{2}=7.5}}, {{\\mathrm{Q3}=\\dfrac{15+18}{2}=16.5}}, IQR = 9. Hiking: {{\\mathrm{Q1}=\\dfrac{12+14}{2}=13}}, {{\\mathrm{Q3}=\\dfrac{22+24}{2}=23}}, IQR = 10. "
                "(c) Upper fence {{23+1.5\\times 10=38}}. Since 41 is greater than 38, yes, it is an outlier. "
                "(d) For example: “The median weekly exercise for the Hiking Club (18 hours) is greater than for the Chess Club (12 hours). "
                "The two clubs have about the same spread (IQR 10 and 9 hours), but the Hiking Club has a high outlier at 41 hours.”")]

    s+=[P("Mixed Practice","h2"),
        A("M1","(a) The dogs at the shelter. (b) Breed: categorical. Weight: quantitative (continuous). Age in years: quantitative. Days at the shelter: quantitative (discrete). Adopted: categorical."),
        A("M2","(a) Skewed right, with a peak at 3 books and a long tail to the right (15 is far from the rest). "
               "(b) Median: the 10th and 11th values are 3 and 4, so the median is 3.5 books. Mean {{=\\dfrac{87}{20}=4.35}} books. "
               "(c) Lower half (first 10 values) 0, 1, 1, 2, 2, 2, 3, 3, 3, 3 gives {{\\mathrm{Q1}=2}}; upper half 4, 4, 4, 5, 5, 6, 7, 8, 9, 15 gives {{\\mathrm{Q3}=\\dfrac{5+6}{2}=5.5}}. "
               "IQR = 3.5, upper fence {{5.5+1.5\\times 3.5=10.75}}. Since 15 is greater than 10.75, it is an outlier. "
               "(d) The median, because the distribution is skewed right with an outlier, and the median is resistant."),
        A("M3","(a) {{120-32-18-25-15=30}} chose Burgers. (b) Pizza {{\\dfrac{32}{120}\\approx 26.7\\%}}, Burgers {{\\dfrac{30}{120}=25.0\\%}}, Salad {{\\dfrac{18}{120}=15.0\\%}}, "
               "Tacos {{\\dfrac{25}{120}\\approx 20.8\\%}}, Pasta {{\\dfrac{15}{120}=12.5\\%}}. (c) A bar chart or a pie chart (each student chose one lunch, so the parts make one whole). "
               "Not a histogram: a histogram is for quantitative data, and lunch type is categorical."),
        A("M4","(a) The 16 values in order: 12, 15, 18, 21, 22, 24, 25, 27, 28, 30, 31, 33, 36, 41, 45, 68. Median {{=\\dfrac{27+28}{2}=27.5}}; "
               "lower half 12, 15, 18, 21, 22, 24, 25, 27 gives {{\\mathrm{Q1}=\\dfrac{21+22}{2}=21.5}}; upper half 28, 30, 31, 33, 36, 41, 45, 68 gives {{\\mathrm{Q3}=\\dfrac{33+36}{2}=34.5}}. "
               "Summary: 12, 21.5, 27.5, 34.5, 68 kg. (b) IQR = 13, {{1.5\\times 13=19.5}}, fences 2 and 54. The value 68 kg is an outlier. "
               "(c) Skewed right: most dogs weigh 12 to 45 kg, and the outlier at 68 kg stretches the right side."),
        A("M5","{{\\bar{x}=\\dfrac{30}{5}=6}}. Deviations −3, −1, −1, 1, 4; squares 9, 1, 1, 1, 16; sum 28. {{s^{2}=\\dfrac{28}{4}=7}}, {{s=\\sqrt{7}\\approx 2.65}}."),
        A("M6","The mean is much larger than the median, so the distribution is probably skewed right: a few very high incomes pull the mean up, while the median is resistant."),
        A("M7","(a) Mean {{=\\dfrac{96}{10}=9.6}}; median {{=\\dfrac{6+7}{2}=6.5}}; {{s\\approx 10.95}}; {{\\mathrm{Q1}=5}}, {{\\mathrm{Q3}=9}}, IQR = 4. "
               "(b) Without 40: mean {{=\\dfrac{56}{9}\\approx 6.22}}; median 6; {{s\\approx 2.54}}; {{\\mathrm{Q1}=\\dfrac{4+5}{2}=4.5}}, {{\\mathrm{Q3}=\\dfrac{8+9}{2}=8.5}}, IQR = 4. "
               "(c) The mean (9.6 to 6.22) and the standard deviation (10.95 to 2.54) changed the most. They use every value, so they are not resistant. "
               "The median moved only 0.5, and the IQR did not change."),
        A("M8","A–2, B–3, C–1. Histogram A is skewed right, so its boxplot has a long right whisker and the median near the left of the box (Boxplot 2). "
               "Histogram B is symmetric and centered near 40, like Boxplot 3. Histogram C is skewed left, with a long left whisker and most values near 60 to 80 (Boxplot 1)."),
        A("M9","(a) Total {{=6\\times 15=90}}. Without 30: {{\\dfrac{90-30}{5}=\\dfrac{60}{5}=12}}. (b) New total {{=7\\times 16=112}}, so the added number is {{112-90=22}}."),
        A("M10","(a) Dog owners: median {{\\dfrac{38+40}{2}=39}}, {{\\mathrm{Q1}=\\dfrac{30+32}{2}=31}}, {{\\mathrm{Q3}=\\dfrac{45+50}{2}=47.5}}; summary 20, 31, 39, 47.5, 90. "
                "IQR = 16.5, fences 6.25 and 72.25, so 90 minutes is an outlier. "
                "Non-owners: median {{\\dfrac{18+20}{2}=19}}, {{\\mathrm{Q1}=\\dfrac{10+12}{2}=11}}, {{\\mathrm{Q3}=\\dfrac{25+30}{2}=27.5}}; summary 0, 11, 19, 27.5, 40. IQR = 16.5, fences −13.75 and 52.25, so no outliers. "
                "(b) See the boxplots below.")]
    s+=Fig(figs.par_box([dogown,nodog],["Dog owners","Non-owners"],"Minutes of exercise in one day","Exercise of dog owners and non-owners",list(range(0,96,10)),"ans_dogs"),TW*0.8)
    s+=[P("(c) <b>Shape:</b> both are roughly symmetric apart from the dog owners' outlier. <b>Outliers:</b> one dog owner exercised 90 minutes, an outlier; non-owners have none. "
          "<b>Center:</b> the median for dog owners (39 minutes) is about twice the median for non-owners (19 minutes). "
          "<b>Spread:</b> the IQRs are the same (16.5 minutes), so the middle halves are equally spread. In this sample, dog owners tended to exercise about 20 minutes more.","sub"),
        A("M11","(a) Bimodal: one cluster from 12 to 17 minutes and another from 27 to 33 minutes, with a gap between them. "
                "(b) None. Nobody took between 18 and 26 minutes, even though the median is 22. "
                "(c) The boxplot hides the two clusters and the gap; it looks like one wide, symmetric group. The dotplot is the better graph here."),
        A("M12","One answer: 2, 4, 6, 11, 12. Median: the middle value is 6. Mean {{=\\dfrac{2+4+6+11+12}{5}=\\dfrac{35}{5}=7}}. Range {{=12-2=10}}. "
                "(Any set works if the middle value is 6, the sum is 35, and the largest minus the smallest is 10.)")]
    return s
