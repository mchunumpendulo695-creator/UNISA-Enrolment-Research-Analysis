import pandas as pd
import sklearn.linear_model as sk
import matplotlib.pyplot as plt

#Project 1
uni_file = pd.read_excel(r"C:\Users\hp\Documents\Python Codes\Data\UNISA_Enrolments_Tidy.xlsx")
print(uni_file.to_string())

print()
remove= uni_file.fillna(0)
rem_dup = remove.drop_duplicates()
yrs_enr = rem_dup[["Year", "Unisa Enrolment Total"]]
yrs_enr = yrs_enr.drop_duplicates()
print(yrs_enr)

print()
sort_enr = yrs_enr.sort_values("Unisa Enrolment Total", ascending=True)
print(f"Highest enrolment year: {sort_enr.iloc[-1]["Year"]}")
print()
print(f"Lowest enrolment year: {sort_enr.iloc[0]["Year"]}")
print()
for i in range(len(yrs_enr)-1):
    new_enr = yrs_enr.iloc[i+1]["Unisa Enrolment Total"]
    old_enr = yrs_enr.iloc[i]["Unisa Enrolment Total"]

    enr_change = new_enr-old_enr

    print(f"Enrolment difference from {yrs_enr.iloc[i]["Year"]} to {yrs_enr.iloc[i+1]["Year"]} is {enr_change}")
print()
for i in range(len(yrs_enr)-1):
    new_enr = yrs_enr.iloc[i+1]["Unisa Enrolment Total"]
    old_enr = yrs_enr.iloc[i]["Unisa Enrolment Total"]

    perc_change = ((new_enr-old_enr)/old_enr)*100

    print(f"Percentage difference from {yrs_enr.iloc[i]["Year"]} to {yrs_enr.iloc[i+1]["Year"]} is {round(perc_change,2)}%")
print()
avg_enr = yrs_enr["Unisa Enrolment Total"].mean()
print(f"Average annual enrolment: {round(avg_enr,0)} people")
print()

#Project 2
grad_file = pd.read_excel(r"C:\Users\hp\Documents\Python Codes\Data\UNISA_Graduations_Tidy.xlsx")

grad_file = grad_file.fillna(0)

enrol_grad = grad_file[grad_file["Year"] == 2022][["College","Year","College Graduations","College Enrolment"]]

enrol_grad["Graduation Rate"] = (enrol_grad["College Graduations"]/enrol_grad["College Enrolment"])*100

grad_rate = enrol_grad.sort_values("Graduation Rate",ascending=False)

print(f"College with the largest graduation rate is {grad_rate.iloc[0]['College']} with {round(grad_rate.iloc[0]['Graduation Rate'],2)}%")
print()

print(f"College with the smallest graduation rate is {grad_rate.iloc[-1]['College']} with {round(grad_rate.iloc[-1]['Graduation Rate'],2)}%")
print()

enrol_grad["Graduation Difference"] = enrol_grad["College Enrolment"] - enrol_grad["College Graduations"]

grad_diff = enrol_grad.sort_values("Graduation Difference",ascending=False)
print("Ranking by Graduation Rate")
print(f"College with the largest graduation difference is {grad_diff.iloc[0]['College']} with {grad_diff.iloc[0]['Graduation Difference']}")
print()

grad_rate = enrol_grad.sort_values("Graduation Rate",ascending=False)

for i in range(len(grad_rate)):
    print(f"{i+1}. {grad_rate.iloc[i]['College']} - {round(grad_rate.iloc[i]['Graduation Rate'],2)}%")

enrol_grad.plot.bar(x="College", y="Graduation Rate", color="green")
plt.title("Graduation Rate by College (2022)")
plt.xlabel("College")
plt.ylabel("Graduation Rate (%)")
plt.xticks(rotation=15,fontsize=5)
plt.grid(True, axis="y")
plt.savefig("Graduation_Rate_by_College")
#plt.show()

enrol_grad.plot.bar(x="College", y="Graduation Difference", color="blue")
plt.title("Graduation Difference by College (2022)")
plt.xlabel("College")
plt.ylabel("Graduation Difference (People)")
plt.xticks(rotation=15, fontsize=5)
plt.grid(True, axis="y")
plt.savefig("Graduation_Difference_by_College")
#plt.show()
print()
print("According to my analysis, Occassional College has the biggest gap because it had the lowest graduation rate.\nEven though Education College has the lagest difference between enrolment and graduates,\nit is due to the large number of people in Education College.")
print()

#Project 3 
re_pub = pd.read_excel(r"C:\Users\hp\Documents\Python Codes\Data\Unisa_publication.xlsx")

re_pub = re_pub[re_pub["Institution"] == "UNISA"][["Year","Publications"]]
print(re_pub)
print()
re_grad = pd.read_excel(r"C:\Users\hp\Documents\Python Codes\Data\Unisa M and D graduates.xlsx")

re_master = re_grad[re_grad["Degree"]=="Masters"][["Year","Graduates"]]
print(re_master)
print()
print(re_master.describe())
print()
re_PhD = re_grad[re_grad["Degree"]=="Doctoral "][["Year","Graduates"]]
print(re_PhD)
print()
print(re_PhD.describe())
print()
sort_grad = re_master.sort_values("Graduates",ascending=False)
print(f"Year with highest Master ouput: {sort_grad.iloc[0]["Year"]}")
print()
sort_grad = re_PhD.sort_values("Graduates",ascending=False)
print(f"Year with highest PhD ouput: {sort_grad.iloc[0]["Year"]}")
print()
for i in range(len(re_master)-1):
    new_grad = re_master.iloc[i+1]["Graduates"]
    old_grad = re_master.iloc[i]["Graduates"]

    grad_change = new_grad - old_grad

    print(f"Enrolment difference in Master Graduates from {re_master.iloc[i]["Year"]} to {re_master.iloc[i+1]["Year"]} is {round(grad_change)}")
print() 
for i in range(len(re_PhD)-1):
    new_gra = re_PhD.iloc[i+1]["Graduates"]
    old_gra = re_PhD.iloc[i]["Graduates"]

    gra_change = new_gra - old_gra

    print(f"Gradutes difference in PhD Graduates from {re_PhD.iloc[i]["Year"]} to {re_PhD.iloc[i+1]["Year"]} is {round(gra_change)}") 
print() 

re_master.plot.line(x="Year", y="Graduates", color="green")
plt.title("Master Graduates by year")
plt.xlabel("Year")
plt.ylabel("Master Graduates")
plt.grid(True, axis="y")
plt.savefig("Master Graduates by year")
plt.show()

re_PhD.plot.line(x="Year", y="Graduates", color="blue")
plt.title("Phd Graduates by year")
plt.xlabel("Year")
plt.ylabel("PhD Graduates")
plt.grid(True, axis="y")
plt.savefig("PhD Graduates by year")
plt.show()
print()

print("According to my analysis Unisa's research performance over time is going to increase\nPhD Researchers performance is excelent with Geometric Growth Curve.\nI would recommend they investigate further in Master Researchers with a Logistic Growth Curve")
print()

#Project 4

x = yrs_enr[["Year"]]
y = yrs_enr["Unisa Enrolment Total"]

learn = sk.LinearRegression()
learn.fit(x,y)

user = int(input("Enter the year to predict Unisa enrolment: "))

predictions=learn.predict([[user]])[0]
 
print(f"The predicted enrolment  is {round(predictions)}")
print()
print("Due to the data not being perfectly linear (fluctating) we can't get a perfect prediction only a rough estimate")





















