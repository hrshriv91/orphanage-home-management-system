# Orphanage Home Management System
# Class 12 Informatics Practices project | Use fictional records only.

from datetime import date
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# Keep the CSV files beside main.py even when running from IDLE.
DATA_DIR = Path(__file__).resolve().parent / "data"


def read_data(name):
    # Keep leading zeros in contacts and references. Allow rupees and paise.
    return pd.read_csv(DATA_DIR / (name + ".csv"), keep_default_na=False,
                       dtype={"phone": str, "order_reference": str, "amount": float})


def save_files(changes):
    # Prepare the new files first. If a file is locked, undo any related saves.
    originals = {}
    saved = []
    try:
        for name, frame in changes.items():
            path = DATA_DIR / (name + ".csv")
            originals[path] = path.read_bytes()
            frame.to_csv(path.with_suffix(".tmp"), index=False)

        for path in originals:
            path.with_suffix(".tmp").replace(path)
            saved.append(path)
    except OSError:
        for path in saved:
            path.write_bytes(originals[path])
        raise
    finally:
        for path in originals:
            path.with_suffix(".tmp").unlink(missing_ok=True)


def next_id(frame, column):
    if frame.empty:
        return 1
    return int(frame[column].max()) + 1


def show_rows(frame):
    if frame.empty:
        print("No records found.")
    else:
        print(frame.to_string(index=False))


