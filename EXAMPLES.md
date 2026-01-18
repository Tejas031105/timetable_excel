# Usage Examples and Scenarios

## Example 1: Basic School Timetable

### Input Data

**Staff Sheet:**
```
Staff ID | Staff Name
S001     | Mr. John
S002     | Ms. Sarah
S003     | Dr. Kumar
S004     | Mrs. Emma
S005     | Mr. Raj
S006     | Ms. Priya
```

**Subjects Sheet:**
```
Grade | Section | Subject              | Staff
10    | A       | English              | Mr. John
10    | A       | Mathematics          | Ms. Sarah
10    | A       | Science              | Dr. Kumar
10    | A       | Social Studies       | Mrs. Emma
10    | A       | Physical Education   | Mr. Raj
10    | A       | Computer Science     | Ms. Priya
10    | B       | English              | Ms. Sarah
10    | B       | Mathematics          | Dr. Kumar
10    | B       | Science              | Mrs. Emma
10    | B       | Social Studies       | Mr. Raj
10    | B       | Physical Education   | Ms. Priya
10    | B       | Computer Science     | Mr. John
```

**Grades_Sections Sheet:**
```
Grade | Section
10    | A
10    | B
11    | A
11    | B
```

### Output Generated:
- Timetable_Grade10_SectionA.xlsx
- Timetable_Grade10_SectionB.xlsx
- Timetable_Grade11_SectionA.xlsx
- Timetable_Grade11_SectionB.xlsx

---

## Example 2: College with Multiple Departments

### Input Data

**Subjects Sheet (Extended):**
```
Grade | Section | Subject              | Staff
1st   | CSE-A   | Data Structures      | Dr. Kumar
1st   | CSE-A   | Database Management  | Ms. Sarah
1st   | CSE-A   | Web Development      | Mr. John
1st   | CSE-B   | Data Structures      | Dr. Kumar
1st   | CSE-B   | Database Management  | Mr. Raj
1st   | CSE-B   | Web Development      | Ms. Priya
1st   | ECE-A   | Digital Electronics  | Mrs. Emma
1st   | ECE-A   | Circuit Theory       | Mr. Raj
1st   | ECE-A   | Microprocessors      | Ms. Priya
```

---

## Example 3: Including Break Periods

### Subjects Sheet with Breaks:**
```
Grade | Section | Subject              | Staff
10    | A       | English              | Mr. John
10    | A       | Mathematics          | Ms. Sarah
10    | A       | Science              | Dr. Kumar
10    | A       | BREAK                | ADMIN
10    | A       | Social Studies       | Mrs. Emma
10    | A       | Physical Education   | Mr. Raj
```

---

## Example 4: Lab/Practical Sessions

### Subjects Sheet with Practical:**
```
Grade | Section | Subject              | Staff
10    | A       | English              | Mr. John
10    | A       | Mathematics          | Ms. Sarah
10    | A       | Science Lab          | Dr. Kumar
10    | A       | Computer Lab         | Ms. Priya
10    | A       | Social Studies       | Mrs. Emma
10    | A       | Physical Education   | Mr. Raj
```

---

## Customization Examples

### Modify to 8 Periods per Day

Edit the script in `timetable_generator.py`:

```python
def create_output_workbook(self, grade, section):
    """Create an Excel workbook for a specific grade and section"""
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    periods = list(range(1, 9))  # Change from 7 to 9 for 8 periods
    
    # ... rest of the code
```

Also update the Subjects sheet to include 8 subjects per grade/section.

### Add Room Numbers

**Modified Subjects Sheet:**
```
Grade | Section | Subject              | Staff      | Room
10    | A       | English              | Mr. John   | 101
10    | A       | Mathematics          | Ms. Sarah  | 102
10    | A       | Science              | Dr. Kumar  | Lab-1
```

