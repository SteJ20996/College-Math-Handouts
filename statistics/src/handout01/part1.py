from frame import *
import figs
from data import *
def story_front():
    s=[]
    s+=[Spacer(1,0.3*inch),P("Statistics Handout 1","subtitle"),P("Exploring One-Variable Data","title"),
        P("Data, graphs, center, spread and shape, starting from zero","subtitle"),Spacer(1,0.2*inch)]
    s+=Box("What you will learn",[
        P("• What statistics is, and the basic words: individuals, variables, population, sample, parameter, statistic","bodyi"),
        P("• How to tell categorical variables from quantitative variables","bodyi"),
        P("• How to make and read bar charts, pie charts, dotplots, stemplots, histograms and boxplots","bodyi"),
        P("• How to describe a distribution by its shape, outliers, center and spread","bodyi"),
        P("• How to compute the mean, median, range, quartiles, IQR and standard deviation by hand","bodyi"),
        P("• How to find outliers with the 1.5 × IQR rule and how to compare two groups","bodyi")],fg=BLUE,bg=LIGHT)
    s+=Box("How to use this handout",[
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you look at the answers.",
        "At the end there is a <b>Mixed Practice</b> set that combines all the ideas, a one-page <b>Summary</b>, and full <b>Answers</b> with steps."],fg=GREEN,bg=LGREEN)
    s+=[P("Contents","h2")]
    toc=TableOfContents(); toc.levelStyles=[ParagraphStyle("t0",fontName="Sans",fontSize=11,leading=15,leftIndent=10)]
    toc.dotsMinLevel=0
    s+=[toc,PageBreak()]
    return s

