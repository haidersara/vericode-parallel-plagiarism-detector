"""Standalone manual UI test; never imported by the actual dashboard."""
import streamlit as st
from app.components.report_export import display_reports

st.set_page_config(page_title='VeriCode Report Test', layout='wide')
st.title('VeriCode — CSV Export Test')
st.warning('Synthetic test results only. Not actual plagiarism detection results.')
submissions = [
    {'submission_id': f'S00{i}', 'filename': f'student{i}.cpp'}
    for i in range(1, 4)
]
results = [
    {'submission_a': 'S001', 'submission_b': 'S002', 'similarity': 90.0,
     'intersection_count': 45, 'union_count': 50},
    {'submission_a': 'S001', 'submission_b': 'S003', 'similarity': 60.0,
     'intersection_count': 30, 'union_count': 50},
    {'submission_a': 'S002', 'submission_b': 'S003', 'similarity': 30.0,
     'intersection_count': 15, 'union_count': 50},
]
display_reports(submissions, results)