**Update timetable_generator.py:**
```python
def read_input(self):
    # ... existing code ...
    if 'Subjects' in excel_file.sheet_names:
        self.subjects_data = pd.read_excel(self.input_file, sheet_name='Subjects')

def create_output_workbook(self, grade, section):
    # ... existing code ...
    if day in timetable and period in timetable[day]:
        subject_info = timetable[day][period]
        room = subject_info.get('Room', 'N/A')
        cell.value = f"{subject_info['Subject']}\n{subject_info['Staff']}\nRoom: {room}"
```

### Schedule with Specific Constraints

**Modified Subjects Sheet with Priority:**
```
Grade | Section | Subject              | Staff      | Priority | Preferred_Day
10    | A       | English              | Mr. John   | 1        | Monday, Wednesday
10    | A       | Mathematics          | Ms. Sarah  | 1        | Tuesday, Thursday
10    | A       | Science              | Dr. Kumar  | 2        | Any
```

---

## Output Examples

### Sample Timetable View

**Grade 10, Section A - Monday to Friday**

```
┌─────────┬──────────┬──────────┬──────────┬──────────┬──────────┬──────────┐
│   Day   │Period 1  │Period 2  │Period 3  │Period 4  │Period 5  │Period 6  │
├─────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│ Monday  │ English  │  Math    │ Science  │Break     │ Soc.St.  │ P.E.     │
│         │(Mr.John) │(Ms.Sarah)│(Dr.Kumar)│          │(Mrs.Emma)│(Mr. Raj) │
├─────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│Tuesday  │  Math    │ Science  │ English  │Break     │ Comp.Sci.│ Soc.St.  │
│         │(Ms.Sarah)│(Dr.Kumar)│(Mr.John) │          │(Ms.Priya)│(Mrs.Emma)│
├─────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│ Weds.   │ Science  │ English  │  Math    │Break     │ P.E.     │ Comp.Sci.│
│         │(Dr.Kumar)│(Mr.John) │(Ms.Sarah)│          │(Mr. Raj) │(Ms.Priya)│
├─────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│Thurs.   │Comp.Sci. │ Soc.St.  │ P.E.     │Break     │ English  │ Science  │
│         │(Ms.Priya)│(Mrs.Emma)│(Mr. Raj) │          │(Mr.John) │(Dr.Kumar)│
├─────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│Friday   │ Soc.St.  │ P.E.     │Comp.Sci. │Break     │  Math    │ English  │
│         │(Mrs.Emma)│(Mr. Raj) │(Ms.Priya)│          │(Ms.Sarah)│(Mr.John) │
└─────────┴──────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
```

---

## Tips for Different Scenarios

### For Schools:
1. Ensure popular teachers have balanced load
2. Alternate theoretical and practical subjects
3. Schedule PE/Sports in the afternoon
4. Place Art/Music near end of day

### For Colleges:
1. Group lab sessions together
2. Avoid back-to-back lectures by same instructor
3. Consider student travel time between departments
4. Schedule core subjects in morning slots

### For Online Learning:
1. Add "Online" column to subjects
2. Add "Zoom Link" column
3. Include break times for video fatigue

### For Hybrid Models:
1. Add "Mode" column (In-Person/Online)
2. Coordinate physical classroom availability
3. Stagger in-person sessions

---

## Troubleshooting Specific Issues

**Problem: Staff member has too many consecutive periods**
Solution: Add more staff members or split subjects across multiple staff

**Problem: Same subject appears twice in same day**
Solution: Add more diverse subjects to the Subjects sheet

**Problem: Uneven distribution of staff**
Solution: Check Subjects sheet - redistribute subjects to other staff

**Problem: Excel file is empty**
Solution: Verify that all three sheets (Staff, Subjects, Grades_Sections) exist and have data

---

## Advanced: Automated Constraint Validation

Before running the generator, verify:
1. All staff members listed in Subjects sheet exist in Staff sheet
2. Number of subjects ≥ number of periods (at least one subject per period)
3. Each grade-section in Subjects sheet has a row in Grades_Sections sheet
4. No duplicate grade-section combinations in Grades_Sections sheet