def story_part1():
    s=[P("Part 1. What Is Statistics?","h1")]
    s+=[P("1.1 Learning from data","h2"),
        P("<b>Statistics</b> is the science of learning from data. We <b>collect</b> data, <b>organize</b> it, <b>summarize</b> it with graphs and numbers, and then <b>draw conclusions</b> from it."),
        P("Why do we need a whole subject for this? Because data <b>vary</b>. Not every student sleeps the same number of hours, and not every apple weighs the same. "
          "Statistics gives us tools to describe this variation and to see the patterns inside it."),
        P("1.2 Individuals and variables","h2"),
        P("The <b>individuals</b> are the objects described by a set of data. They can be people, animals, cars, cities, days, and so on."),
        P("A <b>variable</b> is a characteristic of an individual. A variable can take different values for different individuals."),
        P("Data are usually stored in a table. Each <b>row</b> is one individual and each <b>column</b> is one variable. Table 1 shows data on 8 students.")]
    rows=[["Name","Locker number","How they get to school","Hours of sleep last night","Number of siblings","Height (cm)"],
          ["Ava","214","Bus","7.5","1","162"],["Ben","108","Car","6.0","0","175"],["Chloe","331","Walk","8.0","2","158"],
          ["Diego","152","Car","7.0","3","180"],["Emma","227","Bike","8.5","1","166"],["Farah","119","Bus","6.5","0","160"],
          ["Gabe","305","Car","9.0","4","171"],["Hana","246","Walk","7.0","1","155"]]
    s+=Tbl(rows,colw=[60,62,92,86,70,62])+[P("Table 1. Data on 8 students","cap")]
    s+=[P("1.3 Two kinds of variables","h2"),
        P("A <b>categorical variable</b> puts each individual into a group or category. Examples: eye color, how a student gets to school, yes/no answers."),
        P("A <b>quantitative variable</b> takes number values that measure or count something, so it makes sense to do arithmetic with them (add, average). Examples: height, hours of sleep, number of siblings."),
        P("Quantitative variables come in two types:"),
        P("• A <b>discrete</b> variable takes separate values that you can list, usually by counting: number of siblings (0,&nbsp;1,&nbsp;2,&nbsp;...).","bodyi"),
        P("• A <b>continuous</b> variable can take any value in an interval, usually by measuring: height, time, weight.","bodyi")]
    s+=Box("Quick test",[
        "Ask: <i>Does it make sense to find the average of this variable?</i> If yes, it is quantitative. If no, it is categorical.",
        "Watch out for numbers that are only <b>labels</b>, such as locker numbers, zip codes or jersey numbers. "
        "The average locker number means nothing, so locker number is <b>categorical</b>."])
    s+=[P("1.4 Population and sample, parameter and statistic","h2"),
        P("The <b>population</b> is the whole group we want to learn about. A <b>sample</b> is the part of the population that we actually collect data from. "
          "We usually use a sample because measuring every member of the population costs too much time or money."),
        P("A <b>parameter</b> is a number that describes a <b>population</b>. A <b>statistic</b> is a number that describes a <b>sample</b>. "
          "In real life we usually do not know the parameter, so we use a statistic to estimate it.")]
    s+=Box("Memory hook",[
        "<b>P</b>opulation goes with <b>P</b>arameter.  <b>S</b>ample goes with <b>S</b>tatistic.",
        f"We use different symbols for the two. For the mean: {M(r'\mu')} (read “mu”) for a population and {M(r'\bar{{x}}')} (read “x-bar”) for a sample. "
        f"For the standard deviation (Part 6): {M(r'\sigma')} (“sigma”) for a population and {M('s')} for a sample."])
    s+=Example("1.1","Individuals and variables")
    s+=[P("Use Table 1. (a) Who are the individuals? (b) List each variable and say whether it is categorical or quantitative. If it is quantitative, say whether it is discrete or continuous."),
        Step("(a)","The individuals are the 8 students."),
        Step("(b)","Go through the columns one at a time (the name only identifies each student):"),
        P("• <b>Locker number:</b> categorical. It is a label, and an average locker number makes no sense.","sub"),
        P("• <b>How they get to school:</b> categorical (bus, car, walk, bike).","sub"),
        P("• <b>Hours of sleep:</b> quantitative and continuous (time is measured).","sub"),
        P("• <b>Number of siblings:</b> quantitative and discrete (it is a count: 0, 1, 2, ...).","sub"),
        P("• <b>Height:</b> quantitative and continuous (height is measured).","sub")]+endrule()
    s+=Example("1.2","Population, sample, parameter, statistic")
    s+=[P("A high school has 1,200 students. The principal picks 80 students at random and finds that 34% of them eat breakfast every day. "
          "Identify the population, the sample, the statistic and the parameter."),
        Step("Population:","all 1,200 students at the school (the whole group the principal wants to learn about)."),
        Step("Sample:","the 80 students who were asked."),
        Step("Statistic:","34%. It describes the sample of 80 students."),
        Step("Parameter:","the percent of <i>all</i> 1,200 students who eat breakfast every day. We do not know this number; the 34% is our estimate of it.")]+endrule()
    s+=Practice(1)
    s+=[Q("1.1","Is each variable categorical or quantitative? If quantitative, is it discrete or continuous?"),
        S("a","eye color"),S("b","number of pets in a home"),S("c","time to run one mile"),S("d","zip code"),
        S("e","whether a light bulb works (yes or no)"),S("f","temperature at noon"),
        Q("1.2","A factory makes 5,000 batteries each day. An inspector tests 50 of them and finds that their mean life is 18.2 hours. "
               "(a) What is the population? (b) What is the sample? (c) Is 18.2 hours a parameter or a statistic? Explain."),
        Q("1.3","Is the number in bold a parameter or a statistic?"),
        S("a","The team roster lists all 15 players. Their mean height is <b>188 cm</b>."),
        S("b","In a poll of 1,000 adults in a country, <b>52%</b> said they read the news every day."),
        S("c","Every car that passed a checkpoint on Monday was counted, and <b>9%</b> of them were trucks. The question is about Monday's cars only."),
        Q("1.4","A survey asks: “How many hours did you spend on homework last night?” The answers are recorded as “0 to 1”, “1 to 2”, “2 to 3” or “more than 3”. "
               "As it is recorded, is this variable categorical or quantitative? Explain."),
        Q("1.5","A researcher records the following for each of 30 cities: the city name, the state it is in, its population, its average January temperature, and whether it has a subway. "
               "(a) What are the individuals? (b) How many variables are there, not counting the name? (c) Which of these variables are categorical?")]
    return s

