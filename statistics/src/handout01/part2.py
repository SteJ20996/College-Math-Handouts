from reportlab.platypus import KeepTogether
from frame import *
import figs
from data import *
def story_part4():
    s=[CondPageBreak(3.8*inch),Spacer(1,10),P("Part 4. Describing a Distribution","h1")]
    s+=[P("When you describe a distribution of quantitative data, always talk about four things, <b>in the context</b> of the data. A handy way to remember them is <b>SOCS</b>:")]
    s+=Tbl([["Letter","Feature","What to say"],["S","Shape","symmetric, skewed right, skewed left; one peak or two peaks; gaps or clusters"],
            ["O","Outliers","values that fall far outside the overall pattern"],["C","Center","a typical value: the median or the mean"],
            ["S","Spread","how much the values vary: the range, the IQR or the standard deviation"]],colw=[45,70,330],left_cols=(2,))
    s+=[P("4.1 Shape","h2"),
        P("• <b>Symmetric:</b> the left and right sides are close to mirror images.","bodyi"),
        P("• <b>Skewed right:</b> the right side (the larger values) stretches out much farther than the left. It has a long tail to the right.","bodyi"),
        P("• <b>Skewed left:</b> the left side (the smaller values) stretches out much farther. It has a long tail to the left.","bodyi"),
        P("• <b>Unimodal</b> means one clear peak; <b>bimodal</b> means two clear peaks; <b>uniform</b> means roughly flat, with no clear peak.","bodyi")]
    s+=Fig(figs.fig_shapes(),TW*0.98,"Figure 7. Common shapes of distributions")
    s+=Box("Skew is named for the tail, not the peak",[
        "If most values pile up on the <b>left</b> and a long tail goes to the <b>right</b>, the distribution is <b>skewed right</b>. "
        "Real data are never perfectly symmetric, so we say “roughly symmetric” or “slightly skewed”."])
    s+=[P("4.2 Outliers, gaps and clusters","h2"),
        P("An <b>outlier</b> is a value that falls far outside the overall pattern. A <b>gap</b> is a stretch with no values, and a <b>cluster</b> is a group of values close together. "
          "For now we judge outliers by eye. In Part 7 you will learn a rule (the 1.5 × IQR rule) that decides it with numbers."),
        P("4.3 Center, spread and context","h2"),
        P("For a first look, the <b>center</b> can be a middle value and the <b>spread</b> can be the smallest and largest values. Parts 5 and 6 give exact measures. "
          "Always use the <b>context</b>: name the variable and its units. “The center is 8” is weak; “a typical student scored about 8 out of 10” is good.")]
    s+=Example("4.1","Describing a dotplot")
    s+=[P("Describe the distribution of quiz scores in Figure 4 (Part 3)."),
        Step("Shape:","The distribution is skewed left, with a single peak at 8. Most scores are 6 to 10, with a tail toward the low scores."),
        Step("Outliers:","There are no clear outliers. The lowest scores, 4 and 5, continue the tail and are not separated by a big gap."),
        Step("Center:","There are 20 scores. The 10th and 11th values are both 8, so the middle score is 8 out of 10."),
        Step("Spread:","The scores go from 4 to 10, a range of 6 points."),
        Step("In context:","A typical student scored about 8 out of 10 on this quiz. Most students did well, and a few scored much lower.")]+endrule()
    s+=Example("4.2","Describing a histogram")
    s+=[P("Describe the distribution of text messages in Figure 5 (Part 3)."),
        Step("Shape:","Skewed right with a single peak in the 20 to 40 bin. The bars get shorter as the number of texts gets larger."),
        Step("Outliers:","The one value in the 120 to 140 bin might be an outlier (it is far from most students). We check this with the 1.5 × IQR rule in Example 7.2."),
        Step("Center:","The middle (15th and 16th) values are near the boundary of the 20 to 40 and 40 to 60 bins, so a typical student sent about 40 texts."),
        Step("Spread:","The numbers go from somewhere in 0 to 20 up to somewhere in 120 to 140 texts. From a histogram we only know the bins, not the exact values.")]+endrule()
    s+=Practice(4)
    s+=[Q("4.1","Predict the shape of each distribution (symmetric, skewed right, skewed left, uniform or bimodal). Explain briefly."),
        S("a","scores on a very easy test"),S("b","incomes of all households in a large city"),S("c","heights of adult women"),
        S("d","the last digit of many phone numbers"),S("e","heights of a group made of first-graders and their parents")]
    s+=[Q("4.2","A student looks at a histogram where most of the bars are on the left and a few short bars stretch far to the right. "
               "The student writes: “The distribution is skewed left, because most of the data are on the left.” What is wrong? Correct the sentence.")]
    s+=Fig(figs.fig_sleep(),TW*0.72,"Figure 8. For Practice 4.3")
    s+=[Q("4.3","Figure 8 shows how many hours 25 students slept last night (values rounded to the nearest half hour). Describe the distribution using SOCS, in context. "
               "(The middle value is the 13th value.)")]
    return s

