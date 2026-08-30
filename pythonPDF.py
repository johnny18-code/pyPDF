from fpdf import FPDF
import pandas as pd  # data analysis library -- parsing ?? data

jpdf = FPDF("portrait", unit='mm', format="A4")
jpdf.set_auto_page_break(auto=False, margin=0)  # don't break page

df = pd.read_csv("topic.csv")  # headers where disregarded?
for index, row in df.iterrows():
    # row = object / dictionary?
    # or make it a list?
    # test tete
    print(row["topic"])
    print(row["pages"])
    print(row["order"])
    TopicString = row["topic"]
    jpdf.add_page()  # blan page set
    jpdf.set_font(family="Times", style="B", size=12)
    # set_text_color(x,x,x) rgb
    jpdf.cell(w=0, h=12, txt=TopicString, ln=1, align="L")
    jpdf.line(10, 22, 200, 22)  # horizontal line?like line hr?
    jpdf.cell(w=0, h=12, txt="Main Topic", ln=1, align="L")

    # break line?
    jpdf.ln(250)  # mm away from top?
    jpdf.set_text_color(180, 180, 180)
    jpdf.cell(w=0, h=12, txt="Main Topic - Test", ln=1, align="R")
    for i in range(1, int(row["pages"])):
        jpdf.add_page()
        jpdf.set_text_color(0, 0, 0)
        jpdf.set_font(family="Times", style="B", size=12)
        jpdf.cell(w=0, h=12, txt="Extra Page", ln=1, align="L")
        jpdf.cell(w=0, h=12, txt="Sub-Topic", ln=1, align="L")


# cell() where you add content?
# combination if you want to change fonts of the current cel need to set_font before hand
# every set for cell -- c_margin
jpdf.output("otuput.pdf")
