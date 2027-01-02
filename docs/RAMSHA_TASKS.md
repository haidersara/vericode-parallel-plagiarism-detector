
# VERICODE – INDIVIDUAL WORK PLAN

## Member 2: Ramsha

**Assigned Module:** Python Preprocessing and Tokenization

**Primary Responsibility:** Prepare C++ source submissions for accurate similarity comparison.

## 1. Module Objective

Develop a Python preprocessing pipeline that reads C++ submissions, extracts meaningful tokens, normalizes identifiers and generates token five-grams.

The same prepared data must be used by sequential, OpenMP, MPI and hybrid execution modes.

## 2. Assigned Tasks

### Phase A – File Handling and Validation
- Read multiple C++ source files.
- Validate file extensions.
- Assign unique submission IDs.
- Handle empty and unreadable files.
- Enforce the proposed 1 MB maximum file size.
- Display a warning for files above 100 KB.
- Enforce the proposed maximum of 500 files per run.
- Record validation status and errors.

### Phase B – Tokenization
- Install and use Pygments.
- Use the C++ lexer.
- Extract meaningful programming tokens.
- Ignore comments and irrelevant whitespace.
- Preserve token order.
- Preserve original source line information.

### Phase C – Normalization
- Normalize identifiers consistently.
- Preserve keywords and operators.
- Define and document literal normalization.
- Apply identical normalization rules to all submissions.
- Avoid changing the logical structure of code.

### Phase D – Five-Gram Generation
- Generate consecutive groups of five tokens.
- Preserve token order.
- Handle files containing fewer than five tokens.
- Retain original source line mappings.
- Use a consistent output format.
- Flag files with fewer than five tokens for manual review.

### Phase E – Testing
- Test different C++ files.
- Test different formatting.
- Test comments and whitespace.
- Test different variable names.
- Test empty and invalid files.
- Verify identifier normalization.
- Verify five-gram generation.
- Verify original line mappings.

## 3. Files to Create

```text
preprocessing/
├── prepare.py
├── tokenization.py
└── normalization.py

tests/
└── test_preprocessing.py

docs/
└── RAMSHA_TASKS.md
```

## 4. Expected Output

- Submission ID.
- Original file path.
- Ordered normalized tokens.
- Token five-grams.
- Original line mappings.
- Validation status and review flags.

Coordinate the output format with Sara, Ismail and Khadijah.

## 5. Testing Requirements

- [x] Multiple C++ files can be read.
- [x] File extensions are validated.
- [x] File size limits are handled.
- [x] Empty files are handled.
- [x] Comments are excluded.
- [x] Unnecessary whitespace is ignored.
- [x] Identifier normalization works.
- [x] Keywords and operators are preserved.
- [x] Token order is preserved.
- [x] Five-grams are generated correctly.
- [x] Short files are flagged for manual review.
- [x] Original line mappings are preserved.

## 6. GitHub Working Procedure

1. Clone the repository.
2. Create branch feature/preprocessing.
3. Implement the Python modules.
4. Add automated tests.
5. Document normalization rules.
6. Commit and push changes.
7. Open a pull request.

Suggested commits:

```text
Implement C++ file reading and validation
Add Pygments tokenization
Implement identifier normalization
Generate token five-grams
Add preprocessing tests
```

## 7. Coordination With Other Members

- Ismail: Provide prepared data for MPI processing.
- Sara: Agree on the five-gram representation.
- Khadijah: Preserve original paths and line mappings for code highlighting.

## 8. Completion Criteria

- Multiple C++ files can be processed.
- Normalization works consistently.
- Five-grams are generated correctly.
- Short files are flagged.
- Original line information is available.
- Tests pass.
- Data is compatible with all execution modes.

## 9. Daily Progress Report

| Day | Work Completed | Status |
|---|---|---|
| Day 1 | File reading and validation (`preprocessing/prepare.py`) | Completed |
| Day 2 | Pygments C++ tokenization (`preprocessing/tokenization.py`) | Completed |
| Day 3 | Consistent normalization (`preprocessing/normalization.py`, `docs/NORMALIZATION_RULES.md`) | Completed |
| Day 4 | Five-gram generation and line-mapping helpers | Completed |
| Day 5 | Automated tests (`tests/test_preprocessing.py`, 24 passed) and sample output (`results/sample_preprocessed.json`); team integration & PR pending | In progress |

## 10. Final Deliverables

- Python preprocessing modules.
- Automated tests.
- Sample preprocessing outputs.
- Normalization documentation.
- GitHub commits and pull request.
- Short explanation for final presentation.
