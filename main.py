# Orphanage Home Management System
# Class 12 Informatics Practices
# Run this file in the project folder. Use fictional details only.

import pandas as pd
import matplotlib.pyplot as plt

# Each list gives the questions for one menu option, in order.
questions = {
    "2": ["Child name", "Age", "Gender", "School class", "Admission date"],
    "4": ["Guardian name", "Phone", "Address"],
    "5": ["Child ID", "Guardian ID", "Relationship"],
    "8": ["Applicant name", "Age", "Gender", "Guardian name", "Phone", "Relationship"],
    "9": ["Application ID", "Care need checked", "Documents checked",
          "Guardian contacted", "Decision"],
    "11": ["Staff name", "Job title", "Phone"],
    "12": ["Staff ID", "Work status"],
    "13": ["Donor name", "Donation date", "Amount", "Purpose"],
    "14": ["Expense date", "Category", "Amount", "Details"],
    "16": ["Item ID", "Quantity"],
    "18": ["Applicant name", "Age", "Applicant type", "Marital status",
           "Spouse consent", "Phone", "Address", "Occupation",
           "Children in family", "Submission date"],
    "19": ["Applicant ID", "Document status", "Home study", "Eligibility", "Status"],
    "20": ["Child ID", "Official clearance"],
    "21": ["Applicant ID", "Child ID", "Order date", "Order reference"]
}

# Use the same spelling in the menu and in the CSV files.
checks = ["Yes", "No", "Not checked"]
options = {
    "Care need checked": checks,
    "Documents checked": checks,
    "Guardian contacted": checks,
    "Decision": ["Pending", "Eligible", "Not eligible"],
    "Work status": ["Active", "On Leave", "Inactive"],
    "Applicant type": ["Single", "Couple"],
    "Spouse consent": ["Yes", "No", "Not applicable"],
    "Document status": ["Pending", "Checked"],
    "Home study": ["Pending", "Complete"],
    "Eligibility": ["Pending", "Verified Eligible", "Not Eligible"],
    "Status": ["Submitted", "In Review", "Referred", "Finalized", "Closed"],
    "Official clearance": ["Yes", "No"]
}
numbers = ["Age", "School class", "Child ID", "Guardian ID", "Application ID",
           "Staff ID", "Item ID", "Quantity", "Children in family", "Applicant ID"]
dates = ["Admission date", "Donation date", "Expense date", "Submission date", "Order date"]