def story_part2():
    s=[CondPageBreak(3.8*inch),Spacer(1,10),P("Part 2. Displaying Categorical Data","h1")]
    s+=[P("2.1 Frequency tables","h2"),
        P("For a categorical variable we first <b>count</b> how many individuals fall in each category. A <b>frequency table</b> lists each category with its count (its <b>frequency</b>)."),
        P("A <b>relative frequency</b> is the fraction or percent of all individuals in a category:")]
    s+=D(r"\mathrm{relative\ frequency}=\dfrac{\mathrm{count\ in\ the\ category}}{\mathrm{total\ count}}")
    s+=[P("Fifty students were asked how they get to school. Table 2 shows the results. The relative frequencies always add up to 1 (or 100%).")]
    tot=sum(transport.values())
    rows=[["How students get to school","Frequency (count)","Relative frequency","Percent"]]
    for k,v in transport.items(): rows.append([k,str(v),"{{\\dfrac{%d}{%d}=%.2f}}"%(v,tot,v/tot),f"{100*v/tot:.0f}%"])
    rows.append(["<b>Total</b>","<b>50</b>","<b>1.00</b>","<b>100%</b>"])
    s+=Tbl(rows,colw=[140,100,120,70])+[P("Table 2. How 50 students get to school","cap")]
    s+=[P("2.2 Bar charts and pie charts","h2"),
        P("A <b>bar chart</b> shows each category as a bar. The height of the bar is the count (or percent) for that category. "
          "The bars have <b>gaps</b> between them, and they can be in any order, because the categories are not numbers."),
        P("A <b>pie chart</b> shows each category as a slice of a circle. The size of each slice is its share of the whole. "
          "A pie chart only makes sense when the categories together make up <b>one whole</b>: every individual falls in exactly one category, and the percents add to 100%.")]
    s+=Fig(figs.fig_transport(),TW*0.88,"Figure 1. The data in Table 2 shown as a bar chart and as a pie chart")
    s+=[P("In a pie chart, the angle of each slice is its relative frequency times 360°. For example, the slice for Car has angle {{0.36\\times 360^{\\circ}=129.6^{\\circ}}}.")]
    s+=Box("Watch out for misleading graphs",[
        "• If the vertical axis of a bar chart does not start at 0, small differences can look huge.",
        "• Pictures that grow in both width and height (or 3-D bars) make the bigger value look much bigger than it is.",
        "• A pie chart of answers where people could choose more than one option is wrong, because the parts do not form one whole."])
    s+=Example("2.1","Building a frequency table")
    s+=[P("Twenty students named their favorite season:"),
        P("Summer, Fall, Summer, Winter, Spring, Summer, Fall, Fall, Summer, Spring, Winter, Summer, Fall, Spring, Summer, Fall, Winter, Spring, Summer, Fall","bodyi"),
        P("Make a frequency table with relative frequencies."),
        Step("Step 1.","Count each category. Summer: 7, Fall: 6, Spring: 4, Winter: 3. Check: {{7+6+4+3=20}}."),
        Step("Step 2.","Divide each count by the total, 20.")]
    s+=Tbl([["Season","Frequency","Relative frequency"],["Summer","7","{{\\dfrac{7}{20}=0.35}}"],["Fall","6","{{\\dfrac{6}{20}=0.30}}"],
            ["Spring","4","{{\\dfrac{4}{20}=0.20}}"],["Winter","3","{{\\dfrac{3}{20}=0.15}}"],["<b>Total</b>","<b>20</b>","<b>1.00</b>"]],colw=[100,90,140])
    s+=[Step("Step 3.","Check that the relative frequencies add to 1: {{0.35+0.30+0.20+0.15=1.00}}. ✓")]+endrule()
    s+=Example("2.2","Reading a bar chart")
    s+=[P("Use Figure 1. (a) What percent of the students walk or bike to school? (b) How many more students come by car than by bus?"),
        Step("(a)","Walk: 9 students. Bike: 6 students. Together: {{9+6=15}}, and {{\\dfrac{15}{50}=0.30}}, so 30% walk or bike."),
        Step("(b)","Car: 18, Bus: 12. The difference is {{18-12=6}} students.")]+endrule()
    s+=Practice(2)
    s+=[Q("2.1","Forty students named their favorite fruit: Apple 14, Banana 10, Orange 6, and the rest chose Grapes. "
               "(a) How many chose Grapes? (b) Find the relative frequency of each fruit. (c) Would a pie chart be a good display? Explain."),
        Q("2.2","A survey asks 100 students which social media apps they use. Students may choose more than one app. The percents for all the apps add up to 170%. "
               "Can these results be shown in a pie chart? What display would you use instead?")]
    s+=Fig(figs.fig_carcolor(),TW*0.62,"Figure 2. For Practice 2.3")
    s+=[Q("2.3","Figure 2 shows the colors of 200 cars in a parking lot. (a) Which color is most common? (b) How many cars were red? "
               "(c) What percent of the cars were not white, black or gray? (d) How many more black cars than blue cars were there?")]
    s+=Fig(figs.fig_misleading(),TW*0.42,"Figure 3. For Practice 2.4")
    s+=[Q("2.4","Store B's manager shows the graph in Figure 3 and says, “Our sales are about three times Store A's sales.” "
               "(a) Why does the graph look this way? (b) By what percent are Store B's sales actually higher than Store A's? (c) How should the graph be fixed?")]
    return s