def required(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError("Please enter a value.")
    return value


def number(prompt):
    value = int(input(prompt))
    if value < 0:
        raise ValueError("Please enter a non-negative whole number.")
    return value


def read_date(prompt):
    value = input(prompt).strip()
    if len(value) != 10 or date.fromisoformat(value).isoformat() != value:
        raise ValueError("Use YYYY-MM-DD for dates.")
    return value


def read_amount():
    amount = float(input("Amount in rupees: "))
    if not 0 < amount < float("inf") or round(amount, 2) != amount:
        raise ValueError("Use a positive amount with up to two decimal places.")
    return amount


def choose(prompt, options):
    answer = input(prompt + " (" + "/".join(options) + "): ").strip()
    for option in options:
        if answer.lower() == option.lower():
            return option
    raise ValueError("Choose one of the listed options.")


# Children and guardians

def view_children():
    children = read_data("children")
    show_rows(children.sort_values("child_id"))


def add_child():
    print("\nAdd a child record")
    name = required("Child name: ")
    age = number("Age: ")
    gender = input("Gender (optional): ").strip()
    school_class = number("School class: ")
    admission_date = read_date("Admission date (YYYY-MM-DD): ")

    children = read_data("children")
    child_id = next_id(children, "child_id")
    children.loc[len(children)] = [
        child_id, name, age, gender, school_class, admission_date,
        "In Care", "Not Assessed or Not Declared"
    ]
    save_files({"children": children})
    print("Child saved with ID", child_id)


def view_guardians():
    show_rows(read_data("guardians").sort_values("guardian_id"))


def add_guardian():
    print("\nAdd a parent or guardian record")
    name = required("Parent/guardian name: ")
    phone = input("Demo contact number: ").strip()
    address = input("Demo address or area: ").strip()

    guardians = read_data("guardians")
    guardian_id = next_id(guardians, "guardian_id")
    guardians.loc[len(guardians)] = [guardian_id, name, phone, address]
    save_files({"guardians": guardians})
    print("Guardian saved with ID", guardian_id)


def link_guardian():
    print("\nLink a child with a parent or guardian")
    child_id = number("Child ID: ")
    guardian_id = number("Parent/guardian ID: ")
    relationship = required("Relationship to child: ")

    children = read_data("children")
    guardians = read_data("guardians")
    if child_id not in children["child_id"].values:
        print("Child record was not found.")
        return
    if guardian_id not in guardians["guardian_id"].values:
        print("Guardian record was not found.")
        return

    links = read_data("child_guardians")
    link_id = next_id(links, "link_id")
    links.loc[len(links)] = [link_id, child_id, guardian_id, relationship]
    save_files({"child_guardians": links})
    print("Guardian linked to child.")


def view_child_guardians():
    # Match IDs to put the child's and guardian's names on the same row.
    children = read_data("children").rename(columns={"name": "child_name"})
    guardians = read_data("guardians").rename(columns={"name": "guardian_name"})
    links = read_data("child_guardians")
    joined = links.merge(children, on="child_id").merge(guardians, on="guardian_id")
    columns = ["child_name", "guardian_name", "relationship", "phone"]
    show_rows(joined[columns].sort_values("child_name"))


# Admission applications

def view_applications():
    applications = read_data("applications")
    reviews = read_data("application_reviews")
    joined = applications.merge(reviews, on="application_id", how="left")
    columns = ["application_id", "applicant_name", "age", "application_status", "decision"]
    show_rows(joined[columns].sort_values("application_id"))


def add_application():
    print("\nRecord a new admission application")
    name = required("Applicant name: ")
    age = number("Age: ")
    gender = input("Gender (optional): ").strip()
    guardian_name = required("Parent/guardian name: ")
    phone = input("Parent/guardian demo contact: ").strip()
    relationship = required("Relationship to applicant: ")

    guardians = read_data("guardians")
    applications = read_data("applications")
    reviews = read_data("application_reviews")

    guardian_id = next_id(guardians, "guardian_id")
    guardians.loc[len(guardians)] = [guardian_id, guardian_name, phone, "Application record"]

    application_id = next_id(applications, "application_id")
    applications.loc[len(applications)] = [
        application_id, name, age, gender, guardian_id, relationship, "Under Review"
    ]
    reviews.loc[len(reviews)] = [
        application_id, "Not checked", "Not checked", "Not checked", "Pending"
    ]
    save_files({"guardians": guardians, "applications": applications,
                "application_reviews": reviews})
    print("Application saved for staff review. Application ID", application_id)


def review_application():
    print("\nUpdate the human review checklist")
    application_id = number("Application ID: ")
    reviews = read_data("application_reviews")
    match = reviews["application_id"] == application_id
    if not match.any():
        print("Application review was not found.")
        return

    checks = ["Yes", "No", "Not checked"]
    reviews.loc[match, "care_need_checked"] = choose("Care need checked?", checks)
    reviews.loc[match, "documents_checked"] = choose("Documents checked?", checks)
    reviews.loc[match, "guardian_contacted"] = choose("Guardian contacted?", checks)
    reviews.loc[match, "decision"] = choose("Decision by staff",
                                             ["Pending", "Eligible", "Not eligible"])
    save_files({"application_reviews": reviews})
    print("Review checklist updated. The decision was entered by staff.")


# Adoption records for the classroom demonstration

def view_adoption_applications():
    applicants = read_data("adoptive_applications")
    columns = ["applicant_id", "applicant_name", "applicant_age", "applicant_type",
               "application_status", "documents_status", "home_study_status",
               "eligibility_status"]
    show_rows(applicants[columns].sort_values("applicant_id"))


def add_adoption_application():
    print("\nProspective adoptive parent form. Use fictional details only.")
    name = required("Applicant name (or lead applicant name for a couple): ")
    age = number("Applicant age: ")
    applicant_type = choose("Applicant type", ["Single", "Couple"])
    marital_status = input("Marital status: ").strip()
    consent = choose("Spouse consent", ["Yes", "No", "Not applicable"])
    phone = input("Demo contact number: ").strip()
    address = input("Demo address or area: ").strip()
    occupation = input("Occupation: ").strip()
    family_children = number("Number of children currently in family: ")
    submitted = read_date("Date (YYYY-MM-DD): ")

    applicants = read_data("adoptive_applications")
    applicant_id = next_id(applicants, "applicant_id")
    applicants.loc[len(applicants)] = [
        applicant_id, name, age, applicant_type, marital_status, consent,
        phone, address, occupation, family_children, submitted,
        "Pending", "Pending", "Pending", "Submitted"
    ]
    save_files({"adoptive_applications": applicants})
    print("Demo application saved. Applicant ID", applicant_id)


def review_adoption_application():
    print("\nRecord checklist results from an authorised review")
    applicant_id = number("Adoption applicant ID: ")
    applicants = read_data("adoptive_applications")
    match = applicants["applicant_id"] == applicant_id
    if not match.any():
        print("Adoption applicant record was not found.")
        return

    documents = choose("Required documents checked?", ["Pending", "Checked"])
    home_study = choose("Home study report status", ["Pending", "Complete"])
    eligibility = choose("Official eligibility result",
                         ["Pending", "Verified Eligible", "Not Eligible"])
    status = choose("Application status",
                    ["Submitted", "In Review", "Referred", "Finalized", "Closed"])

    applicants.loc[match, "documents_status"] = documents
    applicants.loc[match, "home_study_status"] = home_study
    applicants.loc[match, "eligibility_status"] = eligibility
    applicants.loc[match, "application_status"] = status
    save_files({"adoptive_applications": applicants})
    print("Checklist saved. The program does not decide eligibility.")


def record_official_child_clearance():
    child_id = number("Child ID: ")
    children = read_data("children")
    match = children["child_id"] == child_id
    if not match.any():
        print("Child record was not found.")
        return

    decision = choose("Has the CWC declared this child legally free for adoption?",
                      ["Yes", "No"])
    if decision == "Yes":
        legal_status = "Legally Free for Adoption"
    else:
        legal_status = "Not Assessed or Not Declared"

    children.loc[match, "adoption_legal_status"] = legal_status
    save_files({"children": children})
    print("The entered official clearance status was saved.")


def record_completed_adoption():
    print("\nRecord a completed adoption after official approval")
    applicant_id = number("Adoptive applicant ID: ")
    child_id = number("Child ID: ")

    applicants = read_data("adoptive_applications")
    children = read_data("children")
    cases = read_data("adoption_cases")
    applicant = applicants["applicant_id"] == applicant_id
    child = children["child_id"] == child_id

    if not applicant.any():
        print("Adoptive applicant record was not found.")
        return
    if not child.any():
        print("Child record was not found.")
        return
    if applicants.loc[applicant, "eligibility_status"].iloc[0] != "Verified Eligible":
        print("Record the official eligibility result before continuing.")
        return
    if children.loc[child, "adoption_legal_status"].iloc[0] != "Legally Free for Adoption":
        print("Record official child clearance before continuing.")
        return
    care_status = children.loc[child, "care_status"].iloc[0]
    if child_id in cases["child_id"].values or care_status != "In Care":
        print("This child already has an adoption record or is no longer in care.")
        return

    order_date = read_date("Final adoption order date (YYYY-MM-DD): ")
    order_reference = required("Fictional order reference: ")
    case_id = next_id(cases, "adoption_id")
    cases.loc[len(cases)] = [case_id, child_id, applicant_id, order_date, order_reference]
    children.loc[child, "care_status"] = "Adopted"
    applicants.loc[applicant, "application_status"] = "Finalized"
    save_files({"adoption_cases": cases, "children": children,
                "adoptive_applications": applicants})
    print("Completed adoption saved with case ID", case_id)


def view_completed_adoptions():
    cases = read_data("adoption_cases")
    show_rows(cases.sort_values("order_date"))


def support_totals():
    # This separate sample contains totals only, with no child names or IDs.
    summary = read_data("support_summary")
    return summary.groupby("support_category")["child_count"].sum()


def view_support_summary():
    print("Anonymous support totals from the separate sample file")
    show_rows(support_totals().reset_index())


# Staff, donations, expenses and inventory

def view_staff():
    show_rows(read_data("staff").sort_values("staff_id"))


def add_staff():
    print("\nAdd a staff record")
    name = required("Staff name: ")
    job_title = input("Job title: ").strip()
    phone = input("Demo contact number: ").strip()

    staff = read_data("staff")
    staff_id = next_id(staff, "staff_id")
    staff.loc[len(staff)] = [staff_id, name, job_title, phone, "Active"]
    save_files({"staff": staff})
    print("Staff member saved with ID", staff_id)


def update_staff_status():
    staff_id = number("Staff ID: ")
    staff = read_data("staff")
    match = staff["staff_id"] == staff_id
    if not match.any():
        print("Staff record was not found.")
        return
    status = choose("New status", ["Active", "On Leave", "Inactive"])
    staff.loc[match, "work_status"] = status
    save_files({"staff": staff})
    print("Staff status updated.")


def add_donation():
    print("\nRecord a donation")
    donor = input("Donor name or Anonymous: ").strip() or "Anonymous"
    donation_date = read_date("Date (YYYY-MM-DD): ")
    amount = read_amount()
    purpose = input("Purpose (general, books, food, etc.): ").strip()

    donations = read_data("donations")
    donation_id = next_id(donations, "donation_id")
    donations.loc[len(donations)] = [donation_id, donor, donation_date, amount, purpose]
    save_files({"donations": donations})
    print("Donation saved with ID", donation_id)


def add_expense():
    print("\nRecord an expense")
    expense_date = read_date("Date (YYYY-MM-DD): ")
    category = required("Category (food, education, health, etc.): ")
    amount = read_amount()
    details = input("Short description: ").strip()

    expenses = read_data("expenses")
    expense_id = next_id(expenses, "expense_id")
    expenses.loc[len(expenses)] = [expense_id, expense_date, category, amount, details]
    save_files({"expenses": expenses})
    print("Expense saved with ID", expense_id)


def view_inventory():
    show_rows(read_data("inventory").sort_values("item_name"))


def update_inventory():
    item_id = number("Inventory item ID: ")
    inventory = read_data("inventory")
    match = inventory["item_id"] == item_id
    if not match.any():
        print("Inventory item was not found.")
        return
    inventory.loc[match, "quantity"] = number("New quantity: ")
    save_files({"inventory": inventory})
    print("Inventory quantity updated.")


# Charts

def bar_chart(values, title, x_label, y_label, colour):
    plt.figure(figsize=(8, 5))
    plt.bar(values.index.astype(str), values.values, color=colour, width=0.65)
    plt.title(title, pad=12)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    if y_label != "Amount in rupees":
        plt.gca().yaxis.set_major_locator(plt.MaxNLocator(integer=True))
    plt.tight_layout()


def make_charts():
    print("\nCreating six charts from the CSV files. Close them to return to the menu.")
    children = read_data("children")
    applications = read_data("applications")
    donations = read_data("donations")
    expenses = read_data("expenses")
    cases = read_data("adoption_cases")
    support = support_totals()

    # Count only the children who are still in care.
    in_care = children[children["care_status"] == "In Care"]
    by_class = in_care["school_class"].value_counts().sort_index()
    bar_chart(by_class, "Children in Care by School Class",
              "School class", "Number of children", "steelblue")

    by_status = applications["application_status"].value_counts().sort_index()
    bar_chart(by_status, "Admission Applications by Status",
              "Application status", "Number of applications", "darkorange")

    # The first seven characters of a date give the year and month.
    donations["month"] = donations["donation_date"].str[:7]
    monthly = donations.groupby("month")["amount"].sum()
    plt.figure(figsize=(9, 5))
    plt.plot(monthly.index, monthly.values, marker="o", color="seagreen")
    plt.title("Donations by Month", pad=12)
    plt.xlabel("Month")
    plt.ylabel("Donation amount in rupees")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    spending = expenses.groupby("category")["amount"].sum()
    bar_chart(spending, "Expenses by Category",
              "Expense category", "Amount in rupees", "indianred")

    years = cases["order_date"].str[:4]
    bar_chart(years.value_counts().sort_index(), "Completed Adoptions by Year",
              "Year", "Number of completed adoptions", "mediumpurple")

    # Shorten the long sample labels on the chart only.
    support = support.rename(index={
        "Children currently in care (home sample)": "In care (home sample)",
        "Separate juvenile justice support cases (anonymous demo)": "Juvenile justice support"
    })
    bar_chart(support, "Anonymous Support Totals",
              "Separate sample groups", "Number of cases", "teal")
    plt.show()


def show_menu():
    print("\nORPHANAGE HOME MANAGEMENT SYSTEM")
    print("1. View children")
    print("2. Add a child")
    print("3. View parents and guardians")
    print("4. Add a parent or guardian")
    print("5. Link a guardian to a child")
    print("6. View linked child and guardian records")
    print("7. View admission applications")
    print("8. Add an admission application")
    print("9. Update an application review")
    print("10. View staff")
    print("11. Add a staff member")
    print("12. Update staff work status")
    print("13. Record a donation")
    print("14. Record an expense")
    print("15. View inventory")
    print("16. Update inventory quantity")
    print("17. View adoption applications")
    print("18. Add a prospective adoptive parent application")
    print("19. Review adoption documents and official eligibility result")
    print("20. Record official child adoption clearance")
    print("21. Record completed adoption from an official order")
    print("22. View completed adoptions")
    print("23. View anonymous support summary")
    print("24. Show data charts")
    print("0. Exit")


def run_choice(choice):
    if choice == "1":
        view_children()
    elif choice == "2":
        add_child()
    elif choice == "3":
        view_guardians()
    elif choice == "4":
        add_guardian()
    elif choice == "5":
        link_guardian()
    elif choice == "6":
        view_child_guardians()
    elif choice == "7":
        view_applications()
    elif choice == "8":
        add_application()
    elif choice == "9":
        review_application()
    elif choice == "10":
        view_staff()
    elif choice == "11":
        add_staff()
    elif choice == "12":
        update_staff_status()
    elif choice == "13":
        add_donation()
    elif choice == "14":
        add_expense()
    elif choice == "15":
        view_inventory()
    elif choice == "16":
        update_inventory()
    elif choice == "17":
        view_adoption_applications()
    elif choice == "18":
        add_adoption_application()
    elif choice == "19":
        review_adoption_application()
    elif choice == "20":
        record_official_child_clearance()
    elif choice == "21":
        record_completed_adoption()
    elif choice == "22":
        view_completed_adoptions()
    elif choice == "23":
        view_support_summary()
    elif choice == "24":
        make_charts()
    else:
        print("Please enter a number from the menu.")


def main():
    print("Class 12 CSV demonstration. Use fictional details only.")
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            print("Thank you.")
            break
        try:
            run_choice(choice)
        except FileNotFoundError as error:
            print("Missing file. Keep the data folder beside main.py.", error.filename)
        except PermissionError:
            print("Close any open CSV files and check that the folder is writable.")
        except OSError as error:
            print("Could not access the project files.", error)
        except (ValueError, KeyError) as error:
            print("Please check your entry and the CSV columns.", error)


if __name__ == "__main__":
    main()