print("Class 12 CSV project. Use fictional records only.")
choice = ""
while choice != "0":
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
    choice = input("Enter your choice: ")

    # Read a form. A dictionary stores the answer to each question.
    answer = {}
    valid = True
    fields = []
    if choice in questions:
        fields = questions[choice]

    # For a completed case, check both IDs before asking for the order.
    if choice == "21":
        applicants = pd.read_csv("data/adoptive_applications.csv")
        children = pd.read_csv("data/children.csv")
        cases = pd.read_csv("data/adoption_cases.csv")

    for field in fields:
        if valid:
            if field in options:
                print("Choose one of", options[field])
            if field in dates:
                print("Use YYYY-MM-DD")
            if field == "Gender":
                print("Gender is optional. Press Enter to skip.")
            if field == "Official clearance":
                print("Has the child been declared legally free for adoption in this example?")
            value = input(field + ": ")
            if field == "Gender" and value == "":
                value = "Not recorded"
            if field == "Donor name" and value == "":
                value = "Anonymous"

            if value == "":
                valid = False
            elif field in options:
                if value not in options[field]:
                    valid = False
            elif field in numbers:
                for digit in value:
                    if digit not in "0123456789":
                        valid = False
                if valid:
                    value = int(value)
            elif field == "Amount":
                # Check that the amount has at most two digits after the point.
                points = 0
                places = 0
                for digit in value:
                    if digit == ".":
                        points = points + 1
                    elif digit not in "0123456789":
                        valid = False
                    elif points == 1:
                        places = places + 1
                if points > 1 or places > 2 or value == ".":
                    valid = False
                if valid:
                    value = float(value)
                    if value <= 0:
                        valid = False
            elif field in dates:
                # Check the date using the numbers of days in each month.
                if len(value) != 10:
                    valid = False
                else:
                    for i in range(10):
                        if i == 4 or i == 7:
                            if value[i] != "-":
                                valid = False
                        elif value[i] not in "0123456789":
                            valid = False
                if valid:
                    year = int(value[0:4])
                    month = int(value[5:7])
                    day = int(value[8:10])
                    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
                        days[1] = 29
                    if year == 0 or month < 1 or month > 12:
                        valid = False
                    elif day < 1 or day > days[month - 1]:
                        valid = False

            if valid:
                answer[field] = value
            else:
                print("Please check this entry. No changes saved.")

            # These checks use decisions already recorded in the sample files.
            if valid and choice == "21" and field == "Child ID":
                applicant = answer["Applicant ID"]
                child = answer["Child ID"]
                applicants.index = applicants["applicant_id"]
                children.index = children["child_id"]
                if applicant not in applicants.index or child not in children.index:
                    print("Check the applicant ID and child ID.")
                    valid = False
                elif applicants.loc[applicant, "eligibility_status"] != "Verified Eligible":
                    print("The applicant needs a recorded eligibility result.")
                    valid = False
                elif children.loc[child, "adoption_legal_status"] != "Legally Free for Adoption":
                    print("The child needs a recorded clearance.")
                    valid = False
                elif children.loc[child, "care_status"] != "In Care" or child in cases["child_id"].values:
                    print("This child already has a case or is no longer in care.")
                    valid = False

    # Children and guardians
    if not valid:
        print("Returning to the menu.")

    elif choice == "1":
        children = pd.read_csv("data/children.csv")
        print("ID | Name | Age | Gender | Class | Admission date | Care status | Clearance")
        for i in children.index:
            print(children.loc[i, "child_id"], "|", children.loc[i, "name"], "|",
                  children.loc[i, "age"], "|", children.loc[i, "gender"], "|",
                  children.loc[i, "school_class"], "|", children.loc[i, "admission_date"], "|",
                  children.loc[i, "care_status"], "|", children.loc[i, "adoption_legal_status"])

    elif choice == "2":
        children = pd.read_csv("data/children.csv")
        child = max(children["child_id"]) + 1
        children.loc[len(children)] = [
            child, answer["Child name"], answer["Age"], answer["Gender"],
            answer["School class"], answer["Admission date"], "In Care",
            "Not Assessed or Not Declared"
        ]
        children.to_csv("data/children.csv", index=False)
        print("Saved child ID", child)

    elif choice == "3":
        guardians = pd.read_csv("data/guardians.csv")
        print(guardians)

    elif choice == "4":
        guardians = pd.read_csv("data/guardians.csv")
        guardian = max(guardians["guardian_id"]) + 1
        guardians.loc[len(guardians)] = [
            guardian, answer["Guardian name"], answer["Phone"], answer["Address"]
        ]
        guardians.to_csv("data/guardians.csv", index=False)
        print("Saved guardian ID", guardian)

    elif choice == "5":
        children = pd.read_csv("data/children.csv")
        guardians = pd.read_csv("data/guardians.csv")
        links = pd.read_csv("data/child_guardians.csv")
        child = answer["Child ID"]
        guardian = answer["Guardian ID"]
        if child in children["child_id"].values and guardian in guardians["guardian_id"].values:
            link = max(links["link_id"]) + 1
            links.loc[len(links)] = [link, child, guardian, answer["Relationship"]]
            links.to_csv("data/child_guardians.csv", index=False)
            print("Guardian linked to child.")
        else:
            print("Check the child ID and guardian ID.")

    elif choice == "6":
        children = pd.read_csv("data/children.csv")
        guardians = pd.read_csv("data/guardians.csv")
        links = pd.read_csv("data/child_guardians.csv")
        # Set IDs as row labels so that loc can find each name directly.
        children.index = children["child_id"]
        guardians.index = guardians["guardian_id"]
        print("Child | Guardian | Relationship | Contact")
        for i in links.index:
            child = links.loc[i, "child_id"]
            guardian = links.loc[i, "guardian_id"]
            print(children.loc[child, "name"], "|", guardians.loc[guardian, "name"], "|",
                  links.loc[i, "relationship"], "|", guardians.loc[guardian, "phone"])

    # Admission applications
    elif choice == "7":
        applications = pd.read_csv("data/applications.csv")
        reviews = pd.read_csv("data/application_reviews.csv")
        reviews.index = reviews["application_id"]
        print("ID | Applicant | Age | Status | Decision")
        for i in applications.index:
            number = applications.loc[i, "application_id"]
            print(number, "|", applications.loc[i, "applicant_name"], "|",
                  applications.loc[i, "age"], "|", applications.loc[i, "application_status"],
                  "|", reviews.loc[number, "decision"])

    elif choice == "8":
        guardians = pd.read_csv("data/guardians.csv")
        applications = pd.read_csv("data/applications.csv")
        reviews = pd.read_csv("data/application_reviews.csv")
        guardian = max(guardians["guardian_id"]) + 1
        number = max(applications["application_id"]) + 1

        # Use the same application ID for the request and its review.
        guardians.loc[len(guardians)] = [
            guardian, answer["Guardian name"], answer["Phone"], "Application record"
        ]
        applications.loc[len(applications)] = [
            number, answer["Applicant name"], answer["Age"], answer["Gender"],
            guardian, answer["Relationship"], "Under Review"
        ]
        reviews.loc[len(reviews)] = [
            number, "Not checked", "Not checked", "Not checked", "Pending"
        ]
        guardians.to_csv("data/guardians.csv", index=False)
        applications.to_csv("data/applications.csv", index=False)
        reviews.to_csv("data/application_reviews.csv", index=False)
        print("Application saved for staff review. Application ID", number)

    elif choice == "9":
        reviews = pd.read_csv("data/application_reviews.csv")
        number = answer["Application ID"]
        if number in reviews["application_id"].values:
            match = reviews["application_id"] == number
            reviews.loc[match, "care_need_checked"] = answer["Care need checked"]
            reviews.loc[match, "documents_checked"] = answer["Documents checked"]
            reviews.loc[match, "guardian_contacted"] = answer["Guardian contacted"]
            reviews.loc[match, "decision"] = answer["Decision"]
            reviews.to_csv("data/application_reviews.csv", index=False)
            print("Review updated.")
        else:
            print("Application ID not found.")

    # Staff
    elif choice == "10":
        staff = pd.read_csv("data/staff.csv")
        print(staff)

    elif choice == "11":
        staff = pd.read_csv("data/staff.csv")
        staff_id = max(staff["staff_id"]) + 1
        staff.loc[len(staff)] = [
            staff_id, answer["Staff name"], answer["Job title"], answer["Phone"], "Active"
        ]
        staff.to_csv("data/staff.csv", index=False)
        print("Saved staff ID", staff_id)

    elif choice == "12":
        staff = pd.read_csv("data/staff.csv")
        staff_id = answer["Staff ID"]
        if staff_id in staff["staff_id"].values:
            staff.loc[staff["staff_id"] == staff_id, "work_status"] = answer["Work status"]
            staff.to_csv("data/staff.csv", index=False)
            print("Staff status updated.")
        else:
            print("Staff ID not found.")

    # Donations, expenses and inventory
    elif choice == "13":
        donations = pd.read_csv("data/donations.csv")
        number = max(donations["donation_id"]) + 1
        donations.loc[len(donations)] = [
            number, answer["Donor name"], answer["Donation date"],
            answer["Amount"], answer["Purpose"]
        ]
        donations.to_csv("data/donations.csv", index=False)
        print("Donation saved with ID", number)

    elif choice == "14":
        expenses = pd.read_csv("data/expenses.csv")
        number = max(expenses["expense_id"]) + 1
        expenses.loc[len(expenses)] = [
            number, answer["Expense date"], answer["Category"],
            answer["Amount"], answer["Details"]
        ]
        expenses.to_csv("data/expenses.csv", index=False)
        print("Expense saved with ID", number)

    elif choice == "15":
        inventory = pd.read_csv("data/inventory.csv")
        print(inventory)

    elif choice == "16":
        inventory = pd.read_csv("data/inventory.csv")
        item = answer["Item ID"]
        if item in inventory["item_id"].values:
            inventory.loc[inventory["item_id"] == item, "quantity"] = answer["Quantity"]
            inventory.to_csv("data/inventory.csv", index=False)
            print("Inventory quantity updated.")
        else:
            print("Item ID not found.")

    # Fictional adoption records
    elif choice == "17":
        applicants = pd.read_csv("data/adoptive_applications.csv")
        print("ID | Name | Age | Type | Status | Documents | Home study | Eligibility")
        for i in applicants.index:
            print(applicants.loc[i, "applicant_id"], "|", applicants.loc[i, "applicant_name"],
                  "|", applicants.loc[i, "applicant_age"], "|", applicants.loc[i, "applicant_type"],
                  "|", applicants.loc[i, "application_status"], "|", applicants.loc[i, "documents_status"],
                  "|", applicants.loc[i, "home_study_status"], "|", applicants.loc[i, "eligibility_status"])

    elif choice == "18":
        applicants = pd.read_csv("data/adoptive_applications.csv")
        applicant = max(applicants["applicant_id"]) + 1
        applicants.loc[len(applicants)] = [
            applicant, answer["Applicant name"], answer["Age"], answer["Applicant type"],
            answer["Marital status"], answer["Spouse consent"], answer["Phone"],
            answer["Address"], answer["Occupation"], answer["Children in family"],
            answer["Submission date"], "Pending", "Pending", "Pending", "Submitted"
        ]
        applicants.to_csv("data/adoptive_applications.csv", index=False)
        print("Saved applicant ID", applicant)

    elif choice == "19":
        applicants = pd.read_csv("data/adoptive_applications.csv")
        applicant = answer["Applicant ID"]
        if applicant in applicants["applicant_id"].values:
            match = applicants["applicant_id"] == applicant
            applicants.loc[match, "documents_status"] = answer["Document status"]
            applicants.loc[match, "home_study_status"] = answer["Home study"]
            applicants.loc[match, "eligibility_status"] = answer["Eligibility"]
            applicants.loc[match, "application_status"] = answer["Status"]
            applicants.to_csv("data/adoptive_applications.csv", index=False)
            print("Review saved. The program does not decide eligibility.")
        else:
            print("Applicant ID not found.")

    elif choice == "20":
        children = pd.read_csv("data/children.csv")
        child = answer["Child ID"]
        if child in children["child_id"].values:
            if answer["Official clearance"] == "Yes":
                status = "Legally Free for Adoption"
            else:
                status = "Not Assessed or Not Declared"
            children.loc[children["child_id"] == child, "adoption_legal_status"] = status
            children.to_csv("data/children.csv", index=False)
            print("Child clearance status saved.")
        else:
            print("Child ID not found.")

    elif choice == "21":
        # The form checked eligibility, clearance and previous cases above.
        number = max(cases["adoption_id"]) + 1
        cases.loc[len(cases)] = [
            number, child, applicant, answer["Order date"], answer["Order reference"]
        ]
        children.loc[child, "care_status"] = "Adopted"
        applicants.loc[applicant, "application_status"] = "Finalized"
        cases.to_csv("data/adoption_cases.csv", index=False)
        children.to_csv("data/children.csv", index=False)
        applicants.to_csv("data/adoptive_applications.csv", index=False)
        print("Completed case saved with ID", number)

    elif choice == "22":
        cases = pd.read_csv("data/adoption_cases.csv")
        print(cases)

    elif choice == "23":
        support = pd.read_csv("data/support_summary.csv")
        print("Anonymous totals from the separate sample file")
        for i in support.index:
            print(support.loc[i, "support_category"], support.loc[i, "child_count"])

    # Six charts from the saved CSV files
    elif choice == "24":
        print("Close each chart to see the next one.")

        # 1. Count only children who are still in care.
        children = pd.read_csv("data/children.csv")
        in_care = children[children["care_status"] == "In Care"]
        classes = in_care.groupby("school_class")["child_id"].count()
        labels = []
        for number in classes.index:
            labels.append(str(number))
        plt.bar(labels, classes.values, color="steelblue")
        if len(classes) > 0:
            plt.yticks(range(max(classes) + 1))
        plt.title("Children in Care by School Class")
        plt.xlabel("School class")
        plt.ylabel("Number of children")
        plt.show()

        # 2. Count applications at each stage.
        applications = pd.read_csv("data/applications.csv")
        stages = applications.groupby("application_status")["application_id"].count()
        plt.bar(stages.index, stages.values, color="orange")
        plt.yticks(range(max(stages) + 1))
        plt.title("Admission Applications by Status")
        plt.xlabel("Application status")
        plt.ylabel("Number of applications")
        plt.show()

        # 3. Keep the year with the month so different years stay separate.
        donations = pd.read_csv("data/donations.csv")
        months = []
        for date in donations["donation_date"]:
            months.append(date[0:7])
        donations["month"] = months
        monthly = donations.groupby("month")["amount"].sum()
        # Plot every month and leave space between the date labels.
        positions = []
        labels = []
        step = 1 + (len(monthly) - 1) // 7
        for i in range(0, len(monthly), step):
            positions.append(i)
            labels.append(monthly.index[i])
        plt.plot(range(len(monthly)), monthly.values, marker="o", color="green")
        plt.xticks(positions, labels)
        plt.title("Donations by Month")
        plt.xlabel("Year and month")
        plt.ylabel("Amount in rupees")
        plt.show()

        # 4. Add the expenses for each category.
        expenses = pd.read_csv("data/expenses.csv")
        spending = expenses.groupby("category")["amount"].sum()
        plt.bar(spending.index, spending.values, color="salmon")
        plt.title("Expenses by Category")
        plt.xlabel("Category")
        plt.ylabel("Amount in rupees")
        plt.show()

        # 5. Count completed cases by the year of the order.
        cases = pd.read_csv("data/adoption_cases.csv")
        years = []
        for date in cases["order_date"]:
            years.append(date[0:4])
        cases["year"] = years
        yearly = cases.groupby("year")["adoption_id"].count()
        plt.bar(yearly.index, yearly.values, color="purple")
        plt.yticks(range(max(yearly) + 1))
        plt.title("Completed Adoptions by Year")
        plt.xlabel("Year")
        plt.ylabel("Number of completed adoptions")
        plt.show()

        # 6. These anonymous totals come from a separate sample.
        support = pd.read_csv("data/support_summary.csv")
        labels = []
        for category in support["support_category"]:
            if category == "Children currently in care (home sample)":
                labels.append("In care")
            elif category == "Separate juvenile justice support cases (anonymous demo)":
                labels.append("Juvenile justice support")
            else:
                labels.append(category)
        plt.bar(labels, support["child_count"], color="teal")
        plt.title("Anonymous Support Totals")
        plt.xlabel("Separate sample groups")
        plt.ylabel("Number of cases")
        plt.show()

    elif choice == "0":
        print("Thank you.")
    else:
        print("Please enter a menu number from 0 to 24.")