def story_part5():
    s=[CondPageBreak(3.8*inch),Spacer(1,10),P("Part 5. Measuring Center: Mean and Median","h1")]
    s+=[P("5.1 The mean","h2"),
        P("The <b>mean</b> is the ordinary average: add up all the values and divide by how many there are. "
          "If the values are {{x_1, x_2, \\ldots, x_n}}, the mean of the sample is")]
    s+=D(r"\bar{x}=\dfrac{x_1+x_2+\cdots+x_n}{n}=\dfrac{\sum x}{n}",size=13)
    s+=[P("The symbol {{\\sum}} (capital Greek sigma) means “add up”. So {{\\sum x}} is the sum of all the values, and {{n}} is the number of values. "
          "For a whole population we write {{\\mu}} instead of {{\\bar{x}}}. You can think of the mean as the <b>balance point</b> of the data: if the dotplot were a seesaw, it would balance at the mean."),
        P("5.2 The median","h2"),
        P("The <b>median</b> is the middle value when the data are in order. Half the values are at or below it and half are at or above it. To find it:"),
        Step("1.","Put the values in order from smallest to largest."),
        Step("2.","If {{n}} is <b>odd</b>, the median is the middle value. It is at position {{\\dfrac{n+1}{2}}} in the ordered list."),
        Step("3.","If {{n}} is <b>even</b>, the median is the mean of the two middle values.")]
    s+=Example("5.1","Mean and median, odd number of values")
    s+=[P("The numbers of push-ups done by 7 students: 12, 15, 9, 20, 15, 11, 16. Find the mean and the median."),
        Step("Mean:","{{\\bar{x}=\\dfrac{12+15+9+20+15+11+16}{7}=\\dfrac{98}{7}=14}} push-ups."),
        Step("Median:","Order the values: 9, 11, 12, <b>15</b>, 15, 16, 20. Since {{n=7}}, the median is at position {{\\dfrac{7+1}{2}=4}}. The median is 15 push-ups.")]+endrule()
    s+=Example("5.2","Mean and median, even number of values, and an outlier")
    s+=[P("The monthly rents (in dollars) of 6 apartments are 950, 1100, 1050, 1200, 980 and 3500. Find the mean and the median. Then remove the 3500 rent and find them again."),
        Step("Mean:","{{\\bar{x}=\\dfrac{950+1100+1050+1200+980+3500}{6}=\\dfrac{8780}{6}\\approx 1463.33}} dollars."),
        Step("Median:","Order: 950, 980, <b>1050, 1100</b>, 1200, 3500. With {{n=6}} the median is the mean of the 3rd and 4th values: {{\\dfrac{1050+1100}{2}=1075}} dollars."),
        Step("Without 3500:","{{\\bar{x}=\\dfrac{5280}{5}=1056}} dollars, and the median is the middle of 950, 980, <b>1050</b>, 1100, 1200, so 1050 dollars."),
        Step("Lesson:","One very large rent moved the mean by about 407 dollars, but it moved the median by only 25 dollars. "
             "Here the median (1075 dollars) describes a typical rent much better than the mean.")]+endrule()
    s+=[P("5.3 Resistance, and how shape affects the mean and median","h2"),
        P("A statistic is <b>resistant</b> if extreme values (outliers or a long tail) do not change it much. "
          "The median is resistant. The mean is <b>not</b> resistant, because every value, including an extreme one, goes into the sum."),
        P("Because of this, the mean is pulled toward the long tail:")]
    s+=Fig(figs.fig_meanmed(),TW*0.96,"Figure 9. In a skewed distribution the mean is pulled toward the tail.")
    s+=Box("Mean or median?",[
        "• Roughly symmetric, no outliers: the mean and median are close. Either works; we usually report the mean.",
        "• Skewed right: usually mean &gt; median.  Skewed left: usually mean &lt; median.",
        "• Strongly skewed or with outliers: report the median, because it is resistant."])
    s+=Practice(5)
    s+=[Q("5.1","Find the mean and the median of: 3, 7, 7, 2, 9, 5, 9, 6."),
        Q("5.2","Five quiz scores have a mean of 82. Four of the scores are 78, 85, 90 and 74. What is the fifth score?"),
        Q("5.3","A data set has 9 values and its median is 40. The largest value is 60. By mistake, it is typed as 600. "
               "What happens to the median? What happens to the mean? (Give the exact change.)"),
        Q("5.4","The salaries at a company have a distribution that is strongly skewed right. (a) Which is likely larger, the mean salary or the median salary? "
               "(b) A job ad wants to make pay look as high as possible. Which measure would it report? (c) Which measure better describes a typical worker's salary?"),
        Q("5.5","Class A has 20 students with a mean test score of 75. Class B has 30 students with a mean score of 80. "
               "Find the mean score of all 50 students together. Why is the answer not simply {{\\dfrac{75+80}{2}}}?")]
    return s

