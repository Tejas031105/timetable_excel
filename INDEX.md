# INDEX - Timetable Generator System

## 📂 Complete File Structure

```
timetable-excel/
├── 🚀 START_HERE.txt                 ← READ THIS FIRST!
├── 📘 USER_GUIDE.md                  ← Complete guide
├── 📗 QUICK_START.md                 ← Fast setup (2 min)
├── 📕 README.md                      ← Technical docs
├── 📙 EXAMPLES.md                    ← Usage examples
├── INDEX.md                          ← This file
│
├── 🔧 PYTHON SCRIPTS
│   ├── timetable_generator.py        ← Main application
│   ├── validate_input.py             ← Data validation
│   └── config.py                     ← Configuration
│
├── 🖥️ LAUNCHER
│   └── run.bat                       ← Easy menu (Windows)
│
├── 📊 DATA FILES
│   ├── input_template.xlsx           ← Edit with your data
│   │   ├── Sheet: Staff              ← Teachers & staff
│   │   ├── Sheet: Subjects           ← Subject assignments
│   │   └── Sheet: Grades_Sections    ← All grade/section combos
│   │
│   └── output/                       ← Generated timetables
│       ├── Timetable_Grade10_SectionA.xlsx
│       ├── Timetable_Grade10_SectionB.xlsx
│       ├── Timetable_Grade11_SectionA.xlsx
│       └── Timetable_Grade11_SectionB.xlsx
│
└── 🎯 QUICK REFERENCE
    ├── How to start?    → Read START_HERE.txt
    ├── Need quick help? → Read QUICK_START.md
    ├── Want details?    → Read USER_GUIDE.md
    ├── Need examples?   → Read EXAMPLES.md
    ├── Technical Q?     → Read README.md
    └── Easy menu?       → Run run.bat (Windows)
```

---

## 📚 Documentation Map

### For Different Users

**Complete Beginner?**
1. Read [START_HERE.txt](START_HERE.txt) (3 min)
2. Read [QUICK_START.md](QUICK_START.md) (2 min)
3. Run [run.bat](run.bat) (Windows) or type `python timetable_generator.py`

**Want to Understand Everything?**
1. [USER_GUIDE.md](USER_GUIDE.md) - Complete system overview
2. [EXAMPLES.md](EXAMPLES.md) - Real-world scenarios
3. [README.md](README.md) - Technical details

**Have Specific Questions?**
- Input format → [README.md](README.md) "Input Template"
- Usage examples → [EXAMPLES.md](EXAMPLES.md)
- Customization → [USER_GUIDE.md](USER_GUIDE.md) "Customization"
- Troubleshooting → [USER_GUIDE.md](USER_GUIDE.md) "Troubleshooting"

---

## 🎯 Common Tasks

| Task | Solution | File |
|------|----------|------|
| Get started now | Run run.bat or `python timetable_generator.py` | run.bat |
| Understand system | Read START_HERE.txt then USER_GUIDE.md | START_HERE.txt |
| Quick setup | Follow steps in QUICK_START.md | QUICK_START.md |
| Fix error | Check validate_input.py output | validate_input.py |
| Customize output | Edit config.py or timetable_generator.py | config.py |
| See examples | Check different scenarios | EXAMPLES.md |
| Add more subjects | Edit input_template.xlsx Subjects sheet | input_template.xlsx |
| Generate again | Run python timetable_generator.py | timetable_generator.py |

---

## 🚀 Getting Started Workflow

```
1. Read START_HERE.txt (5 min)
   ↓
2. Double-click run.bat [Windows] 
   OR type: python timetable_generator.py [Mac/Linux]
   ↓
3. Choose option 1: "Validate Input File"
   ↓
4. If validation passes, choose option 3: "Generate Timetables"
   ↓
5. Check output/ folder for generated Excel files
   ↓
6. Open and share timetables!
```

---

## 📊 Input Data Preparation

**Edit input_template.xlsx with:**
- **Staff Sheet**: Teacher names and IDs
- **Subjects Sheet**: What subjects each grade/section has
- **Grades_Sections Sheet**: List of all grade/section combinations

