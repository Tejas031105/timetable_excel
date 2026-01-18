# Complete Timetable Generator System - User Guide

## 📋 System Overview

This is a complete **Timetable Generation System** for schools and colleges that:
- ✅ Reads staff, subject, and grade/section data from Excel
- ✅ Automatically generates balanced timetables
- ✅ Creates beautifully formatted Excel output files
- ✅ Validates input data before processing
- ✅ Supports unlimited grades and sections

## 🗂️ Files in This Package

| File | Purpose |
|------|---------|
| `timetable_generator.py` | Main generator script |
| `validate_input.py` | Input validation utility |
| `config.py` | Configuration settings |
| `input_template.xlsx` | Sample input file with data |
| `README.md` | Detailed documentation |
| `QUICK_START.md` | Quick setup guide |
| `EXAMPLES.md` | Usage examples |
| `output/` | Folder containing generated timetables |

## 🚀 Getting Started (3 Steps)

### Step 1: Install Dependencies
```bash
pip install pandas openpyxl
```

### Step 2: Prepare Your Data
Edit `input_template.xlsx` with your school data:
- **Staff Sheet**: List of teachers
- **Subjects Sheet**: Mapping of subjects to grades/sections and staff
- **Grades_Sections Sheet**: All grade-section combinations

### Step 3: Generate Timetables
```bash
python timetable_generator.py
```

Output files appear in the `output/` folder.

## 📊 Input File Format

### Staff Sheet
| Column | Type | Example |
|--------|------|---------|
| Staff ID | Text | S001 |
| Staff Name | Text | Mr. John |

**Minimum 1 row required**

### Subjects Sheet
| Column | Type | Example |
|--------|------|---------|
| Grade | Number/Text | 10 |
| Section | Text | A |
| Subject | Text | English |
| Staff | Text | Mr. John |

**Minimum: 6 rows per grade-section (one subject per period)**

### Grades_Sections Sheet
| Column | Type | Example |
|--------|------|---------|
| Grade | Number/Text | 10 |
| Section | Text | A |

**One row per grade-section combination**

## ✅ Validation Checklist

Before generating timetables, run the validator:
```bash
python validate_input.py
```

It checks:
- ✓ All required sheets exist
- ✓ All columns are present
- ✓ No missing or duplicate data
- ✓ All staff members are valid
- ✓ All grade-sections are properly defined
- ✓ Proper subject counts per period

## 📤 Output Format

Each generated timetable includes:
- **Title**: Grade and Section identification
- **Days**: Monday through Friday (customizable)
- **Periods**: 6 periods per day (customizable)
- **Cell Content**: Subject name and Staff name
- **Formatting**: Professional colors, borders, and alignment

### Sample Output Structure:
```
Timetable - Grade 10, Section A

        Period 1     Period 2     Period 3     Period 4     Period 5     Period 6
Monday  English      Math         Science      Social St.   P.E.         Comp.Sci.
        (Mr. John)   (Ms. Sarah)  (Dr. Kumar)  (Mrs. Emma)  (Mr. Raj)    (Ms. Priya)
Tuesday Math         Science      English      Comp.Sci.    Social St.   P.E.
        ...          ...          ...          ...          ...          ...
```

## 🎨 Customization Options

### Change Number of Periods
Edit `timetable_generator.py` line 95:
```python
def generate_timetable(self, grade, section, num_periods=7, days=days):
```

### Change Days
Edit `timetable_generator.py` line 141:
```python
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
```

### Change Colors
Edit `timetable_generator.py` lines 117-125:
```python
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
```

### Add More Information
Modify `input_template.xlsx` to include additional columns like:
- Room Number
- Subject Code
- Period Duration
- Building/Location

## 🔍 Validation & Troubleshooting

### Common Issues and Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| "No output files" | Missing sheets | Check sheet names exactly match: Staff, Subjects, Grades_Sections |
| "Empty timetables" | No subjects defined | Add subjects to Subjects sheet for each grade-section |
| "Staff not found" | Typo in staff name | Ensure staff names match exactly between Staff and Subjects sheets |
| "Sheet not found error" | Column names wrong | Check column names: Grade, Section, Subject, Staff |

### Running Validation
```bash
python validate_input.py
```

This will show:
- ✓ Statistics (staff count, subject count, etc.)
- ❌ Errors (must be fixed)
- ⚠️ Warnings (should be reviewed)