def story_part6():
    s=[CondPageBreak(3.8*inch),Spacer(1,10),P("Part 6. Measuring Spread: Range, IQR and Standard Deviation","h1")]
    s+=[P("Two data sets can have the same center but very different spread. For example, 49, 50, 51 and 10, 50, 90 both have mean and median 50. "
          "Measures of spread tell us how much the values vary."),
        P("6.1 The range","h2"),
        P("The <b>range</b> is the largest value minus the smallest value. It is easy to find but it uses only the two most extreme values, so it is <b>not resistant</b>.")]
    s+=D(r"\mathrm{range}=\mathrm{maximum}-\mathrm{minimum}")
    s+=[P("6.2 Quartiles and the interquartile range (IQR)","h2"),
        P("The <b>quartiles</b> divide the ordered data into four parts with about a quarter of the values in each."),
        Step("1.","Put the data in order and find the median."),
        Step("2.","The <b>first quartile Q1</b> is the median of the values to the <b>left</b> of the median."),
        Step("3.","The <b>third quartile Q3</b> is the median of the values to the <b>right</b> of the median."),
        P("If {{n}} is odd, do <b>not</b> include the median itself in either half. "
          "The <b>interquartile range</b> is the spread of the middle half of the data:")]
    s+=D(r"\mathrm{IQR}=\mathrm{Q3}-\mathrm{Q1}")
    s+=[P("The IQR is <b>resistant</b>, because it ignores the lowest quarter and the highest quarter of the data. "
          "(Calculators and computer programs sometimes use slightly different rules for quartiles, so their answers may differ a little. In this handout we always use the rule above.)")]
    s+=Example("6.1","Quartiles and IQR")
    s+=[P("Find the range, Q1, Q3 and IQR of these 11 values: 2, 4, 5, 7, 8, 10, 12, 13, 15, 18, 21."),
        Step("Median:","{{n=11}}, so the median is the 6th value: 10."),
        Step("Q1:","The lower half is 2, 4, <b>5</b>, 7, 8 (the median 10 is left out). Its median is 5, so {{\\mathrm{Q1}=5}}."),
        Step("Q3:","The upper half is 12, 13, <b>15</b>, 18, 21. Its median is 15, so {{\\mathrm{Q3}=15}}."),
        Step("IQR and range:","{{\\mathrm{IQR}=15-5=10}} and {{\\mathrm{range}=21-2=19}}. The middle half of the data spans 10 units.")]+endrule()
    s+=[P("6.3 The standard deviation","h2"),
        P("The <b>standard deviation</b> measures the typical distance of the values from the mean. "
          "Each value's <b>deviation</b> is {{x-\\bar{x}}}, its distance above (+) or below (−) the mean. The deviations always add up to 0, so we square them first. "
          "The sample standard deviation is")]
    s[-2:]=[KeepTogether(s[-2:]+D(r"s=\sqrt{\dfrac{\sum\left(x-\bar{x}\right)^{2}}{n-1}}",size=14))]
    s+=[P("The number under the square root, {{s^{2}}}, is called the <b>variance</b>. Steps to compute {{s}} by hand:"),
        Step("1.","Find the mean {{\\bar{x}}}."),Step("2.","Find each deviation {{x-\\bar{x}}}. (Check: they add up to 0.)"),
        Step("3.","Square each deviation and add the squares."),Step("4.","Divide by {{n-1}}. This gives the variance {{s^{2}}}."),
        Step("5.","Take the square root. This gives {{s}}, in the same units as the data."),
        P("We divide by {{n-1}} (not {{n}}) for a sample; you will see why in a later handout. For a whole population of {{N}} values we divide by {{N}} and write {{\\sigma=\\sqrt{\\dfrac{\\sum (x-\\mu)^{2}}{N}}}}.")]
    s+=Example("6.2","Standard deviation by hand")
    s+=[P("The numbers of hours 5 students worked at part-time jobs last week: 4, 6, 7, 9, 14. Find the standard deviation and explain what it means."),
        Step("Step 1.","{{\\bar{x}=\\dfrac{4+6+7+9+14}{5}=\\dfrac{40}{5}=8}} hours."),
        Step("Steps 2–3.","Make a table of deviations and squared deviations.")]
    rows=[["{{x}}","{{x-\\bar{x}}}","{{(x-\\bar{x})^{2}}}"]]
    for x in ex62: rows.append([str(x),f"{x-8:+d}".replace("+","+").replace("-","−"),str((x-8)**2)])
    rows.append(["<b>Sum</b>","<b>0</b>","<b>58</b>"])
    s+=Tbl(rows,colw=[70,90,110])
    s+=[Step("Step 4.","{{s^{2}=\\dfrac{58}{5-1}=\\dfrac{58}{4}=14.5}}"),
        Step("Step 5.","{{s=\\sqrt{14.5}\\approx 3.81}} hours."),
        Step("Meaning:","The hours worked by these students typically differ from the mean of 8 hours by about 3.81 hours.")]+endrule()
    s+=Box("Facts about the standard deviation",[
        "• {{s\\geq 0}} always. {{s=0}} only when all the values are the same.",
        "• The more spread out the values, the larger {{s}}.",
        "• {{s}} has the same units as the data.",
        "• {{s}} is <b>not resistant</b>: a few extreme values can make it much larger. Use it with the mean, for roughly symmetric data with no outliers."])
    s+=Practice(6)
    s+=[Q("6.1","Find the range, Q1, Q3 and IQR of: 15, 22, 9, 30, 18, 25, 12, 27, 20, 16."),
        Q("6.2","(a) Can a standard deviation be negative? (b) When is it exactly 0? "
               "(c) The commute times of workers at a company have mean 24 minutes and standard deviation 6.2 minutes. Explain what 6.2 minutes means in this context."),
        Q("6.3","Find the standard deviation of 2, 4, 4, 5, 7, 8. Show the table of deviations."),
        Q("6.4","Without computing, rank these three data sets from smallest to largest standard deviation. Then check by computing. "
               "Set A: 10, 10, 10, 10.  Set B: 8, 9, 11, 12.  Set C: 1, 10, 10, 19."),
        Q("6.5","Make a set of 7 whole numbers that has mean 10, range 10 and IQR 0. (There are many correct answers.)")]
    return s

