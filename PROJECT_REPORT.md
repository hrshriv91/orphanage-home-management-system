# Orphanage Home Management System
Class 12 Informatics Practices project report

## 1. Introduction

How many children in care need Class 2 books? How much did the home spend on food? A staff member could answer these questions by checking several paper registers. This project shows how a Python program can answer them using records stored in CSV files.

The sample contains **35 fictional child records**. Of these, 32 have the status `In Care` and 3 have the status `Adopted`. All names, contact details and order references are fictional. Use only made-up data for the demonstration.

## 2. Objectives

- Store and update records in CSV files using Pandas.
- Link children with their guardians using ID numbers.
- Keep admission applications and staff reviews together through a common application ID.
- Record staff, donations, expenses and supply quantities.
- Keep adoption records separate from admission requests and record decisions made by people.
- Use six charts to explain the sample data while keeping sensitive support counts anonymous.

## 3. Problem and proposed solution

Counting every child in the register would overestimate how many school supplies the home needs. The program first selects the rows where `care_status` is `In Care`. It then counts those rows by `school_class`. The sample has three such children in Class 2.

The same menu lets a user add records and change existing ones. Pandas reads the relevant CSV file into a DataFrame, a table of rows and columns in memory. The program saves the edited DataFrame back to the file so that the changes remain after it closes.

## 4. Tools and concepts

