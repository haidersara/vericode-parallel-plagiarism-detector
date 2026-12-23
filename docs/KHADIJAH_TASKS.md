
# VERICODE – INDIVIDUAL WORK PLAN

## Member 4: Khadijah

**Assigned Module:** Streamlit Dashboard and System Validation

**Primary Responsibility:** Develop the user interface and validate the complete system.

## 1. Module Objective

Develop an interactive Streamlit dashboard that allows users to view similarity results, inspect matching code sections, filter results and export reports.

Validate that the different execution modes produce consistent similarity scores.

## 2. Assigned Tasks

### Phase A – Dashboard Setup
- Set up the Streamlit environment.
- Create the main dashboard.
- Design a clean and understandable layout.
- Add a project title and description.
- Create a section for selecting input submissions.

### Phase B – Input and Execution Interface
- Allow users to select or upload C++ submissions.
- Validate uploaded files.
- Add execution mode selection.
- Support sequential, OpenMP, MPI and hybrid modes as they become available.
- Display useful error messages.
- Display processing status.
- Do not present an execution mode as available until it is integrated and tested.

### Phase C – Results Visualization
- Display compared submission pairs.
- Display similarity percentages.
- Rank results by similarity.
- Add a configurable similarity threshold.
- Display matching five-gram counts.
- Add filters for results.

### Phase D – Code Comparison
- Display two source files side by side.
- Highlight matching code sections.
- Use original line mappings provided by Ramsha.
- Use matching five-gram information provided by Sara.
- Show relevant submission identifiers.

### Phase E – Report Export
- Implement CSV export.
- Include submission identifiers and similarity scores.
- Include intersection and union counts.
- Include relevant review flags where applicable.
- Ensure exported reports are understandable.

### Phase F – System Validation
- Compare sequential, OpenMP, MPI and hybrid outputs.
- Check whether scores match.
- Check that all expected comparison pairs are present.
- Test small and larger datasets.
- Record usability and integration issues.

### Phase G – Performance Visualization
- Collect actual execution-time measurements.
- Display execution-time comparisons.
- Visualize speedup.
- Visualize parallel efficiency.
- Identify the number of threads and processes used.
- Distinguish comparison-stage time from end-to-end time.

## 3. Files to Create

```text
app/
├── app.py
└── components/

tests/
└── test_dashboard.py

docs/
└── KHADIJAH_TASKS.md
```

## 4. Expected Dashboard Sections

1. Project overview.
2. Submission input.
3. Execution mode selection.
4. Similarity results.
5. Ranked comparison table.
6. Threshold filtering.
7. Side-by-side code viewer.
8. Performance charts.
9. CSV download.

## 5. Testing Requirements

- [ ] Dashboard launches successfully.
- [ ] Input validation works.
- [ ] Execution mode selection works.
- [ ] Similarity results display correctly.
- [ ] Ranking works.
- [ ] Threshold filtering works.
- [ ] Code comparison works.
- [ ] Matching sections are highlighted correctly.
- [ ] CSV export works.
- [ ] Performance charts use actual measurements.
- [ ] Results agree across execution modes.

## 6. GitHub Working Procedure

1. Clone the repository.
2. Create branch feature/streamlit-dashboard.
3. Develop the dashboard.
4. Use synthetic C++ files for initial testing.
5. Integrate with the scoring engine.
6. Add automated tests.
7. Commit and push changes.
8. Open a pull request.

Suggested commits:

```text
Create Streamlit dashboard
Add submission input interface
Display similarity results
Implement threshold filtering
Add code comparison view
Implement CSV export
Add performance charts
Validate execution modes
```

## 7. Coordination With Other Members

- Ramsha: Receive file paths and original line mappings.
- Sara: Receive the common similarity result format and matching five-gram information.
- Ismail: Receive MPI and hybrid execution results through the shared interface.

## 8. Completion Criteria

- Dashboard runs successfully.
- Similarity results display correctly.
- Code comparison works.
- CSV reports can be exported.
- Performance visualizations use actual measurements.
- Available execution modes are validated.
- Documentation and tests are completed.

## 9. Daily Progress Report

| Day | Work Completed | Status |
|---|---|---|
| Day 1 | Dashboard setup | Pending |
| Day 2 | Input interface | Pending |
| Day 3 | Results display | Pending |
| Day 4 | Code comparison and export | Pending |
| Day 5 | Integration and validation | Pending |

## 10. Final Deliverables

- Streamlit dashboard.
- Code comparison interface.
- CSV export feature.
- Performance charts.
- Dashboard tests.
- Validation documentation.
- GitHub commits and pull request.
- Short explanation for final presentation.
