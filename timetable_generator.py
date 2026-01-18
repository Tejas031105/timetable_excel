"""
Timetable Generator for Schools and Colleges
Reads input Excel file with staff, subjects, grades, and sections
Generates individual timetables for each grade and section
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from collections import defaultdict
import os
from datetime import datetime

class TimetableGenerator:
    def __init__(self, input_file):
        """Initialize the timetable generator with input Excel file"""
        self.input_file = input_file
        self.staff_data = None
        self.subjects_data = None
        self.grades_sections = None
        self.timetables = defaultdict(dict)
        
    def read_input(self):
        """Read all sheets from input Excel file"""
        try:
            excel_file = pd.ExcelFile(self.input_file)
            print(f"Available sheets: {excel_file.sheet_names}")
            
            # Read different sheets
            if 'Staff' in excel_file.sheet_names:
                self.staff_data = pd.read_excel(self.input_file, sheet_name='Staff')
            
            if 'Subjects' in excel_file.sheet_names:
                self.subjects_data = pd.read_excel(self.input_file, sheet_name='Subjects')
            
            if 'Grades_Sections' in excel_file.sheet_names:
                self.grades_sections = pd.read_excel(self.input_file, sheet_name='Grades_Sections')
            
            print("Input data loaded successfully!")
            return True
        except Exception as e:
            print(f"Error reading input file: {e}")
            return False
    
    def generate_timetable(self, grade, section, num_periods=6, days=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']):
        """Generate a timetable for a specific grade and section"""
        # Get subjects for this grade
        grade_subjects = self.subjects_data[self.subjects_data['Grade'] == grade].copy()
        
        if grade_subjects.empty:
            print(f"No subjects found for Grade {grade}")
            return None
        
        # Create timetable grid (days x periods)
        timetable = defaultdict(dict)
        subject_list = grade_subjects['Subject'].tolist()
        staff_list = grade_subjects['Staff'].tolist()
        
        # Simple round-robin scheduling
        subject_period = 0
        for day_idx, day in enumerate(days):
            for period in range(1, num_periods + 1):
                if subject_list:
                    subject = subject_list[subject_period % len(subject_list)]
                    staff = staff_list[subject_period % len(staff_list)]
                    timetable[day][period] = {
                        'Subject': subject,
                        'Staff': staff
                    }
                    subject_period += 1
        
        return timetable
    
    def create_output_workbook(self, grade, section):
        """Create an Excel workbook for a specific grade and section"""
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
        periods = list(range(1, 7))  # 6 periods
        
        # Generate timetable
        timetable = self.generate_timetable(grade, section, num_periods=6, days=days)
        
        if not timetable:
            return None
        
        # Create workbook
        wb = Workbook()
        ws = wb.active
        ws.title = f"Grade {grade} - Section {section}"
        
        # Define styles
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=12)
        day_fill = PatternFill(start_color="B4C7E7", end_color="B4C7E7", fill_type="solid")
        day_font = Font(bold=True, size=11)
        subject_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        center_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
        
        # Title
        ws['A1'] = f"Timetable - Grade {grade}, Section {section}"
        ws['A1'].font = Font(bold=True, size=14, color="FFFFFF")
        ws['A1'].fill = header_fill
        ws.merge_cells('A1:G1')
        ws['A1'].alignment = center_align
        
        # Column headers (Periods)
        ws['A2'] = 'Day'
        ws['A2'].font = day_font
        ws['A2'].fill = day_fill
        ws['A2'].border = border
        ws['A2'].alignment = center_align
        
        for col, period in enumerate(periods, start=2):
            cell = ws.cell(row=2, column=col)
            cell.value = f'Period {period}'
            cell.font = day_font
            cell.fill = day_fill
            cell.border = border
            cell.alignment = center_align
        
        # Fill timetable
        for row, day in enumerate(days, start=3):
            # Day name
            day_cell = ws.cell(row=row, column=1)
            day_cell.value = day
            day_cell.font = day_font
            day_cell.fill = day_fill
            day_cell.border = border
            day_cell.alignment = center_align
            
            # Subjects and staff
            for col, period in enumerate(periods, start=2):
                cell = ws.cell(row=row, column=col)
                if day in timetable and period in timetable[day]:
                    subject_info = timetable[day][period]
                    cell.value = f"{subject_info['Subject']}\n({subject_info['Staff']})"
                
                cell.fill = subject_fill
                cell.border = border
                cell.alignment = center_align
                cell.font = Font(size=10)
        
        # Adjust column widths
        ws.column_dimensions['A'].width = 15
        for col in range(2, 8):
            ws.column_dimensions[chr(64+col)].width = 20
        
        # Adjust row heights
        ws.row_dimensions[2].height = 20
        for row in range(3, 3+len(days)):
            ws.row_dimensions[row].height = 40
        
        return wb
    
    def generate_all_timetables(self, output_dir='output'):
        """Generate timetables for all grades and sections"""
        if not self.grades_sections is not None:
            print("No grades and sections data available")
            return False
        
        # Create output directory
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Generate timetable for each grade and section
        for idx, row in self.grades_sections.iterrows():
            grade = row['Grade']
            section = row['Section']
            
            print(f"Generating timetable for Grade {grade}, Section {section}...")
            
            wb = self.create_output_workbook(grade, section)
            if wb:
                filename = f"{output_dir}/Timetable_Grade{grade}_Section{section}.xlsx"
                wb.save(filename)
                print(f"  ✓ Saved: {filename}")
        
        print("\nAll timetables generated successfully!")
        return True

def create_sample_input():
    """Create a sample input Excel file with template structure"""
    output_file = 'input_template.xlsx'
    
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        # Staff sheet
        staff_df = pd.DataFrame({
            'Staff ID': ['S001', 'S002', 'S003', 'S004', 'S005', 'S006'],
            'Staff Name': ['Mr. John', 'Ms. Sarah', 'Dr. Kumar', 'Mrs. Emma', 'Mr. Raj', 'Ms. Priya']
        })
        staff_df.to_excel(writer, sheet_name='Staff', index=False)
        
        # Subjects sheet
        subjects_df = pd.DataFrame({
            'Grade': [10, 10, 10, 10, 10, 10, 11, 11, 11, 11, 11, 11],
            'Section': ['A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A'],
            'Subject': ['English', 'Mathematics', 'Science', 'Social Studies', 'Physical Education', 'Computer Science',
                       'English', 'Mathematics', 'Physics', 'Chemistry', 'Biology', 'History'],
            'Staff': ['Mr. John', 'Ms. Sarah', 'Dr. Kumar', 'Mrs. Emma', 'Mr. Raj', 'Ms. Priya',
                     'Mr. John', 'Ms. Sarah', 'Dr. Kumar', 'Mrs. Emma', 'Mr. Raj', 'Ms. Priya']
        })
        subjects_df.to_excel(writer, sheet_name='Subjects', index=False)
        
        # Grades and Sections sheet
        grades_sections_df = pd.DataFrame({
            'Grade': [10, 10, 11, 11],
            'Section': ['A', 'B', 'A', 'B']
        })
        grades_sections_df.to_excel(writer, sheet_name='Grades_Sections', index=False)
    
    print(f"Sample input template created: {output_file}")
    return output_file

if __name__ == "__main__":
    import sys
    
    # Create sample input if needed
    input_file = 'input_template.xlsx'
    
    if not os.path.exists(input_file):
        print("Creating sample input file...")
        create_sample_input()
    
    # Generate timetables
    generator = TimetableGenerator(input_file)
    if generator.read_input():
        generator.generate_all_timetables('output')
    else:
        print("Failed to read input file")
