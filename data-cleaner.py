
import pandas as pd



x = input("Enter the file name: ")
if not x.lower().endswith((".xlsx", ".csv")):
    x += ".xlsx"

na_values=["NA", "--", "-", "n/a", "N/A", "na",
                        "NaN", "nan", "null", "Null", "NULL"]
try:
    if x.lower().endswith(".xlsx"):
        df = pd.read_excel(x,
                keep_default_na=False, na_values=na_values

            )
    elif x.lower().endswith(".csv"):
        df = pd.read_csv(x,
    skipinitialspace=True,
    keep_default_na=False, na_values=na_values

            )
    else:
        print("Unsupported file type. Please enter a .xlsx or .csv file.")
        exit()

    df_cleaned = df.map(
    lambda value: value.strip() if isinstance(value, str) else value)
    df_cleaned = df_cleaned.replace(r"^\s*$", pd.NA, regex=True).replace(
    na_values, pd.NA
)
except FileNotFoundError:
    print("File not found. Please check the file name and try again.")
    exit()
except PermissionError:
    print("Permission denied. Please check the file permissions and try again.")
    exit()
except (ValueError, pd.errors.ParserError, ImportError) as e:
    print("Unable to read the file:", e)
    exit()


def missing_values(df_cleaned):

    if df_cleaned.isnull().sum().sum() == 0:
        print("There are no missing values in the file.")
        return df_cleaned

    print("Missing values:", df_cleaned.isnull().sum().sum())
    print("\nMissing values in each column:\n", df_cleaned.isnull().sum())

    choice = input(
        "\n1. Drop rows with missing values"
        "\n2. Fill missing values"
        "\nEnter your choice: "
    )

    backup = df_cleaned.copy()
    changed = False

    if choice == '1':
        before = df_cleaned.shape
        df_cleaned = df_cleaned.dropna()
        changed = True

        print("Missing values dropped.")
        print(df_cleaned)
        print("Before:", before)
        print("After:", df_cleaned.shape)

    elif choice == '2':

        sure = input(
            "1. Fill all columns"
            "\n2. Fill a particular column"
            "\nEnter your choice: "
        )

        if sure == '1':
            fill = input("Enter the value to fill missing values: ")

            try:
                number = float(fill)
                fill = int(number) if number.is_integer() else number
            except ValueError:
                pass

            df_cleaned = df_cleaned.fillna(fill)
            changed = True

        elif sure == '2':
            col = input("Enter the column name: ")

            if col not in df_cleaned.columns:
                print("Column not found.")
            else:
                fill = input("Enter the value to fill missing values: ")

                try:
                    number = float(fill)
                    fill = int(number) if number.is_integer() else number
                except ValueError:
                    pass

                df_cleaned[col] = df_cleaned[col].fillna(fill)
                changed = True

        else:
            print("Invalid choice.")

        if changed:
            print("Missing values filled.")
            print(df_cleaned)

    else:
        print("Invalid choice.")
        return df_cleaned

    if changed:
        undo = input("Undo this operation? (y/n): ")

        if undo.lower() == 'y':
            print("Changes undone.")
            return backup

        elif undo.lower() == 'n':
            print("Changes kept.")

        else:
            print("Invalid choice. Changes kept.")

    return df_cleaned


def duplicate_values(df_cleaned):

    backup = df_cleaned.copy()
    changed = False

    l = input(
        "Check duplicates in:"
        "\n1. All columns"
        "\n2. Particular column"
        "\nEnter your choice: "
    )

    if l == '1':
        duplicate = df_cleaned.duplicated().sum()
        print("Duplicate rows:", duplicate)

        if duplicate == 0:
            print("There are no duplicate rows.")
            return df_cleaned

        b = input(
            "1. Remove duplicates based on a particular column"
            "\n2. Remove completely duplicate rows"
            "\nEnter your choice: "
        )

        if b == '1':
            col = input("Enter the column name: ")

            if col not in df_cleaned.columns:
                print("Column not found.")
                return df_cleaned

            confirm = input("Drop duplicates based on " + col + "? (y/n): ")

            if confirm.lower() == 'y':
                df_cleaned = df_cleaned.drop_duplicates(subset=[col])
                changed = True

        elif b == '2':
            df_cleaned = df_cleaned.drop_duplicates()
            changed = True

        else:
            print("Invalid choice.")
            return df_cleaned

    elif l == '2':
        col = input("Enter the column name: ")

        if col not in df_cleaned.columns:
            print("Column not found.")
            return df_cleaned

        duplicate = df_cleaned.duplicated(subset=[col]).sum()
        print("Duplicate values in", col, ":", duplicate)

        if duplicate == 0:
            print("There are no duplicates in this column.")
            return df_cleaned

        c = input(
            "1. Remove duplicates based on this column"
            "\n2. Remove completely duplicate rows"
            "\nEnter your choice: "
        )

        if c == '1':
            confirm = input("Drop duplicates based on " + col + "? (y/n): ")

            if confirm.lower() == 'y':
                df_cleaned = df_cleaned.drop_duplicates(subset=[col])
                changed = True

        elif c == '2':
            df_cleaned = df_cleaned.drop_duplicates()
            changed = True

        else:
            print("Invalid choice.")
            return df_cleaned

    else:
        print("Invalid choice.")
        return df_cleaned

    if changed:
        print("Duplicates removed.")
        print(df_cleaned)

        undo = input("Undo this operation? (y/n): ")

        if undo.lower() == 'y':
            print("Changes undone.")
            return backup

        elif undo.lower() == 'n':
            print("Changes kept.")

        else:
            print("Invalid choice. Changes kept.")

    return df_cleaned


def clean_report(df_cleaned):
    print("\n========== DATA CLEANING REPORT ==========")
    print("Remaining rows:", df_cleaned.shape[0])
    print("Total columns:", df_cleaned.shape[1])
    print("Total missing values:", df_cleaned.isnull().sum().sum())
    print("\nMissing values in each column:")
    print(df_cleaned.isnull().sum())
    print("\nRemaining duplicate rows:", df_cleaned.duplicated().sum())
    print("==========================================")

if __name__ == "__main__":

    print("Welcome to the Data Cleaning Program!")

    while True:

        choice = input(
            "\n1. Check for missing values"
            "\n2. Check for duplicate values"
            "\n3. Exit"
            "\nEnter your choice: "
        )

        if choice == '1':
            df_cleaned = missing_values(df_cleaned)

        elif choice == '2':
            df_cleaned = duplicate_values(df_cleaned)

        elif choice == '3':
            print("Exiting the program.")
            clean_report(df_cleaned)
            if x.lower().endswith(".xlsx"):
                df_cleaned.to_excel("cleaned_" + x, index=False)
            elif x.lower().endswith(".csv"):
                df_cleaned.to_csv("cleaned_" + x, index=False)
            print("Cleaned file saved successfully.")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
