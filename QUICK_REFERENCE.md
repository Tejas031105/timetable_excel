# 📋 QUICK REFERENCE CARD

## Timetable Generator - Cheat Sheet

---

## 🚀 Start Here (Pick One)

### Windows Users
```
Double-click: run.bat
Then select: 3 (Validate Then Generate)
```

### Command Line (Any OS)
```bash
python timetable_generator.py
```

### Full Process (Recommended)
```bash
python validate_input.py
python timetable_generator.py
```

---

## 📊 Input Data Structure

### Three Required Sheets in `input_template.xlsx`:

**1. Staff Sheet**
| Column | Content |
|--------|---------|
| Staff ID | S001 |
| Staff Name | Mr. John |

**2. Subjects Sheet**
| Column | Content |
|--------|---------|
| Grade | 10 |
| Section | A |
| Subject | English |
| Staff | Mr. John |

**3. Grades_Sections Sheet**
| Column | Content |
|--------|---------|
| Grade | 10 |
| Section | A |

---

## ✅ Pre-Run Checklist

- [ ] Python 3.6+ installed
- [ ] `pip install pandas openpyxl`
- [ ] `input_template.xlsx` edited
- [ ] Run `python validate_input.py`
- [ ] No errors in validation
- [ ] Ready to generate!

---

## 🎯 File Locations

| File | Location | Purpose |
|------|----------|---------|
| Input data | `input_template.xlsx` | Edit with your data |
| Output files | `output/` | Find generated timetables |
| Main script | `timetable_generator.py` | Run to generate |
| Validator | `validate_input.py` | Check data before run |
| Config | `config.py` | Customize settings |
| Launcher | `run.bat` | Easy menu (Windows) |

---

## 📖 Documentation Quick Links

| Need | File | Time |
|------|------|------|
| Getting started | START_HERE.txt | 5 min |
| Quick setup | QUICK_START.md | 2 min |
| Full guide | USER_GUIDE.md | 15 min |
| Examples | EXAMPLES.md | 10 min |
| Technical | README.md | 10 min |
| Navigation | INDEX.md | 3 min |

---

## 🔧 Common Customizations

### Change Number of Periods
Edit `timetable_generator.py` line 95:
```python
num_periods=7  # Change from 6 to 7
```

### Add Saturday
Edit line 141:
```python
days = [..., 'Friday', 'Saturday']
```

### Change Header Color
Edit line 118:
```python
header_fill = PatternFill(start_color="FF0000", ...)  # Red
```

---

## ⚠️ Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| "No module named pandas" | pandas not installed | `pip install pandas` |
| "Sheet not found" | Wrong sheet name | Check exact spelling: Staff, Subjects, Grades_Sections |
| "Empty timetable" | No subjects for grade | Add subjects to Subjects sheet |
| "Staff not found" | Typo in staff name | Ensure exact match in Staff sheet |
| "File not found" | Missing input_template.xlsx | Run script once to create it |

---

## 📤 Output Files

Each grade-section generates:
```
Timetable_Grade{N}_Section{X}.xlsx
```

Example:
```
Timetable_Grade10_SectionA.xlsx
Timetable_Grade10_SectionB.xlsx
Timetable_Grade11_SectionA.xlsx
```

---

## 🎨 Output Format

Each file contains:
- Title: Grade and Section
- Days: Monday-Friday
- Periods: 6 per day (customizable)
- Content: Subject + Staff name
- Style: Colors, borders, alignment

---

## ✨ Key Features

✅ Automatic scheduling  
✅ Professional formatting  
✅ Data validation  
✅ Individual timetables per grade-section  
✅ Customizable  
✅ Works offline  
✅ No database needed  

---

## 📋 Data Entry Tips

1. **Exact matching**: Staff names must match exactly
2. **Minimum subjects**: At least 6 per grade-section (one per period)
3. **No duplicates**: Each grade-section only once
4. **No empty cells**: All required columns must have data
5. **Consistent formatting**: Use same case for names

---

## 🚦 Status Indicators

✅ Green check = Ready to use
⚠️ Yellow warning = Review but working
❌ Red error = Must fix before using

---

## 💡 Pro Tips

1. **Validate first**: Always run validator before generating
2. **Test small**: Start with one grade before full batch
3. **Backup data**: Keep copies of input files
4. **Review output**: Check generated files for correctness
5. **Distribute evenly**: Balance staff load across periods

---

## 🎓 For Different Users

### Complete Beginner
1. Read: START_HERE.txt
2. Run: `python timetable_generator.py`
3. Done!

### Intermediate
1. Edit: input_template.xlsx
2. Run: `python validate_input.py`
3. Run: `python timetable_generator.py`
4. Share: output/ files

### Advanced
1. Modify: config.py settings
2. Edit: timetable_generator.py code
3. Extend: Custom scheduling logic
4. Deploy: Automate with scripts

---

## 🔍 Validation Checklist

Run `python validate_input.py` to check:
- ✓ File is readable
- ✓ All required sheets exist
- ✓ All columns present
- ✓ No duplicate entries
- ✓ Staff names match
- ✓ Grade-sections consistent
- ✓ Minimum data requirements met

---

## 📞 Getting Help

**Not sure what to do?**
→ Read START_HERE.txt

**Need quick steps?**
→ Read QUICK_START.md

**Want to understand everything?**
→ Read USER_GUIDE.md

**Looking for examples?**
→ Read EXAMPLES.md

**Technical questions?**
→ Read README.md

**Can't find something?**
→ Read INDEX.md

---

## ⏱️ Typical Workflow Time

| Step | Time |
|------|------|
| Read START_HERE.txt | 5 min |
| Edit input_template.xlsx | 10-30 min |
| Validate data | 1 min |
| Generate timetables | 1 min |
| Review output | 5 min |
| **Total** | **20-40 min** |

---

## 📊 System Requirements

```
✓ Python 3.6+
✓ pandas (pip install pandas)
✓ openpyxl (pip install openpyxl)
✓ 100MB disk space
✓ Excel or compatible viewer
```

---

## 🎯 Success Criteria

Done successfully when:
- ✅ Validation passes
- ✅ Output files created
- ✅ Each grade-section has timetable
- ✅ Files are readable in Excel
- ✅ Formatting looks professional

---

## 🚀 Next Steps

1. **Now**: Read START_HERE.txt (5 min)
2. **Then**: Edit input_template.xlsx
3. **Next**: Run validation
4. **Finally**: Generate timetables
5. **Share**: Use output files

---

## 📝 File Inventory

Total: 17 files created
- 3 Python scripts
- 8 Documentation files
- 1 Input template
- 4 Output timetables
- 1 Windows launcher

---

## ✅ Verification

Everything is working:
- ✅ Sample input created
- ✅ Sample output generated
- ✅ Validation working
- ✅ Documentation complete
- ✅ Launcher ready

---

**Ready to start? Begin with START_HERE.txt!**

*Questions? Check INDEX.md for file navigation.*

---

**Quick Reference v1.0**
*Keep this handy!*
