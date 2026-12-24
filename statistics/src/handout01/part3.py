from frame import *
import figs
from data import *
def story_mixed():
    s=[CondPageBreak(3.8*inch),Spacer(1,10),P("Mixed Practice","h1"),
       P("These problems mix ideas from all eight parts. They start easy and get harder. Show your work.")]
    s+=[Q("M1","An animal shelter records, for each dog: its breed, its weight (kg), its age in years, the number of days it has been at the shelter, and whether it has been adopted (yes or no). "
             "(a) What are the individuals? (b) Classify each variable as categorical or quantitative.")]
    s+=Fig(figs.fig_books(),TW*0.72,"Figure 15. For M2")
    s+=[Q("M2","Figure 15 shows how many books 20 students read over the summer. The values add up to 87. "
             "(a) Describe the shape. (b) Find the median and the mean. (c) Use the 1.5 × IQR rule to decide whether 15 books is an outlier. "
             "(d) Which measure of center describes a typical student better here? Why?"),
        Q("M3","120 students chose their favorite school lunch: Pizza 32, Burgers ?, Salad 18, Tacos 25, Pasta 15. "
             "(a) How many chose Burgers? (b) Find the percent for each lunch (round to one decimal place). (c) Name two displays you could use. Could you use a histogram? Explain.")]
    s+=Stem([("1","2 5 8"),("2","1 2 4 5 7 8"),("3","0 1 3 6"),("4","1 5"),("5",""),("6","8")],"2 | 4 means 24 kg","Weights of 16 dogs at a shelter (kg)")
    s+=[Q("M4","Use the stemplot above. (a) Find the five-number summary. (b) Find the fences and any outliers. (c) Describe the shape of the distribution."),
        Q("M5","Find the mean and the standard deviation of 3, 5, 5, 7, 10. Show the table."),
        Q("M6","In a town, the mean household income is $68,000 and the median household income is $52,000. What does this suggest about the shape of the distribution? Explain."),
        Q("M7","Data: 2, 4, 5, 5, 6, 7, 8, 9, 10, 40. (a) Find the mean, median, standard deviation and IQR. "
             "(b) Remove the 40 and find all four again. (c) Which two measures changed the most? Explain why.")]
    mpath,_=figs.fig_matching()
    s+=Fig(mpath,TW*0.98,"Figure 16. For M8. The whiskers go to the minimum and maximum.")
    s+=[Q("M8","Match each histogram (A, B, C) in Figure 16 with the boxplot (1, 2, 3) of the same data. Explain how you decided."),
        Q("M9","(a) The mean of 6 numbers is 15. One of the numbers, 30, is removed. What is the mean of the other 5 numbers? "
             "(b) Instead, a seventh number is added to the original 6 numbers and the new mean is 16. What number was added?"),
        Q("M10","Minutes of exercise on one day for 12 adults who own a dog and 12 adults who do not:"),
        P("Dog owners: 20, 25, 30, 32, 35, 38, 40, 42, 45, 50, 55, 90","sub"),
        P("Non-owners: 0, 5, 10, 12, 15, 18, 20, 22, 25, 30, 35, 40","sub"),
        P("(a) Find the five-number summary of each group and check for outliers. (b) Draw parallel boxplots on one scale. (c) Compare the two distributions in context.","sub")]
    s+=Fig(figs.fig_puzzle(),TW*0.78,"Figure 17. For M11")
    s+=[Q("M11","Figure 17 shows the times for 22 people to finish a puzzle, as a dotplot and as a boxplot. "
              "(a) Describe the shape of the distribution. (b) The median is 22 minutes. How many people took between 18 and 26 minutes? "
              "(c) What important feature does the boxplot hide? Which graph is better for these data?"),
        Q("M12","Find a set of 5 positive whole numbers that has median 6, mean 7 and range 10. Show that your set works. (There are many correct answers.)")]
    return s

def story_summary():
    s=[PageBreak(),P("Summary of Key Ideas","h1")]
    rows=[["Idea","What to remember"],
      ["Individuals and variables","Individuals are the objects described; a variable is a characteristic of each individual."],
      ["Categorical vs quantitative","Categorical: groups or labels. Quantitative: numbers you can average. Discrete = counts; continuous = measurements."],
      ["Population vs sample","Population = whole group; sample = part we measure. Parameter describes a population; statistic describes a sample."],
      ["Categorical displays","Frequency table, relative frequency {{=\\dfrac{\\mathrm{count}}{\\mathrm{total}}}}, bar chart (gaps), pie chart (parts of one whole)."],
      ["Quantitative displays","Dotplot, stemplot (with key; split stems; back-to-back), histogram (equal bins, bars touch)."],
      ["Describe a distribution","SOCS in context: Shape, Outliers, Center, Spread. Skew is named for the long tail."],
      ["Mean","{{\\bar{x}=\\dfrac{\\sum x}{n}}}. Not resistant; pulled toward the tail."],
      ["Median","Middle of the ordered data, at position {{\\dfrac{n+1}{2}}}. Resistant."],
      ["Range and IQR","Range = max − min. IQR = Q3 − Q1 (spread of the middle half). IQR is resistant."],
      ["Standard deviation","{{s=\\sqrt{\\dfrac{\\sum (x-\\bar{x})^{2}}{n-1}}}}: typical distance from the mean. {{s\\geq 0}}; not resistant."],
      ["Five-number summary","Min, Q1, Median, Q3, Max. A boxplot is a picture of it."],
      ["1.5 × IQR rule","Outlier if below {{\\mathrm{Q1}-1.5\\times\\mathrm{IQR}}} or above {{\\mathrm{Q3}+1.5\\times\\mathrm{IQR}}}."],
      ["Choosing measures","Symmetric, no outliers: mean and standard deviation. Skewed or outliers: median and IQR."],
      ["Comparing groups","Same scale; compare SOCS with comparison words, in context."]]
    s+=Tbl(rows,colw=[120,TW-120],left_cols=(0,1))
    s+=[P("<b>Coming next (Handout 2):</b> percentiles, z-scores, how adding or multiplying changes a data set, and the normal distribution.","body")]
    return s
