"""
Input Validation Script for Timetable Generator
Validates input Excel file before generating timetables
"""

import pandas as pd
import sys

class InputValidator:
    """Validate input Excel file for timetable generation"""
    
    def __init__(self, input_file):
        self.input_file = input_file
        self.errors = []
        self.warnings = []
        self.stats = {}
    
    def validate(self):
        """Run all validation checks"""
        print("=" * 60)
        print("TIMETABLE GENERATOR - INPUT VALIDATION")
        print("=" * 60)
        
        # Check file exists and can be read
        if not self._check_file_readable():
            return False
        
        # Check required sheets
        if not self._check_required_sheets():
            return False
        
        # Validate each sheet
        self._validate_staff_sheet()
        self._validate_subjects_sheet()
        self._validate_grades_sections_sheet()
        
        # Cross-validation
        self._validate_staff_references()
        self._validate_grade_section_references()
        
        # Print results
        return self._print_results()
    
    def _check_file_readable(self):
        """Check if file can be read"""
        try:
            pd.ExcelFile(self.input_file)
            print(f"\n✓ File readable: {self.input_file}")
            return True
        except Exception as e:
            self.errors.append(f"Cannot read file: {e}")
            return False
    
    def _check_required_sheets(self):
        """Check if all required sheets exist"""
        try:
            excel_file = pd.ExcelFile(self.input_file)
            required_sheets = ['Staff', 'Subjects', 'Grades_Sections']
            available_sheets = excel_file.sheet_names
            
            all_present = True
            for sheet in required_sheets:
                if sheet in available_sheets:
                    print(f"✓ Sheet found: {sheet}")
                else:
                    self.errors.append(f"Missing sheet: {sheet}")
                    all_present = False
            
            return all_present
        except Exception as e:
            self.errors.append(f"Error checking sheets: {e}")
            return False
    
    def _validate_staff_sheet(self):
        """Validate Staff sheet structure and content"""
        print("\n--- Validating Staff Sheet ---")
        try:
            df = pd.read_excel(self.input_file, sheet_name='Staff')
            
            # Check columns
            required_cols = ['Staff ID', 'Staff Name']
            for col in required_cols:
                if col not in df.columns:
                    self.errors.append(f"Staff sheet: Missing column '{col}'")
            
            # Check for empty rows
            if df.empty:
                self.errors.append("Staff sheet: No data found")
            else:
                print(f"✓ Staff count: {len(df)}")
                self.stats['staff_count'] = len(df)
            
            # Check for duplicates
            if 'Staff ID' in df.columns:
                duplicates = df['Staff ID'].duplicated().sum()
                if duplicates > 0:
                    self.warnings.append(f"Staff sheet: {duplicates} duplicate Staff IDs")
            
            # Check for null values
            if df.isnull().values.any():
                null_count = df.isnull().sum().sum()
                self.warnings.append(f"Staff sheet: {null_count} empty cells")
        
        except Exception as e:
            self.errors.append(f"Staff sheet validation error: {e}")
    
    def _validate_subjects_sheet(self):
        """Validate Subjects sheet structure and content"""
        print("\n--- Validating Subjects Sheet ---")
        try:
            df = pd.read_excel(self.input_file, sheet_name='Subjects')
            
            # Check columns
            required_cols = ['Grade', 'Section', 'Subject', 'Staff']
            for col in required_cols:
                if col not in df.columns:
                    self.errors.append(f"Subjects sheet: Missing column '{col}'")
            
            if df.empty:
                self.errors.append("Subjects sheet: No data found")
            else:
                print(f"✓ Subject entries: {len(df)}")
                self.stats['subject_count'] = len(df)
            
            # Check for null values
            if df.isnull().values.any():
                null_count = df.isnull().sum().sum()
                self.warnings.append(f"Subjects sheet: {null_count} empty cells")
            
            # Statistics
            if 'Grade' in df.columns and 'Section' in df.columns:
                grade_sections = df.groupby(['Grade', 'Section']).size()
                print(f"✓ Grade-Section combinations found:")
                for (grade, section), count in grade_sections.items():
                    print(f"   - Grade {grade}, Section {section}: {count} subjects")
                self.stats['grade_sections'] = grade_sections.to_dict()
        
        except Exception as e:
            self.errors.append(f"Subjects sheet validation error: {e}")
    
    def _validate_grades_sections_sheet(self):
        """Validate Grades_Sections sheet"""
        print("\n--- Validating Grades_Sections Sheet ---")
        try:
            df = pd.read_excel(self.input_file, sheet_name='Grades_Sections')
            
            # Check columns
            required_cols = ['Grade', 'Section']
            for col in required_cols:
                if col not in df.columns:
                    self.errors.append(f"Grades_Sections sheet: Missing column '{col}'")
            
            if df.empty:
                self.errors.append("Grades_Sections sheet: No data found")
            else:
                print(f"✓ Grade-Section combinations: {len(df)}")
                self.stats['grade_section_count'] = len(df)
            
            # Check for duplicates
            if 'Grade' in df.columns and 'Section' in df.columns:
                df_copy = df.copy()
                df_copy['GradeSection'] = df_copy['Grade'].astype(str) + df_copy['Section'].astype(str)
                duplicates = df_copy['GradeSection'].duplicated().sum()
                if duplicates > 0:
                    self.warnings.append(f"Grades_Sections sheet: {duplicates} duplicate combinations")
        
        except Exception as e:
            self.errors.append(f"Grades_Sections sheet validation error: {e}")
    
    def _validate_staff_references(self):
        """Validate that all staff in Subjects sheet exist in Staff sheet"""
        print("\n--- Validating Staff References ---")
        try:
            staff_df = pd.read_excel(self.input_file, sheet_name='Staff')
            subjects_df = pd.read_excel(self.input_file, sheet_name='Subjects')
            
            if 'Staff' in subjects_df.columns and 'Staff Name' in staff_df.columns:
                staff_list = staff_df['Staff Name'].unique()
                subjects_staff = subjects_df['Staff'].unique()
                
                missing_staff = [s for s in subjects_staff if s not in staff_list]
                if missing_staff:
                    self.errors.append(f"Staff not found in Staff sheet: {missing_staff}")
                else:
                    print(f"✓ All staff members referenced in Subjects sheet exist")
        
        except Exception as e:
            self.warnings.append(f"Staff reference validation error: {e}")
    
    def _validate_grade_section_references(self):
        """Validate that all grade-sections in Subjects exist in Grades_Sections"""
        print("\n--- Validating Grade-Section References ---")
        try:
            grades_sections_df = pd.read_excel(self.input_file, sheet_name='Grades_Sections')
            subjects_df = pd.read_excel(self.input_file, sheet_name='Subjects')
            
            if all(col in grades_sections_df.columns for col in ['Grade', 'Section']):
                if all(col in subjects_df.columns for col in ['Grade', 'Section']):
                    # Create sets of (grade, section) tuples
                    gs_set = set(zip(grades_sections_df['Grade'], grades_sections_df['Section']))
                    subject_gs_set = set(zip(subjects_df['Grade'], subjects_df['Section']))
                    
                    missing_gs = subject_gs_set - gs_set
                    if missing_gs:
                        self.errors.append(f"Grade-Sections in Subjects but not in Grades_Sections: {missing_gs}")
                    
                    unused_gs = gs_set - subject_gs_set
                    if unused_gs:
                        self.warnings.append(f"Grade-Sections defined but no subjects assigned: {unused_gs}")
                    
                    if not missing_gs and not unused_gs:
                        print(f"✓ All grade-section references are consistent")
        
        except Exception as e:
            self.warnings.append(f"Grade-section reference validation error: {e}")
    
    def _print_results(self):
        """Print validation results"""
        print("\n" + "=" * 60)
        print("VALIDATION RESULTS")
        print("=" * 60)
        
        # Statistics
        print("\nStatistics:")
        for key, value in self.stats.items():
            if isinstance(value, dict):
                print(f"  {key}: {len(value)} combinations")
            else:
                print(f"  {key}: {value}")
        
        # Errors
        if self.errors:
            print(f"\n❌ ERRORS ({len(self.errors)}):")
            for error in self.errors:
                print(f"  - {error}")
        
        # Warnings
        if self.warnings:
            print(f"\n⚠️  WARNINGS ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"  - {warning}")
        
        # Final status
        print("\n" + "=" * 60)
        if not self.errors:
            print("✓ VALIDATION PASSED - Ready to generate timetables!")
            print("=" * 60)
            return True
        else:
            print("❌ VALIDATION FAILED - Please fix errors before generating timetables")
            print("=" * 60)
            return False

def main():
    """Main function"""
    input_file = 'input_template.xlsx'
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    
    validator = InputValidator(input_file)
    success = validator.validate()
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