**Rules:**
- ✅ Minimum 6 subjects per grade-section (one per period)
- ✅ All staff names must match exactly
- ✅ All grade-sections must be defined in all sheets
- ✅ No empty cells in required columns

**Validation:**
```bash
python validate_input.py
```

---

## 📤 Output Description

Each output file contains:
- **Title**: Grade and Section
- **5 Days**: Monday through Friday
- **6 Periods**: Period 1 through 6
- **Formatting**: Colors, borders, centered text
- **Content**: Subject + Staff name

**All files are in:** `output/` folder

---

## ⚙️ Key Features

✅ **Automatic scheduling** - Distributes subjects across week  
✅ **Professional formatting** - Colors, borders, alignment  
✅ **Data validation** - Catches errors before processing  
✅ **Scalable** - Works for any number of grades/sections  
✅ **Customizable** - Change colors, periods, days, etc.  
✅ **Easy input** - Simple Excel format  
✅ **Easy output** - Individual Excel files per grade-section  

---

## 🔧 System Requirements

**Python 3.6+**
```bash
pip install pandas openpyxl
```

**Windows/Mac/Linux**
- 100MB free disk space
- Excel or compatible software

---

## 📞 Quick Help

### "Where do I edit my data?"
→ `input_template.xlsx`

### "How do I run it?"
→ Type: `python timetable_generator.py`  
or Double-click: `run.bat` (Windows)

### "Where are the output files?"
→ `output/` folder

### "How do I customize the timetable?"
→ Edit `config.py` or `timetable_generator.py`

### "How do I validate my data?"
→ Type: `python validate_input.py`

### "What if I have an error?"
→ Run validation, it will tell you what's wrong

### "Can I add more subjects?"
→ Yes, add more rows to Subjects sheet in input_template.xlsx

### "Can I use different colors?"
→ Yes, edit COLOR_SCHEME in config.py

---

## 📋 Checklist

Before running:
- [ ] Python installed (`python --version`)
- [ ] pandas and openpyxl installed (`pip install pandas openpyxl`)
- [ ] input_template.xlsx edited with your data
- [ ] Validation passes (`python validate_input.py`)

After generating:
- [ ] Check output/ folder
- [ ] Review generated timetables
- [ ] Print or share files
- [ ] Get feedback from staff/students

---

## 🎓 Learning Path

**Just Starting?**
```
START_HERE.txt (5 min)
  ↓
QUICK_START.md (2 min)
  ↓
Run: python timetable_generator.py
  ↓
Success! 🎉
```

**Want to Learn More?**
```
USER_GUIDE.md (10 min)
  ↓
EXAMPLES.md (5 min)
  ↓
README.md (5 min)
  ↓
Ready to customize! 💪
```

---

## 💾 File Reference

| File | Size | Purpose | Read Time |
|------|------|---------|-----------|
| START_HERE.txt | 9KB | Welcome & overview | 5 min |
| QUICK_START.md | 4.5KB | Fast setup | 2 min |
| USER_GUIDE.md | 9KB | Complete guide | 10 min |
| EXAMPLES.md | 9KB | Usage scenarios | 5 min |
| README.md | 4KB | Technical docs | 5 min |
| INDEX.md | This | File map | 3 min |
| timetable_generator.py | 9.5KB | Main app | - |
| validate_input.py | 11KB | Validator | - |
| config.py | 1.5KB | Settings | - |
| run.bat | 2.3KB | Windows launcher | - |
| input_template.xlsx | 6.4KB | Sample data | - |

---

## ✨ Next Steps

1. **Read**: [START_HERE.txt](START_HERE.txt)
2. **Edit**: `input_template.xlsx` with your data
3. **Validate**: `python validate_input.py`
4. **Generate**: `python timetable_generator.py`
5. **Check**: `output/` folder
6. **Share**: Generated timetables with staff/students

---

**🎯 Ready to start? Begin with [START_HERE.txt](START_HERE.txt)!**
