# Contributing to VeriCode

## 1. Purpose

This document defines the collaboration standards for all four VeriCode team members.

## 2. Team Members

| Member | Assigned Module |
|---|---|
| Ismail | MPI and Integration |
| Ramsha | Python Preprocessing |
| Sara | Similarity Algorithm and OpenMP |
| Khadijah | Dashboard and Validation |

## 3. Branch Naming

Each member should use their assigned development branch:

```text
feature/mpi-engine
feature/preprocessing
feature/scoring-openmp
feature/streamlit-dashboard
```

## 4. Development Workflow

Every member must:

1. Clone the repository.
2. Switch to their assigned branch.
3. Work on their assigned module.
4. Test their changes.
5. Commit their work.
6. Push changes to GitHub.
7. Open a pull request.
8. Explain what was implemented.
9. Request review before merging.

## 5. Commit Message Format

Use clear and descriptive commit messages.

Examples:

```text
Add preprocessing module
Implement Jaccard similarity
Add MPI task distribution
Create Streamlit dashboard
Fix token normalization
Add automated tests
```

## 6. Coding Standards

- Use meaningful variable names.
- Write reusable functions.
- Add comments where necessary.
- Handle errors properly.
- Avoid unnecessary duplicate code.
- Keep module interfaces documented.
- Test before committing.

## 7. File Management

- Source code belongs in the appropriate module folder.
- Tests belong in tests/.
- Project documentation belongs in docs/.
- Input samples belong in input/.
- Generated reports belong in results/.

## 8. Integration Rules

- Do not change shared interfaces without informing the team.
- All execution modes must use the same similarity formula.
- Do not merge untested code.
- Keep the main branch stable.
- Resolve merge conflicts carefully.

## 9. Progress Reporting

Each member should report:

- Work completed.
- Files created or modified.
- Tests performed.
- Problems encountered.
- Next planned task.

## 10. Final Rule

All team members are responsible for maintaining code quality, documenting their work and contributing to successful project integration.
