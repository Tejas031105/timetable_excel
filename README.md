# Timetable Generator for Schools and Colleges

## Overview
This tool generates timetables for each grade and section in a school or college. It reads input data from an Excel file and creates beautifully formatted timetables for each grade/section combination.

## Features
- ✓ Reads staff, subjects, and grade/section information from Excel
- ✓ Automatically generates timetables for each grade and section
- ✓ Creates separate Excel files for each timetable
- ✓ Professional formatting with colors and borders
- ✓ Automatic scheduling of subjects and staff

## File Structure

### Input Template (input_template.xlsx)
The input Excel file should contain 3 sheets:

#### Sheet 1: Staff
| Staff ID | Staff Name  |
|----------|-------------|
| S001     | Mr. John    |
| S002     | Ms. Sarah   |

#### Sheet 2: Subjects
| Grade | Section | Subject          | Staff     |
|-------|---------|------------------|-----------|
| 10    | A       | English          | Mr. John  |
| 10    | A       | Mathematics      | Ms. Sarah |
| 10    | A       | Science          | Dr. Kumar |

#### Sheet 3: Grades_Sections
| Grade | Section |
|-------|---------|
| 10    | A       |
| 10    | B       |
| 11    | A       |

## Usage

### Step 1: Prepare Input File
Create an Excel file named `input_template.xlsx` with the three sheets mentioned above:
- **Staff**: List of all teachers with Staff ID and Name
- **Subjects**: Mapping of grades/sections to subjects and assigned staff
- **Grades_Sections**: All grade and section combinations in your school

### Step 2: Run the Generator
```bash
python timetable_generator.py
```

### Step 3: Output
The script will create an `output` folder with separate timetable files:
- `Timetable_Grade10_SectionA.xlsx`
- `Timetable_Grade10_SectionB.xlsx`
- `Timetable_Grade11_SectionA.xlsx`
- etc.

## Output Format

Each output timetable contains:
- **5 Days** (Monday to Friday)
- **6 Periods** per day
- **Subject and Staff** assigned to each period
- **Professional Formatting** with colors and borders

Example timetable structure:
```
         Period 1      Period 2      Period 3   ...
Monday   English       Mathematics   Science
         (Mr. John)    (Ms. Sarah)    (Dr. Kumar)
Tuesday  Mathematics   Science       English
         (Ms. Sarah)   (Dr. Kumar)    (Mr. John)
```

## Customization

### Modify Number of Periods
Edit the `generate_timetable()` method in the script:
```python
timetable = self.generate_timetable(grade, section, num_periods=7, days=days)
```

### Modify Days
Change the days list in `generate_all_timetables()` method:
```python
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
```

### Adjust Formatting
Modify the colors and styles in the `create_output_workbook()` method by changing the fill colors and fonts.

## Requirements
- Python 3.6+
- pandas
- openpyxl

## Installation

```bash
pip install pandas openpyxl
```

## Sample Data
The script will automatically generate a sample `input_template.xlsx` file if it doesn't exist. You can use this as a template to create your actual input file.

## Tips

1. **Ensure consistency**: Make sure all grade-section combinations in the Grades_Sections sheet have corresponding entries in the Subjects sheet.

2. **Staff availability**: Assign staff members based on their availability and load.

3. **Subject distribution**: Distribute subjects evenly across the week for better learning.

4. **Period allocation**: Ensure core subjects are scheduled during peak concentration hours.

## Troubleshooting

- **No output files created**: Check that the input file has the correct sheet names: "Staff", "Subjects", "Grades_Sections"
- **Empty timetables**: Verify that subjects are properly mapped to grades and sections in the Subjects sheet
- **File not found**: Make sure `input_template.xlsx` is in the same directory as the script

## License
Free to use and modify for educational purposes