## 📈 Scaling the System

### For Large Schools (500+ students)
1. Create multiple sections per grade
2. Distribute subjects evenly across sections
3. Use the validator to catch conflicts early

### For Colleges (Multiple Departments)
1. Add department column to Subjects sheet
2. Use Grade as semester/year identifier
3. Use Section as department/specialization

### For Online Learning
1. Add "Mode" column (Online/In-Person)
2. Add "Zoom Link" column for online classes
3. Consider timezone when scheduling

## 🔧 Advanced Configuration

Edit `config.py` to customize:

```python
SCHEDULING_CONFIG = {
    'num_periods': 6,              # Periods per day
    'days': [...],                 # Days of the week
    'break_periods': [3],          # Which periods are breaks
    'period_duration': '45 min',   # Length of each period
    'start_time': '09:00 AM',      # Start time
}

COLOR_SCHEME = {
    'header_fill': "366092",       # Header background color
    'subject_fill': "E2EFDA",      # Subject cell color
    'break_fill': "FFF2CC",        # Break cell color
}
```

## 📝 Sample Workflow

### For a new school with 3 grades and 2 sections each:

1. **Create Staff Sheet**
   ```
   S001, Mr. John
   S002, Ms. Sarah
   S003, Dr. Kumar
   S004, Mrs. Emma
   S005, Mr. Raj
   S006, Ms. Priya
   ```

2. **Create Grades_Sections Sheet**
   ```
   10, A
   10, B
   11, A
   11, B
   12, A
   12, B
   ```

3. **Create Subjects Sheet** (6 subjects per grade-section × 6 sections = 36 rows)
   ```
   10, A, English, Mr. John
   10, A, Mathematics, Ms. Sarah
   10, A, Science, Dr. Kumar
   ...
   ```

4. **Validate**
   ```bash
   python validate_input.py
   ```

5. **Generate**
   ```bash
   python timetable_generator.py
   ```

6. **Output**
   - Timetable_Grade10_SectionA.xlsx
   - Timetable_Grade10_SectionB.xlsx
   - Timetable_Grade11_SectionA.xlsx
   - ... (6 files total)

## 📞 Support & Help

### Check These Resources First:
1. [QUICK_START.md](QUICK_START.md) - Quick setup guide
2. [README.md](README.md) - Detailed documentation
3. [EXAMPLES.md](EXAMPLES.md) - Usage examples and scenarios

### Common Questions:

**Q: Can I use the same teacher for multiple grades?**
A: Yes, simply list them multiple times in the Subjects sheet.

**Q: What if I have more than 6 subjects per period?**
A: Increase the number of periods or create multiple sections.

**Q: Can I customize the output color scheme?**
A: Yes, edit the `create_output_workbook()` method in `timetable_generator.py`.

**Q: How do I handle teacher lunch breaks?**
A: Add "Lunch Break" as a subject with "ADMIN" as the staff.

**Q: Can I export to other formats besides Excel?**
A: Currently supports Excel (.xlsx). You can modify the script to support PDF, CSV, etc.

## 🎓 Best Practices

1. **Validation First**: Always run `validate_input.py` before generating
2. **Backup Data**: Keep copies of your input files
3. **Test Small**: Start with one grade before doing all grades
4. **Review Output**: Check generated timetables for any issues
5. **Staff Load**: Monitor that no teacher has excessive periods
6. **Subject Mix**: Alternate theoretical and practical subjects

## 📋 Checklist Before Generation

- [ ] All staff members entered in Staff sheet
- [ ] All grade-section combinations in Grades_Sections sheet
- [ ] All subjects mapped to grade-sections in Subjects sheet
- [ ] No duplicate grade-section entries
- [ ] All staff names match exactly between sheets
- [ ] Minimum 6 subjects per grade-section (one per period)
- [ ] Validation passes without critical errors
- [ ] Output folder permissions allow writing files

## 💾 Saving and Sharing Timetables

### Individual Timetables
Each grade-section has its own file:
- Print individual timetables
- Share with parents via email
- Post on school website

### Master Schedule
Combine all timetables:
1. Open each generated file
2. Copy sheets to one master workbook
3. Use different sheet tabs for each grade-section

### PDF Export
1. Open generated .xlsx in Excel
2. File → Export as PDF
3. Share with stakeholders

---

**Generated Timetable System**
Ready to optimize your school/college scheduling!
