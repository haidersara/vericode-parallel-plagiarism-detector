# VERICODE – INDIVIDUAL WORK PLAN

## Member 2: Ramsha

**Assigned Module:** Python Preprocessing and Tokenization

**Project:** Parallel Plagiarism Detection System

**Primary Responsibility:** Prepare C++ source submissions for accurate similarity comparison.

---

## 1. Module Objective

Develop a Python preprocessing pipeline that reads C++ submissions, extracts meaningful tokens, normalizes identifiers and generates token five-grams.

The preprocessing output must be consistent for all execution modes.

## 2. Assigned Tasks

### Phase A – File Handling

- Learn Python file handling.
- Read C++ source files from the input directory.
- Handle multiple submissions.
- Validate file extensions.
- Handle empty and unreadable files.
- Assign unique identifiers to submissions.

### Phase B – Tokenization

- Install and use Pygments.
- Use the C++ lexer.
- Extract meaningful programming tokens.
- Ignore comments and irrelevant whitespace.
- Preserve token order.
- Preserve original source line information.

### Phase C – Normalization

- Normalize identifiers according to the agreed algorithm.
- Replace variable names consistently.
- Replace function and other identifiers consistently where appropriate.
- Preserve keywords and operators.
- Preserve literals according to the agreed normalization policy.
- Avoid modifying the logical structure of code.

Document the exact normalization policy so every test uses the same rules.

### Phase D – Five-Gram Generation

- Generate consecutive groups of five tokens.
- Handle files containing fewer than five tokens.
- Store token groups in a consistent representation.
- Retain information needed for highlighting matching code sections.

### Phase E – Testing

- Test files with different formatting.
- Test files with different variable names.
- Test files with comments.
- Test empty files.
- Test invalid files.
- Verify that identical normalized code generates identical token sequences.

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

The preprocessing module should provide:

- Submission ID.
- Original file path.
- Ordered normalized tokens.
- Token five-grams.
- Original line mapping.

Use a documented data format, such as JSON or a shared Python data structure.

Coordinate the final interface with Sara and Ismail.

## 5. Testing Requirements

- [ ] Multiple C++ files can be read.
- [ ] Comments are excluded.
- [ ] Unnecessary whitespace does not affect tokens.
- [ ] Identifier normalization works.
- [ ] Token order is preserved.
- [ ] Five-grams are generated correctly.
- [ ] Short files are handled.
- [ ] Original line mappings are preserved.
- [ ] Invalid files are handled safely.

## 6. GitHub Working Procedure

1. Clone the main repository.
2. Create branch `feature/preprocessing`.
3. Implement the assigned Python modules.
4. Add automated tests.
5. Commit changes regularly.
6. Push the branch.
7. Open a pull request.
8. Explain the output format to the team.

Example commits:

```text
Implement C++ file reading
Add Pygments tokenization
Implement identifier normalization
Generate token five-grams
Add preprocessing tests
```

## 7. Coordination With Other Members

- Ismail: Provide prepared data in a format suitable for MPI processing.
- Sara: Agree on the token and five-gram representation used by the scoring engine.
- Khadijah: Preserve source paths and line mappings required by the dashboard.

## 8. Completion Criteria

- Multiple C++ files can be processed.
- Normalization works consistently.
- Five-grams are generated correctly.
- Original line information is available.
- Automated tests pass.
- The module is integrated into the main repository.

## 9. Daily Progress Report

| Day | Work Completed | Status |
|---|---|---|
| Day 1 | File reading setup | Pending |
| Day 2 | Tokenization | Pending |
| Day 3 | Normalization | Pending |
| Day 4 | Five-gram generation | Pending |
| Day 5 | Testing and integration | Pending |

## 10. Final Deliverables

- Python preprocessing modules.
- Automated tests.
- Sample preprocessing outputs.
- Documentation of normalization.
- GitHub commits and pull request.
- Short explanation for the final presentation.