| Topic and reading | Where it appears in the project |
|---|---|
| [CBSE IP, Class XI, Unit 2](https://cbseacademic.nic.in/web_material/CurriculumMain27/SecPart2/Informatics_Practices_SecP2_2026-27.pdf#page=2) | The menu uses input, loops, conditions, lists and dictionaries. |
| [NCERT Class XII IP, Chapter 2](https://ncert.nic.in/textbook/pdf/leip102.pdf) | Pandas reads and writes CSV files. The program uses labels and conditions to select rows. |
| [NCERT Class XII IP, Chapter 3](https://ncert.nic.in/textbook/pdf/leip103.pdf) | `groupby()` groups rows so the program can count children by class or add expenses by category. |
| [NCERT Class XII IP, Chapter 4](https://ncert.nic.in/textbook/pdf/leip104.pdf) | Matplotlib draws five bar charts and one line chart with titles and axis labels. |

The loop `while choice != "0":` keeps the menu running. The `questions` dictionary lists the fields for each form. A loop asks for each value using `input()`, and `if`, `elif` and `else` check the answers. The `answer` dictionary stores them by field name.

## 5. Main features

The program has 24 numbered options. Option `0` exits.

| Menu options | What the user can do |
|---|---|
| 1–6 | View or add children and guardians, link their IDs and display relationships. |
| 7–9 | View or add admission applications and enter a staff member's checklist and decision. |
| 10–12 | View staff, add a staff member or change a work status. |
| 13–16 | Record donations and expenses, view supplies and update a quantity. |
| 17–20 | View or add prospective adoptive applicants, update document and home study checks, and record the applicant's eligibility result and the child's clearance. |
| 21–22 | Record a completed adoption with an order date and reference, or view completed cases. |
| 23 | View anonymous support totals. |
| 24 | Display all six charts. |

The adoption exercise records decisions entered by a person. For a completed case, the program checks that the applicant is marked `Verified Eligible`, the child is marked `Legally Free for Adoption` and the child is still `In Care`. It does not decide eligibility, match families with children or verify documents. Use fictional details only.

## 6. CSV file design

The `data/` folder contains 12 CSV (comma-separated values) files. The first row lists the column names. Each following row holds one record.

| File | Information stored |
|---|---|
| [children.csv](data/children.csv) | Child ID, name, age, gender, class, admission date, care status and clearance status |
| [guardians.csv](data/guardians.csv) | Guardian ID, name, contact and address |
| [child_guardians.csv](data/child_guardians.csv) | Child ID, guardian ID and relationship |
| [applications.csv](data/applications.csv) | Admission details, guardian ID and application status |
| [application_reviews.csv](data/application_reviews.csv) | Application ID, checklist and staff decision |
| [adoptive_applications.csv](data/adoptive_applications.csv) | Applicant and household details, submission date and review results |
| [adoption_cases.csv](data/adoption_cases.csv) | Child ID, applicant ID, order date and reference |
| [staff.csv](data/staff.csv) | Staff ID, name, job title, contact and work status |
| [donations.csv](data/donations.csv) | Donor, date, amount and purpose |
| [expenses.csv](data/expenses.csv) | Date, category, amount and description |
| [inventory.csv](data/inventory.csv) | Item ID, item name, quantity and reorder level |
| [support_summary.csv](data/support_summary.csv) | Anonymous totals by service, without child names or IDs |

Each row of `child_guardians.csv` links a child ID and a guardian ID. Option 6 looks up each name using the ID as a row label. For example, the following code finds the child with ID 2 and calculates the next available child ID.

```python
import pandas as pd

children = pd.read_csv("data/children.csv")
children.index = children["child_id"]
print(children.loc[2, "name"])
print(max(children["child_id"]) + 1)
```

The sample gives `Ananya Verma` and `36`. After an edit, `children.to_csv("data/children.csv", index=False)` saves the rows without duplicating the ID column.

## 7. Charts and their use

Option 24 uses Pandas to count records or add amounts before Matplotlib draws the charts. The following figures come from the original sample files.

### 1. Children by school class

The bar chart counts children in care by class. The bars add up to 32. Staff could use these numbers to plan books and tutoring.

### 2. Admission applications by status

The bar chart shows 5 applications under review, 3 received and 2 closed. The application status and the staff member's review decision are separate fields.

### 3. Donations by month

The line chart groups donation dates by year and month (`YYYY-MM`). This keeps January in different years separate. The sample shows ₹2,500 in January 2025 and ₹7,000 in December 2025.

### 4. Expenses by category

The bar chart compares spending across categories. The three food expenses total ₹57,500 (₹18,000 + ₹19,400 + ₹20,100). These two calculations show how the number of entries differs from the amount spent.

```python
import pandas as pd

expenses = pd.read_csv("data/expenses.csv")
counts = expenses.groupby("category")["expense_id"].count()
totals = expenses.groupby("category")["amount"].sum()
print(counts["Food"], totals["Food"])
```

### 5. Completed adoptions by year

The bar chart groups completed cases by the year of the final order. The sample has one case each in 2023, 2024 and 2025.

### 6. Anonymous support totals

The bar chart reads a separate summary with 32 children in care and 2 anonymous juvenile-justice support cases. The two cases are a separate service count. No child record identifies anyone receiving that service.

## 8. How to use the program

1. Install Python and extract the whole project ZIP. Keep `main.py`, `requirements.txt` and `data/` together.
2. Open a Windows terminal in the extracted folder containing `main.py`. Run `py -m pip install -r requirements.txt` once to install Pandas and Matplotlib.
3. Run `py main.py` from that same folder. Alternatively, open the extracted `main.py` in IDLE and press **F5**.
4. Enter `1` to view the children or `24` to see the charts. Each `plt.show()` displays one chart. Close it to see the next one. After the sixth chart closes, the menu appears again.
5. Enter `0` to exit. The program saves edits in the CSV files as you make them.

## 9. Testing by a student

Use a copy of the project folder so the original sample stays available.

| Test | Expected result |
|---|---|
| Select 1 and 24 before editing the sample. | There are 35 child records. The class chart counts the 32 children in care. |
| Add a fictional child with option 2, exit and restart. Select 1. | The new child appears with ID 36. |
| Add a guardian with option 4, link the IDs with 5 and view the result with 6. | Both names and their relationship appear together. |
| Add an admission request with 8, enter a review with 9 and view it with 7. | The decision appears alongside the correct application. |
| Add a staff member with 11 and change their status with 12. Update an item with 16. | Options 10 and 15 show the changes. |
| Add a donation and an expense with 13 and 14. | Option 24 includes the amounts in the correct month and category. |
| Add an applicant with 18 and leave their eligibility pending. Try option 21 with that ID and a child in care. | The program stops the entry. Option 22 still shows the original three cases. |
| View option 23. | The service totals contain no child names or IDs. |

## 10. Limitations and future improvements

Only one person should edit the files at a time. Keep a backup of `data/` and close any CSV files open in a spreadsheet before saving changes. The program writes one file at a time. If a file is missing or a save fails, the program cannot recover automatically. Restore the backup if the files become inconsistent.

This classroom demonstration cannot protect real case records or validate official decisions. Never add real children's or families' details to the project. Possible improvements include searching by name and creating a backup before each edit.

## 11. Conclusion

CSV files let the program keep changes between sessions. Shared IDs connect related records, and Pandas can answer questions about the data before Matplotlib displays the results. For example, one filter explains why the class chart counts 32 children even though the register holds 35 records.

## 12. Viva preparation

**Why use CSV files?**

They store small tables as readable text. Pandas can open and save them directly, so the sample records travel with the project folder.

**What is the difference between a CSV file and a DataFrame?**

A CSV file stores rows on disk. A DataFrame is the table Python works with in memory. Changes become permanent when the program writes them to the file.

**Why use `index=False` when saving?**

The files already have ID columns. This setting keeps Pandas from writing its own row labels as another column.

**Why use the highest ID plus one instead of counting rows?**

If the IDs are 1, 2 and 4, counting the rows and adding 1 would repeat ID 4. Adding 1 to the highest ID gives 5.

**Why keep guardian details in a separate file?**

One guardian can be linked to several children. A separate file lets us store that guardian's contact details once and match the ID when needed.

**How do counts and sums differ?**

After grouping by category, `count()` counts the expense IDs and `sum()` adds the amounts. The sample has three food expenses totalling ₹57,500.

**Who decides adoption eligibility?**

The program records a result entered after an authorised review. It checks the recorded statuses before saving a completed case.

**Why keep the support figures anonymous?**

The chart needs only totals. Linking sensitive information to a child's name or ID would disclose information that the chart does not need.

## 13. References

- [CBSE Class XII Informatics Practices curriculum, 2026–27, Unit 1 and project work](https://cbseacademic.nic.in/web_material/CurriculumMain27/SecPart2/Informatics_Practices_SecP2_2026-27.pdf#page=6)
- [Python documentation](https://docs.python.org/3/)
- [Pandas documentation](https://pandas.pydata.org/docs/)
- [Matplotlib documentation](https://matplotlib.org/stable/)
- [Ministry of Women and Child Development, CARA guidance](https://www.wcd.gov.in/prospective-adoptive-parents/cara)
- [Adoption Regulations, 2022](https://cara.wcd.gov.in/PDF/adoption_regulations_2022_2709.pdf)
- [Schedule VI, online registration and document list](https://cara.wcd.gov.in/pdf/schedule/6.pdf)
- [CARINGS portal](https://carings.wcd.gov.in/)
