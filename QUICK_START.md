# Quick Start Guide - Timetable Generator

## 🚀 Quick Setup (2 minutes)

### 1. First Run (Automatic)
Just run the script and it will automatically create a sample input file:
```
python timetable_generator.py
```

This creates:
- `input_template.xlsx` - Sample input file with example data
- `output/` folder with generated timetables

### 2. Customize Your Data
Open `input_template.xlsx` and edit the three sheets with your school data:

**Sheet: Staff**
```
Staff ID | Staff Name
S001     | Mr. John
S002     | Ms. Sarah
S003     | Dr. Kumar
```

**Sheet: Subjects** (Map subjects to grades/sections and assign staff)
```
Grade | Section | Subject          | Staff
10    | A       | English          | Mr. John
10    | A       | Mathematics      | Ms. Sarah
10    | A       | Science          | Dr. Kumar
10    | A       | Social Studies   | Mrs. Emma
10    | A       | Physical Edu.    | Mr. Raj
10    | A       | Computer Science | Ms. Priya
10    | B       | English          | Ms. Sarah
...
```

**Sheet: Grades_Sections** (List all grade-section combinations)
```
Grade | Section
10    | A
10    | B
11    | A
11    | B
12    | A
12    | B
```

### 3. Generate Timetables
Run the script again:
```
python timetable_generator.py
```

### 4. Check Output
- Open the `output` folder
- You'll find separate timetables for each grade/section:
  - `Timetable_Grade10_SectionA.xlsx`
  - `Timetable_Grade10_SectionB.xlsx`
  - etc.

## 📋 What Each Output File Contains

Each timetable shows:
- **Days**: Monday through Friday
- **Periods**: 6 periods per day (customizable)
- **Subject**: Class subject name
- **Staff**: Teacher assigned to that period

Example view:
```
Timetable - Grade 10, Section A

        Period 1    Period 2    Period 3    Period 4    Period 5    Period 6
Monday  English     Math        Science     Social St.  Phys. Ed.   Comp. Sci.
        (Mr. John)  (Ms. Sarah) (Dr. Kumar) (Mrs. Emma) (Mr. Raj)   (Ms. Priya)

Tuesday Math        Science     English     Comp. Sci.  Social St.  Phys. Ed.
        (Ms. Sarah) (Dr. Kumar) (Mr. John)  (Ms. Priya) (Mrs. Emma) (Mr. Raj)

...
```

## 🔧 Common Tasks

### Change Number of Periods
Edit `timetable_generator.py`, line ~100:
```python
timetable = self.generate_timetable(grade, section, num_periods=7, days=days)
```
Change `6` to your desired number of periods.

### Add Saturday Classes
Edit the `generate_all_timetables` method:
```python
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
```

### Add Break Periods
Modify the Subjects sheet to include "Break" as a subject with any staff member.

## 💡 Tips

1. **Evenly Distribute Subjects**: Make sure each grade has roughly the same number of subjects
2. **Staff Load**: Check that no staff member is overloaded with too many periods
3. **Core Subjects First**: Schedule important subjects during early periods when students are fresh
4. **Subject Variety**: Alternate between theoretical and practical subjects throughout the day

## ⚙️ Requirements

Install required packages:
```
pip install pandas openpyxl
```

## 🎨 Output Formatting

The generated timetables have:
- **Professional colors**: Blue headers, light green cells for subjects
- **Clear borders**: All cells have borders for easy reading
- **Center alignment**: All text is centered for consistency
- **Wrapped text**: Staff names appear on a second line
- **Optimized sizing**: Column widths and row heights adjusted automatically

## ❓ FAQ

**Q: Can I change the output colors?**
A: Yes, edit the `create_output_workbook()` method and modify the `PatternFill` and `Font` objects.

**Q: What if a grade has different subjects for different sections?**
A: Add separate rows in the Subjects sheet for each grade-section combination with their specific subjects.

**Q: Can I add more information like room numbers?**
A: Yes, modify the Subjects sheet to include a Room column, then update the output display in `create_output_workbook()`.

**Q: How do I handle teacher holidays or absences?**
A: Manually edit the generated Excel files or create substitute versions in the input file.

## 📞 Support

For issues or questions:
1. Check that all sheets have the correct names
2. Verify no duplicate grade-section combinations
3. Ensure all subjects in Subjects sheet have corresponding staff
4. Check Python version (3.6 or higher required)