def story_part7():
    s=[CondPageBreak(3.8*inch),Spacer(1,10),P("Part 7. Five-Number Summary, Boxplots and Outliers","h1")]
    s+=[P("7.1 The five-number summary","h2"),
        P("The <b>five-number summary</b> of a data set is"),
        P("<b>Minimum,  Q1,  Median,  Q3,  Maximum</b>","cap"),
        P("These five numbers split the data into four parts, each with about 25% of the values."),
        P("7.2 The 1.5 × IQR rule for outliers","h2"),
        P("We call a value an <b>outlier</b> if it is more than {{1.5\\times\\mathrm{IQR}}} below Q1 or above Q3. That is, an outlier is")]
    s+=D(r"\mathrm{less\ than}\ \ \mathrm{Q1}-1.5\times\mathrm{IQR}\qquad\mathrm{or}\qquad\mathrm{greater\ than}\ \ \mathrm{Q3}+1.5\times\mathrm{IQR}")
    s+=[P("The two numbers {{\\mathrm{Q1}-1.5\\times\\mathrm{IQR}}} and {{\\mathrm{Q3}+1.5\\times\\mathrm{IQR}}} are called the lower and upper <b>fences</b>. A value exactly on a fence is <b>not</b> an outlier."),
        P("7.3 Boxplots","h2"),
        P("A <b>boxplot</b> is a picture of the five-number summary. To draw a (modified) boxplot:"),
        Step("1.","Draw a number line. Draw a box from Q1 to Q3, and a line across the box at the median."),
        Step("2.","Use the 1.5 × IQR rule to find any outliers. Mark each outlier with its own symbol (such as * )."),
        Step("3.","Draw the <b>whiskers</b> from the box out to the smallest and largest values that are <b>not</b> outliers.")]
    s+=Fig(figs.fig_calls(),TW*0.9,"Figure 10. The parts of a boxplot (data from Example 7.1)")
    s+=Example("7.1","Five-number summary, outliers and boxplot")
    s+=[P("The lengths (in minutes) of 12 phone calls: 2, 3, 3, 4, 5, 6, 7, 8, 9, 11, 14, 29. Find the five-number summary, check for outliers, and draw the boxplot."),
        Step("Median:","{{n=12}} is even, so the median is the mean of the 6th and 7th values: {{\\dfrac{6+7}{2}=6.5}} minutes."),
        Step("Q1:","Lower half: 2, 3, 3, 4, 5, 6. Its median is {{\\dfrac{3+4}{2}=3.5}}."),
        Step("Q3:","Upper half: 7, 8, 9, 11, 14, 29. Its median is {{\\dfrac{9+11}{2}=10}}."),
        Step("Summary:","Min = 2, Q1 = 3.5, Median = 6.5, Q3 = 10, Max = 29."),
        Step("Fences:","{{\\mathrm{IQR}=10-3.5=6.5}} and {{1.5\\times 6.5=9.75}}. Lower fence: {{3.5-9.75=-6.25}}. Upper fence: {{10+9.75=19.75}}."),
        Step("Outliers:","No value is below −6.25. The value 29 is above 19.75, so <b>29 is an outlier</b>. The largest value that is not an outlier is 14."),
        Step("Boxplot:","Figure 10 shows it: the box goes from 3.5 to 10, the median line is at 6.5, the whiskers reach 2 and 14, and 29 is marked with a star.")]+endrule()
    s+=Example("7.2","Checking the text message data")
    s+=[P("For the 30 text message counts in Example 3.3, is the largest value (126) an outlier?"),
        Step("Median:","The 15th and 16th values are 38 and 41, so the median is {{\\dfrac{38+41}{2}=39.5}} texts."),
        Step("Quartiles:","Each half has 15 values. Q1 is the 8th value of the lower half: {{\\mathrm{Q1}=25}}. Q3 is the 8th value of the upper half (the 23rd value overall): {{\\mathrm{Q3}=63}}."),
        Step("Fences:","{{\\mathrm{IQR}=63-25=38}} and {{1.5\\times 38=57}}. Lower fence: {{25-57=-32}}. Upper fence: {{63+57=120}}."),
        Step("Answer:","126 is greater than 120, so yes, it is an outlier. No other value is beyond a fence. The right whisker ends at 104.")]
    s+=Fig(figs.fig_ans_example71_texts(),TW*0.85,"Figure 11. Boxplot of the text message data")
    s+=[P("Notice that the boxplot also shows the right skew: the right whisker is much longer than the left whisker, and the median is closer to Q1 than to Q3.")]+endrule()
    s+=Box("What a boxplot cannot show",[
        "A boxplot is quick to read and great for comparing groups, but it hides detail. It does not show the number of values, "
        "and it cannot show gaps, clusters or two peaks. Two very different data sets can have the same boxplot."])
    s+=Practice(7)
    s+=[Q("7.1","A data set has {{\\mathrm{Q1}=20}} and {{\\mathrm{Q3}=30}}. What are the largest and the smallest values that would <b>not</b> be outliers?")]
    s+=Fig(figs.fig_box_ages(),TW*0.72,"Figure 12. For Practice 7.2")
    s+=[Q("7.2","Figure 12 is a boxplot of the ages of the members of a hiking club. Its five-number summary is 18, 25, 31, 42, 67. "
               "(a) Find the median, the range and the IQR. (b) About what percent of the members are older than 42? "
               "(c) Is the oldest member (67) an outlier by the 1.5 × IQR rule? (d) Can you find the mean age from the boxplot?"),
        Q("7.3","A data set has five-number summary 10, 30, 45, 50, 120. (a) Find the fences. Is there at least one outlier? Which value(s) do you know are outliers? "
               "(b) Between what two values do the middle 50% of the data lie?"),
        Q("7.4","For the data 12, 15, 17, 18, 20, 21, 23, 24, 26, 40: (a) find the five-number summary; (b) use the 1.5 × IQR rule to check for outliers; (c) draw a boxplot.")]
    return s

