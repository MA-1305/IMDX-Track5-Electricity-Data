
import fitz

pdf_path = "data/raw/energy_institute/energy_institute_report.pdf"

countries = ["Ethiopia", "Kenya", "Nepal", "Nigeria"]

doc = fitz.open(pdf_path)

print("Total PDF pages:", len(doc))

for country in countries:

    print("\n" + "=" * 50)
    print("SEARCHING:", country)
    print("=" * 50)

    found = False

    for page_number, page in enumerate(doc):

        text = page.get_text()

        if country.lower() in text.lower():

            print("Found on page:", page_number + 1)

            lines = text.splitlines()

            for i, line in enumerate(lines):
                if country.lower() in line.lower():

                    start = max(0, i - 3)
                    end = min(len(lines), i + 4)

                    print("\n".join(lines[start:end]))
                    found = True

    if not found:
        print("No text match found.")