def story_part3():
    s=[CondPageBreak(3.8*inch),Spacer(1,10),P("Part 3. Displaying Quantitative Data","h1")]
    s+=[P("The <b>distribution</b> of a variable tells us what values the variable takes and how often it takes each value. "
          "For quantitative data we use three main graphs: dotplots, stemplots and histograms."),
        P("3.1 Dotplots","h2"),
        P("To make a <b>dotplot</b>, draw a number line that covers all the data. Then put one dot above the line for each value. "
          "Equal values are stacked on top of each other. Label the axis with the variable name and units.")]
    s+=Fig(figs.fig_quiz(),TW*0.72,"Figure 4. Dotplot of quiz scores. Each dot is one student.")
    s+=[P("From Figure 4 we can read every value. For example, five students scored 8, and the lowest score was 4."),
        P("3.2 Stemplots (stem-and-leaf plots)","h2"),
        P("A <b>stemplot</b> shows the shape of the data and still keeps every value. To make one:"),
        Step("1.","Split each value into a <b>stem</b> (all digits except the last) and a <b>leaf</b> (the last digit). For 47, the stem is 4 and the leaf is 7."),
        Step("2.","Write the stems in a column from smallest to largest, with no gaps (include a stem even if it has no leaves). Draw a vertical line to the right."),
        Step("3.","Write each leaf to the right of its stem. Then put the leaves on each row in order from smallest to largest."),
        Step("4.","Add a <b>key</b> that tells the reader what a stem and leaf mean, such as “4 | 7 means 47 minutes”.")]
    s+=Example("3.1","Making a stemplot")
    s+=[P("Here are the minutes 18 students spent on homework last night:"),
        P("25, 32, 41, 18, 37, 45, 52, 30, 28, 36, 40, 47, 33, 29, 61, 38, 44, 35","bodyi"),
        Step("Step 1.","The values go from 18 to 61, so the stems are 1, 2, 3, 4, 5, 6 (the tens digits)."),
        Step("Step 2.","Place each leaf (the ones digit) next to its stem, then sort each row. Count the leaves: {{1+3+7+5+1+1=18}}. ✓")]
    s+=Stem([("1","8"),("2","5 8 9"),("3","0 2 3 5 6 7 8"),("4","0 1 4 5 7"),("5","2"),("6","1")],"3 | 2 means 32 minutes","Homework time (minutes)")
    s+=[Step("Reading it:","Most students spent between 30 and 49 minutes. The stemplot looks like a sideways histogram, with one peak in the 30s.")]+endrule()
    s+=[P("<b>Split stems.</b> When there are only a few stems and too many leaves on each, we can <b>split</b> each stem into two rows: "
          "leaves 0–4 go on the first row and leaves 5–9 go on the second row. "
          "<b>Back-to-back stemplots</b> put two groups on the same stems, one on each side, so that we can compare them (see Part 8).")]
    s+=Example("3.2","Split stems")
    s+=[P("Ages of 17 customers in a coffee shop: 21, 22, 22, 24, 25, 26, 26, 27, 28, 29, 30, 31, 31, 33, 36, 37, 42. "
          "With ordinary stems there would be only three stems (2, 3, 4), and the stem 2 would hold 10 leaves. Splitting the stems shows the shape better:")]
    s+=Stem([("2","1 2 2 4"),("2","5 6 6 7 8 9"),("3","0 1 1 3"),("3","6 7"),("4","2")],"3 | 6 means 36 years old","Ages (split stems)")
    s+=endrule()
    s+=[P("3.3 Histograms","h2"),
        P("A <b>histogram</b> groups the values into <b>bins</b> (intervals) of equal width and shows how many values fall in each bin. "
          "It is the best choice for large data sets. To make one:"),
        Step("1.","Choose bins of equal width that cover all the data. A value on a boundary goes into the <b>higher</b> bin. For example, with bins 0–20 and 20–40, the value 20 goes in 20–40. (We write the bin as “20 to less than 40”.)"),
        Step("2.","Count how many values fall in each bin (make a frequency table)."),
        Step("3.","Draw a bar for each bin. The bars <b>touch</b>, because the horizontal axis is a number line with no gaps. The height is the count (or the relative frequency, for a <b>relative frequency histogram</b>).")]
    s+=Example("3.3","Making a histogram")
    s+=[P("Here are the numbers of text messages sent in one day by 30 students, already sorted:"),
        P(", ".join(map(str,texts)),"bodyi"),
        Step("Step 1.","The values go from 3 to 126. Bins of width 20 starting at 0 work well: 0 to <20, 20 to <40, ..., 120 to <140."),
        Step("Step 2.","Count the values in each bin.")]
    edges=list(range(0,141,20)); cnt=[sum(1 for x in texts if a<=x<a+20) for a in edges[:-1]]
    rows=[["Number of texts"]+[f"{a} to &lt;{a+20}" for a in edges[:-1]]+["Total"],["Frequency"]+[str(c) for c in cnt]+[str(sum(cnt))]]
    s+=Tbl(rows,colw=[86]+[52]*7+[42],fs=9)
    s+=[Step("Step 3.","Draw the bars. Their heights are the counts in the table.")]
    s+=Fig(figs.fig_texts(),TW*0.72,"Figure 5. Histogram of the number of text messages sent by 30 students")
    s+=endrule()
    s+=[P("3.4 Bar chart or histogram? Which graph to use?","h2"),
        P("A bar chart is for <b>categorical</b> data: the bars stand for categories and have gaps. "
          "A histogram is for <b>quantitative</b> data: the bars stand for intervals on a number line and touch.")]
    s+=Tbl([["Graph","Best for","Keeps every value?"],["Dotplot","small data sets (up to about 50 values)","Yes"],
            ["Stemplot","small data sets (up to about 50 values)","Yes"],["Histogram","large data sets","No (only the counts per bin)"]],colw=[90,230,140])
    s+=Practice(3)
    s+=[Q("3.1","Fifteen students reported their number of siblings: 0, 1, 1, 2, 1, 3, 0, 2, 1, 1, 4, 2, 0, 1, 2. "
               "(a) Make a dotplot. (b) How many students have at least 2 siblings? (c) Do the data pile up on the left or on the right?"),
        Q("3.2","Here are 15 test scores: 67, 72, 75, 78, 81, 81, 84, 86, 88, 89, 90, 93, 95, 98, 59. "
               "(a) Make a stemplot with a key. (b) How many students scored in the 80s? (c) Which score stands a bit apart from the others?"),
        Q("3.3","Resting pulse rates (beats per minute) of 20 adults: 58, 61, 62, 63, 64, 66, 67, 67, 68, 69, 70, 71, 72, 72, 74, 75, 77, 79, 82, 86. "
               "(a) Why is a stemplot with ordinary stems not very helpful here? (b) Make a stemplot with split stems."),
        Q("3.4","Weights (grams) of 25 apples: 142, 150, 155, 158, 161, 163, 165, 166, 168, 170, 171, 172, 174, 175, 177, 178, 180, 182, 185, 188, 190, 194, 199, 205, 212. "
               "(a) Make a frequency table with bins 140 to <150, 150 to <160, and so on. (b) Draw the histogram. "
               "(c) The median is the middle (13th) value. Which bin contains it?")]
    s+=Fig(figs.fig_runners(),TW*0.66,"Figure 6. For Practice 3.5")
    s+=[Q("3.5","Figure 6 is a histogram of the ages of runners in a race. Each bin includes its left end but not its right end. "
               "(a) How many runners are there? (b) How many runners were 40 or older? What percent is that? "
               "(c) Which bin contains the median age? (With 40 values, the median is halfway between the 20th and 21st values.) (d) Can you tell the exact age of the oldest runner from the histogram? Explain.")]
    return s
