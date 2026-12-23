# Orphanage Home Management System

A Class 12 Informatics Practices project using **Python, CSV files, Pandas and Matplotlib**. The menu reads and updates 12 files in [data/](data/). Everything runs locally without a database server, account or password.

The sample has **35 fictional child records**. Of these, 32 are in care and 3 have completed adoption records. All names, contacts and order references are fictional. Use made-up details for every exercise.

[Project report and viva questions](PROJECT_REPORT.md) · [Python program](main.py) · [Sample child records](data/children.csv)

## Python topics used

The program imports only `pandas` and `matplotlib.pyplot`. A `while` loop displays the menu, and `if`, `elif` and `else` select the task. Each form uses a list of questions and a dictionary of answers.

| Where to look | Concept to explain |
|---|---|
| Options 1, 2 and 16 | Read a CSV file, add or update a row with `.loc`, then save the DataFrame with `index=False`. |
| Options 6 and 7 | Use ID numbers as row labels to display related records. |
| Option 24 | Filter rows, group them, count records, add amounts and draw bar and line charts. |

For the textbook topics, see the [2026–27 CBSE IP curriculum](https://cbseacademic.nic.in/web_material/CurriculumMain27/SecPart2/Informatics_Practices_SecP2_2026-27.pdf#page=5) and [NCERT Class XII Informatics Practices](https://ncert.nic.in/textbook.php?leip1=0-7), chapters 2–4.

## Run on Windows

1. Download the project using **Code → Download ZIP** on GitHub. Extract the whole folder.
2. Open a terminal in the folder containing `main.py`, `requirements.txt` and `data`.
3. With Python installed, run the following commands. You only need the first one when setting up the project.

```powershell
py -m pip install -r requirements.txt
py main.py
```

If you use IDLE, open `main.py` in the editor and press **F5** after installing the libraries. The program uses relative paths such as `data/children.csv`, so start it from the extracted project folder. On macOS or Linux, use `python3` in place of `py`.

## Try the menu

| Options | Task |
|---|---|
| 1–6 | View or add children and guardians, then link their IDs and view relationships. |
| 7–9 | Record admission requests and a staff member's review. |
| 10–12 | Add staff, display staff records or change work status. |
| 13–16 | Enter donations and expenses, check stock or update quantities. |
| 17–22 | Record fictional adoption applications, review outcomes, child clearance and completed cases. |
| 23 | Display a separate sample of anonymous support totals. |
| 24 | View six charts in order. Close each chart to see the next one. |
| 0 | Exit. Changes are saved as you make them. |

### Quick demonstration

Choose `15` and find item 1, Rice bags. The starting quantity is 18. Choose `16`, enter `1` for the item ID and change the quantity to `20`. Exit with `0`, run the program again and choose `15`. The new quantity comes from [inventory.csv](data/inventory.csv).

## What the charts show

Option `24` reads the latest CSV files. Pandas counts records and adds amounts, then Matplotlib draws five bar charts and one line chart.

| Chart | Result in the original sample |
|---|---|
| Children in care by school class | 32 children across 12 classes |
| Admission applications by status | 5 under review, 3 received and 2 closed |
| Monthly donations | ₹52,700 in 2025 |
| Expenses by category | ₹1,04,900 in total, including ₹57,500 for food |
| Completed adoptions by year | One each in 2023, 2024 and 2025 |
| Anonymous support totals | A separate snapshot of 32 children in care and 2 anonymous support cases |

## Working with the CSV files

- Keep `data/` beside `main.py`. Maintain the original file names, column order and ID columns.
- Use the menu for edits. Enter choices exactly as shown, including capital letters. Enter dates as `YYYY-MM-DD` and amounts in rupees.
- Close the CSV files in Excel before saving and run one copy of the program at a time. Changes to related files are saved in sequence, so a file error can leave an update incomplete.
- Keep a spare copy of `data/` if you want to repeat the demonstration. To reset, close the program and restore all 12 files together from a fresh download. This replaces local edits.
- The adoption exercise records review outcomes supplied by a person. It cannot assess eligibility or verify documents. The separate support file contains only totals, with no individual names or child IDs.

This project is for classroom use. Never enter real children's or families' information.