def story_part8():
    s=[CondPageBreak(3.8*inch),Spacer(1,10),P("Part 8. Comparing Distributions","h1")]
    s+=[P("To compare two or more groups, draw them on the <b>same scale</b> (back-to-back stemplots, parallel dotplots or parallel boxplots). "
          "Then compare <b>shape, outliers, center and spread</b>, using comparison words such as “greater than”, “less than” or “about the same”, and always in context."),
        P("A list of separate descriptions is not a comparison. “Group A's median is 77. Group B's median is 86.” only lists numbers. "
          "“The median for Group B (86) is greater than the median for Group A (77)” is a comparison.")]
    s+=Box("Which summary should I use?",[
        "• Roughly symmetric, no outliers: use the <b>mean</b> and <b>standard deviation</b>.",
        "• Skewed or with outliers: use the <b>median</b> and <b>IQR</b> (they are resistant).",
        "• When comparing groups, use the <b>same</b> measures for every group."])
    s+=Example("8.1","Back-to-back stemplot")
    s+=[P("Here are the test scores of two classes with 15 students each."),
        P("Class A: 55, 62, 68, 70, 72, 74, 75, 77, 78, 80, 81, 83, 85, 88, 94","bodyi"),
        P("Class B: 58, 66, 72, 79, 82, 84, 85, 86, 87, 88, 90, 91, 93, 95, 98","bodyi"),
        P("In a back-to-back stemplot the stems go in the middle. Class A's leaves go to the left (and increase as they move away from the stem); Class B's leaves go to the right.")]
    s+=Stem2([("5","5","8"),("8 2","6","6"),("8 7 5 4 2 0","7","2 9"),("8 5 3 1 0","8","2 4 5 6 7 8"),("4","9","0 1 3 5 8")],
             "for Class A, 2 | 7 means 72; for Class B, 7 | 2 means 72","Class A","Class B")
    s+=[P("Five-number summaries (using the rule from Part 6):")]
    s+=Tbl([["Class","Min","Q1","Median","Q3","Max","IQR","Outliers"],["A","55","70","77","83","94","13","none (fences 50.5 and 102.5)"],
            ["B","58","79","86","91","98","12","58 (lower fence 61)"]],colw=[44,40,40,50,40,40,40,166])
    s+=[Step("Shape:","Class A is roughly symmetric. Class B is skewed left: most scores are high, with a tail of lower scores."),
        Step("Outliers:","Class B has a low outlier at 58. Class A has no outliers."),
        Step("Center:","Class B's median (86) is greater than Class A's median (77). A typical student in Class B scored about 9 points higher."),
        Step("Spread:","The IQRs are about the same (13 for A and 12 for B), so the middle halves of the two classes are about equally spread out.")]+endrule()
    s+=Example("8.2","Parallel boxplots")
    s+=[P("Battery life (hours) of 12 phones of Brand X and 12 phones of Brand Y:"),
        P("Brand X: "+", ".join(f"{v:.1f}" for v in brandX),"bodyi"),P("Brand Y: "+", ".join(f"{v:.1f}" for v in brandY),"bodyi")]
    s+=Tbl([["Brand","Min","Q1","Median","Q3","Max","IQR"],["X","8.5","9.4","10.05","10.65","11.4","1.25"],["Y","6.0","8.4","10.7","12.65","15.5","4.25"]],colw=[50,50,50,55,55,50,50])
    s+=Fig(figs.par_box([brandX,brandY],["Brand X","Brand Y"],"Battery life (hours)","Battery life of two phone brands",list(range(5,17)),"battery"),TW*0.8,"Figure 13. Parallel boxplots of battery life")
    s+=[Step("Shape:","Both are roughly symmetric."),
        Step("Outliers:","Neither brand has outliers (check: the fences for X are 7.525 and 12.525; for Y they are 2.025 and 19.025)."),
        Step("Center:","The medians are close: 10.05 hours for X and 10.7 hours for Y. Brand Y's median is slightly greater."),
        Step("Spread:","Brand Y is much more spread out: its IQR (4.25 hours) is more than three times Brand X's IQR (1.25 hours)."),
        Step("Conclusion:","A typical phone of each brand lasts about 10 to 11 hours, but Brand X is much more consistent. "
             "If you want a battery you can count on, Brand X is the safer choice, even though Brand Y sometimes lasts longer.")]+endrule()
    s+=Practice(8)
    s+=[Q("8.1","A data set of house prices in a town is strongly skewed right and has two very high outliers. Which measures of center and spread should you report? Explain."),
        Q("8.2","Using the data of Example 8.1, a student writes: “Class B did better than Class A, because Class B's highest score (98) is higher than Class A's highest score (94).” "
               "Is this a good way to compare the classes? Write a better comparison of center.")]
    s+=Fig(figs.par_box([fert,nofert],["Fertilizer","No fertilizer"],"Plant height (cm)","Heights of bean plants after 4 weeks",list(range(6,34,2)),"plants"),TW*0.8,"Figure 14. For Practice 8.3")
    s+=[Q("8.3","Fifteen bean plants were given fertilizer and fifteen were not. Figure 14 shows their heights after 4 weeks. "
               "The five-number summaries are: Fertilizer 12, 18, 22, 26, 31; No fertilizer 8, 11, 14, 17, 27. Compare the two distributions (shape, outliers, center, spread) in context.")]
    s+=Stem2([("8 7 5 3","0","6 9"),("8 5 4 2 2 1 0","1","2 4 5 6 8 9"),("5 1","2","0 2 4 7"),("","3",""),("","4","1")],
             "for Chess, 5 | 1 means 15 hours; for Hiking, 1 | 2 means 12 hours","Chess Club","Hiking Club")
    s+=[Q("8.4","The back-to-back stemplot above shows the hours of exercise per week for 13 students in a Chess Club and 13 students in a Hiking Club. "
               "(a) Find the median for each club. (b) Find Q1, Q3 and the IQR for each club. (c) Is 41 hours an outlier for the Hiking Club? "
               "(d) Write two sentences that compare the clubs.")]
    return s
