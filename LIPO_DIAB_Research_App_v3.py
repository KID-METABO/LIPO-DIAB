import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="LIPO-DIAB | Research Dashboard", page_icon="🧬", layout="wide", initial_sidebar_state="expanded")

# -----------------------------------------------------------------------------
# LIPO-DIAB | Lp(a) and Type 2 Diabetes Research Prototype
# VERIFIED REPLACEMENT BUILD — Python AST syntax check passed; 74 embedded records.
# The 74 anonymized records below are embedded in this source file.
# Keep the repository PRIVATE unless institutional ethics approval explicitly
# permits public release of these patient-level health data.
# -----------------------------------------------------------------------------
PATIENTS = [{'case_id': 'Pt 1',
  'sex': 'F',
  'age': 51,
  'lpa_mg_dl': 97.7,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Pt 2',
  'sex': 'F',
  'age': 63,
  'lpa_mg_dl': 94.3,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 3',
  'sex': 'M',
  'age': 61,
  'lpa_mg_dl': 93.0,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': True,
  'cad': True,
  'stroke_tia': True,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4b'},
 {'case_id': 'Pt 5',
  'sex': 'F',
  'age': 77,
  'lpa_mg_dl': 79.1,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Pt 10',
  'sex': 'M',
  'age': 76,
  'lpa_mg_dl': 66.7,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 11',
  'sex': 'M',
  'age': 68,
  'lpa_mg_dl': 66.5,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '4a'},
 {'case_id': 'Pt 14',
  'sex': 'F',
  'age': 64,
  'lpa_mg_dl': 64.2,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': True,
  'cad': True,
  'stroke_tia': True,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4b'},
 {'case_id': 'Pt 16',
  'sex': 'M',
  'age': 67,
  'lpa_mg_dl': 62.5,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 18',
  'sex': 'F',
  'age': 84,
  'lpa_mg_dl': 57.3,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': True,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4b'},
 {'case_id': 'Pt 20',
  'sex': 'F',
  'age': 74,
  'lpa_mg_dl': 53.0,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': True,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Pt 21',
  'sex': 'M',
  'age': 51,
  'lpa_mg_dl': 52.2,
  'hypertension': False,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '0–1'},
 {'case_id': 'Pt 23',
  'sex': 'F',
  'age': 79,
  'lpa_mg_dl': 46.3,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 24',
  'sex': 'F',
  'age': 61,
  'lpa_mg_dl': 45.3,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 25',
  'sex': 'F',
  'age': 51,
  'lpa_mg_dl': 45.0,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': True,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Pt 26',
  'sex': 'M',
  'age': 56,
  'lpa_mg_dl': 44.6,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 28',
  'sex': 'F',
  'age': 64,
  'lpa_mg_dl': 39.5,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 29',
  'sex': 'F',
  'age': 47,
  'lpa_mg_dl': 39.0,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '3'},
 {'case_id': 'Pt 30',
  'sex': 'F',
  'age': 66,
  'lpa_mg_dl': 38.9,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': True,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Pt 31',
  'sex': 'M',
  'age': 75,
  'lpa_mg_dl': 34.9,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 32',
  'sex': 'F',
  'age': 67,
  'lpa_mg_dl': 33.7,
  'hypertension': True,
  't2d': True,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Pt 33',
  'sex': 'F',
  'age': 76,
  'lpa_mg_dl': 33.1,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': True,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Pt 34',
  'sex': 'M',
  'age': 70,
  'lpa_mg_dl': 32.4,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 1',
  'sex': 'M',
  'age': 58,
  'lpa_mg_dl': 28.6,
  'hypertension': False,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '0–1'},
 {'case_id': 'Ctrl 2',
  'sex': 'M',
  'age': 45,
  'lpa_mg_dl': 26.7,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 3',
  'sex': 'M',
  'age': 64,
  'lpa_mg_dl': 25.4,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 4',
  'sex': 'F',
  'age': 54,
  'lpa_mg_dl': 25.3,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 5',
  'sex': 'F',
  'age': 71,
  'lpa_mg_dl': 24.5,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 6',
  'sex': 'M',
  'age': 78,
  'lpa_mg_dl': 24.4,
  'hypertension': False,
  't2d': True,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 7',
  'sex': 'M',
  'age': 63,
  'lpa_mg_dl': 22.4,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': True,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 8',
  'sex': 'F',
  'age': 73,
  'lpa_mg_dl': 21.6,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 9',
  'sex': 'F',
  'age': 69,
  'lpa_mg_dl': 20.8,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 10',
  'sex': 'M',
  'age': 69,
  'lpa_mg_dl': 20.5,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': True,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 11',
  'sex': 'M',
  'age': 42,
  'lpa_mg_dl': 20.2,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 12',
  'sex': 'M',
  'age': 67,
  'lpa_mg_dl': 19.4,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 13',
  'sex': 'M',
  'age': 62,
  'lpa_mg_dl': 19.2,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 14',
  'sex': 'F',
  'age': 65,
  'lpa_mg_dl': 18.9,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 15',
  'sex': 'F',
  'age': 47,
  'lpa_mg_dl': 18.5,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 16',
  'sex': 'M',
  'age': 45,
  'lpa_mg_dl': 18.0,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': True,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 17',
  'sex': 'F',
  'age': 67,
  'lpa_mg_dl': 17.7,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 18',
  'sex': 'M',
  'age': 45,
  'lpa_mg_dl': 17.6,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': True,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 19',
  'sex': 'M',
  'age': 69,
  'lpa_mg_dl': 17.3,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 20',
  'sex': 'M',
  'age': 54,
  'lpa_mg_dl': 15.3,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 21',
  'sex': 'M',
  'age': 55,
  'lpa_mg_dl': 15.0,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 22',
  'sex': 'F',
  'age': 72,
  'lpa_mg_dl': 14.3,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': True,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 23',
  'sex': 'M',
  'age': 54,
  'lpa_mg_dl': 13.9,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 24',
  'sex': 'F',
  'age': 74,
  'lpa_mg_dl': 13.8,
  'hypertension': False,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '0–1'},
 {'case_id': 'Ctrl 25',
  'sex': 'M',
  'age': 54,
  'lpa_mg_dl': 12.7,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': True,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 26',
  'sex': 'F',
  'age': 60,
  'lpa_mg_dl': 12.3,
  'hypertension': False,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '0–1'},
 {'case_id': 'Ctrl 27',
  'sex': 'F',
  'age': 58,
  'lpa_mg_dl': 11.4,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 28',
  'sex': 'M',
  'age': 53,
  'lpa_mg_dl': 10.8,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 29',
  'sex': 'F',
  'age': 55,
  'lpa_mg_dl': 10.1,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 30',
  'sex': 'F',
  'age': 41,
  'lpa_mg_dl': 10.0,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 31',
  'sex': 'F',
  'age': 55,
  'lpa_mg_dl': 9.9,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 32',
  'sex': 'F',
  'age': 48,
  'lpa_mg_dl': 9.8,
  'hypertension': False,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '0–1'},
 {'case_id': 'Ctrl 33',
  'sex': 'F',
  'age': 47,
  'lpa_mg_dl': 9.2,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 34',
  'sex': 'F',
  'age': 55,
  'lpa_mg_dl': 8.1,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 35',
  'sex': 'F',
  'age': 64,
  'lpa_mg_dl': 8.0,
  'hypertension': False,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '0–1'},
 {'case_id': 'Ctrl 36',
  'sex': 'M',
  'age': 70,
  'lpa_mg_dl': 7.2,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 37',
  'sex': 'M',
  'age': 57,
  'lpa_mg_dl': 6.8,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 38',
  'sex': 'F',
  'age': 50,
  'lpa_mg_dl': 6.7,
  'hypertension': True,
  't2d': True,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': True,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 39',
  'sex': 'F',
  'age': 71,
  'lpa_mg_dl': 6.7,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 40',
  'sex': 'M',
  'age': 70,
  'lpa_mg_dl': 6.4,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 41',
  'sex': 'F',
  'age': 41,
  'lpa_mg_dl': 6.2,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 42',
  'sex': 'F',
  'age': 51,
  'lpa_mg_dl': 5.4,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 43',
  'sex': 'M',
  'age': 48,
  'lpa_mg_dl': 5.1,
  'hypertension': False,
  't2d': True,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 44',
  'sex': 'M',
  'age': 77,
  'lpa_mg_dl': 5.0,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 45',
  'sex': 'F',
  'age': 49,
  'lpa_mg_dl': 4.5,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 46',
  'sex': 'F',
  'age': 68,
  'lpa_mg_dl': 3.7,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': True,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4b'},
 {'case_id': 'Ctrl 47',
  'sex': 'M',
  'age': 74,
  'lpa_mg_dl': 3.5,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 48',
  'sex': 'F',
  'age': 53,
  'lpa_mg_dl': 3.2,
  'hypertension': True,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 49',
  'sex': 'M',
  'age': 85,
  'lpa_mg_dl': 3.2,
  'hypertension': False,
  't2d': False,
  'ckd': False,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'},
 {'case_id': 'Ctrl 50',
  'sex': 'M',
  'age': 74,
  'lpa_mg_dl': 3.0,
  'hypertension': False,
  't2d': True,
  'ckd': True,
  'ckd_45': True,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '3'},
 {'case_id': 'Ctrl 51',
  'sex': 'F',
  'age': 66,
  'lpa_mg_dl': 1.6,
  'hypertension': False,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': False,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': True,
  'source_ckm_stage': '2'},
 {'case_id': 'Ctrl 52',
  'sex': 'F',
  'age': 69,
  'lpa_mg_dl': 1.4,
  'hypertension': True,
  't2d': False,
  'ckd': True,
  'ckd_45': False,
  'cad': True,
  'stroke_tia': False,
  'heart_failure': False,
  'cancer': False,
  'source_ckm_stage': '4a'}]

# Visual theme

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:linear-gradient(135deg,#f3f7fb 0%,#f8fafc 55%,#edf5f7 100%);}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#10283f 0%,#174b63 100%);}
[data-testid="stSidebar"] * {color:#f2f7fb !important;}
.hero {background:linear-gradient(118deg,#102c46 0%,#17617a 62%,#1b8a89 100%);padding:34px 36px;border-radius:22px;color:white;margin-bottom:22px;box-shadow:0 14px 34px rgba(16,44,70,.16);}
.hero h1 {font-family:Manrope,sans-serif;font-size:2.45rem;font-weight:800;margin:0;color:white;letter-spacing:-1px;}
.hero p {color:#d8eaf2;margin:10px 0 0 0;font-size:1.04rem;max-width:850px;line-height:1.6;}
.eyebrow {font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#bde8e7;margin-bottom:10px;}
.kpi {background:white;border:1px solid #e4ebf2;border-radius:17px;padding:18px 20px;box-shadow:0 5px 18px rgba(20,52,80,.05);min-height:118px;}
.kpi-label {font-size:.76rem;color:#718096;font-weight:700;text-transform:uppercase;letter-spacing:.06em;}
.kpi-value {font-family:Manrope,sans-serif;font-size:2.05rem;font-weight:800;color:#143b55;margin-top:5px;}
.kpi-sub {font-size:.78rem;color:#8493a3;margin-top:2px;}
.panel {background:white;border:1px solid #e4ebf2;border-radius:17px;padding:21px 23px;margin-bottom:15px;}
.section-title {font-family:Manrope,sans-serif;color:#153b55;font-weight:800;font-size:1.25rem;margin:12px 0;}
.small-note {font-size:.84rem;color:#64748b;line-height:1.55;}
.pill {display:inline-block;padding:5px 10px;border-radius:999px;background:#e6f5f3;color:#176b68;font-size:.74rem;font-weight:700;}
.step {background:#f4f8fb;border:1px solid #e4edf3;border-radius:13px;padding:14px;height:100%;}
.step b {color:#173d59;}
div.stButton>button {border-radius:10px;font-weight:700;}
[data-testid="stMetric"] {background:white;padding:12px 15px;border:1px solid #e5edf3;border-radius:13px;}
</style>
""", unsafe_allow_html=True)

def lpa_group(v):
    if pd.isna(v): return "Missing"
    if v < 30: return "Lower (<30 mg/dL)"
    if v <= 50: return "Intermediate (30–50 mg/dL)"
    return "Elevated (>50 mg/dL)"

def to_df():
    base = pd.DataFrame(PATIENTS)
    base["record_type"] = "Original dataset"
    extra = st.session_state.get("new_cases", [])
    if extra:
        new = pd.DataFrame(extra)
        new["record_type"] = "New demonstration entry"
        base = pd.concat([base, new], ignore_index=True)
    base["lpa_group"] = base["lpa_mg_dl"].apply(lpa_group)
    base["cvd_complication"] = base[["cad", "stroke_tia", "heart_failure"]].fillna(False).any(axis=1)
    base["any_cvs_count"] = base[["cad", "stroke_tia", "heart_failure"]].fillna(False).sum(axis=1)
    return base

def classify_lpa(value):
    if value < 30:
        return ("Lower category", "Below 30 mg/dL. This is the lower category used in this study; it does not mean zero cardiovascular risk.")
    if value <= 50:
        return ("Intermediate / grey zone", "30–50 mg/dL inclusive. Interpret with the complete clinical profile and local laboratory guidance.")
    return ("Elevated category", "Above 50 mg/dL. This is a recognized risk-enhancing Lp(a) range; it is not a stand-alone prediction of an event.")

def ld_cvf_algorithm(lpa, diabetes, established_cvd):
    """Exploratory rule-based marker-priority framework; not a validated prognostic score."""
    if established_cvd:
        return ("Established CVS disease present", "Secondary-prevention context",
                ["A prior CAD, stroke/TIA or heart-failure diagnosis is already reported.",
                 "Do not use this tool to predict a first event; review secondary-prevention care with the treating clinician."])
    if diabetes and lpa > 50:
        return ("Priority flag: dual markers", "T2D + Lp(a) >50 mg/dL",
                ["Both type 2 diabetes and elevated Lp(a) are present.",
                 "Prioritize comprehensive clinician-led cardiovascular risk review.",
                 "Review blood pressure, lipid profile, kidney function, smoking status and family history."])
    if diabetes and 30 <= lpa <= 50:
        return ("Priority flag: intermediate Lp(a) with T2D", "T2D + intermediate Lp(a)",
                ["Diabetes is present with Lp(a) in the intermediate range.",
                 "Consider the Lp(a) result as additional context during clinician-led assessment."])
    if diabetes or lpa > 50:
        reason = "Type 2 diabetes present" if diabetes else "Lp(a) >50 mg/dL"
        return ("Priority flag: one major marker", reason,
                ["At least one of the two study markers is present.",
                 "Review the complete cardiovascular risk profile; do not infer an individual event probability."])
    if 30 <= lpa <= 50:
        return ("Context flag: intermediate Lp(a)", "Intermediate Lp(a), no T2D selected",
                ["Lp(a) is in the study's intermediate range.",
                 "Interpret alongside age, blood pressure, lipids, kidney function, smoking and family history."])
    return ("No dual-marker flag identified", "Lp(a) <30 mg/dL and no T2D selected",
            ["Neither of the two selected study markers is present.",
             "This does not establish low overall cardiovascular risk or exclude other risk factors."])

if "new_cases" not in st.session_state: st.session_state.new_cases = []
if "next_case_number" not in st.session_state: st.session_state.next_case_number = 75

with st.sidebar:
    st.markdown("# 🧬 LIPO-DIAB")
    st.caption("Lipoprotein(a) × Type 2 Diabetes")
    st.markdown("---")
    page = st.radio("NAVIGATION", [
        "Overview", "Research Dataset", "Calculations & Algorithm",
        "Register New Case", "About & Methods"
    ], label_visibility="collapsed")
    st.markdown("---")
    st.caption("RETROSPECTIVE PILOT STUDY")
    st.caption("74 embedded source records")
    st.caption("Research prototype")

df = to_df()
original = df[df.record_type == "Original dataset"].copy()
t2d_n = int(original.t2d.sum())
non_t2d_n = int((~original.t2d).sum())
lpa_median_t2d = original.loc[original.t2d, "lpa_mg_dl"].median()
lpa_median_non = original.loc[~original.t2d, "lpa_mg_dl"].median()

if page == "Overview":
    st.markdown(
        '<div class="hero"><div class="eyebrow">RETROSPECTIVE CLINICAL RESEARCH · DIGITAL ANALYSIS</div>'
        '<h1>LIPO-DIAB</h1><p><b>Lipoprotein(a) and Type 2 Diabetes:</b> exploring how an inherited atherogenic lipoprotein marker and diabetes coexist with recorded cardiovascular complications in a hospital cohort.</p></div>',
        unsafe_allow_html=True
    )
    k1,k2,k3,k4=st.columns(4)
    metrics=[
        (k1,"Clinical records",f"{len(original)}","Complete Lp(a) + clinical records"),
        (k2,"Type 2 diabetes",f"{t2d_n}",f"{t2d_n/len(original)*100:.1f}% of analysed cohort"),
        (k3,"Median Lp(a), T2D",f"{lpa_median_t2d:.1f}","mg/dL"),
        (k4,"Recorded CVS history",f"{int(original.cvd_complication.sum())}","CAD, stroke/TIA or heart failure")
    ]
    for col,label,value,sub in metrics:
        with col:
            st.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>',unsafe_allow_html=True)

    st.markdown('<div class="section-title">Research at a glance</div>',unsafe_allow_html=True)
    left,right=st.columns([1.08,1])
    with left:
        st.markdown("""
        <div class="panel">
        <span class="pill">THE RESEARCH QUESTION</span>
        <h3 style="color:#153b55;margin:12px 0 8px">Does Lp(a) add a useful risk signal in type 2 diabetes?</h3>
        We examine the distribution of Lp(a) in patients with and without T2D and explore whether higher Lp(a) categories accompany a greater burden of recorded cardiovascular disease in this hospital cohort.
        <hr style="border:0;border-top:1px solid #e8eef3;margin:16px 0">
        <b style="color:#153b55">Our research contribution</b><br>
        A transparent, Lp(a)–diabetes cardiovascular marker-stratification algorithm, paired with cohort comparisons and an interactive clinical calculation module.
        </div>
        """,unsafe_allow_html=True)
        st.markdown("""
        <div class="panel">
        <b style="color:#153b55">The workflow</b>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px">
          <div class="step"><b>01 · Measure</b><br><span class="small-note">Record Lp(a), units and diabetes status.</span></div>
          <div class="step"><b>02 · Interpret</b><br><span class="small-note">Classify Lp(a) and review glycemic data.</span></div>
          <div class="step"><b>03 · Stratify</b><br><span class="small-note">Apply the proposed dual-marker algorithm.</span></div>
          <div class="step"><b>04 · Compare</b><br><span class="small-note">Explore observed cohort complication patterns.</span></div>
        </div>
        </div>
        """,unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><b style="color:#153b55">Lp(a) distribution by diabetes status</b><div class="small-note">Individual observations and group medians; values are in mg/dL.</div></div>',unsafe_allow_html=True)
        chart=original.assign(Diabetes=original.t2d.map({True:"With T2D",False:"Without T2D"}))
        fig=px.violin(chart,x="Diabetes",y="lpa_mg_dl",box=True,points="all",color="Diabetes",
                      color_discrete_map={"With T2D":"#18a6a1","Without T2D":"#547da4"},
                      labels={"lpa_mg_dl":"Lp(a), mg/dL"},height=330)
        fig.update_layout(showlegend=False,plot_bgcolor="white",paper_bgcolor="white",margin=dict(l=12,r=12,t=12,b=12),font=dict(color="#29465c"))
        st.plotly_chart(fig,use_container_width=True)
        st.markdown(f'<div class="panel"><b style="color:#153b55">Cohort snapshot</b><br><span class="small-note">T2D group median: <b>{lpa_median_t2d:.1f} mg/dL</b> · No-T2D group median: <b>{lpa_median_non:.1f} mg/dL</b><br>These are descriptive sample statistics, not adjusted estimates.</span></div>',unsafe_allow_html=True)

    st.markdown('<div class="section-title">What makes this work more than a dataset display?</div>',unsafe_allow_html=True)
    a,b,c=st.columns(3)
    for col,title,body in [
        (a,"Clinical interpretation","Explains what an Lp(a) result means, what thresholds were applied and what the calculation cannot tell us."),
        (b,"Proposed algorithm","Combines T2D status and Lp(a) category into transparent marker-priority flags for clinician review."),
        (c,"Evidence comparison","Shows how recorded CAD, stroke/TIA and heart failure vary across diabetes and Lp(a) subgroups.")
    ]:
        with col:
            st.markdown(f'<div class="panel"><h4 style="color:#153b55;margin:0 0 8px">{title}</h4><span class="small-note">{body}</span></div>',unsafe_allow_html=True)
    st.caption("The algorithm is a research hypothesis and exploratory decision-support concept. It is not a validated future-event prediction model.")

elif page == "Research Dataset":
    st.markdown('<div class="hero"><div class="eyebrow">SOURCE COHORT</div><h1>Research Dataset</h1><p>Explore the 74 embedded anonymized clinical records and inspect the variables used in the analysis.</p></div>',unsafe_allow_html=True)
    f1,f2=st.columns(2)
    diabetes_filter=f1.selectbox("Diabetes subgroup",["All patients","With T2D","Without T2D"])
    lpa_filter=f2.selectbox("Lp(a) category",["All categories"]+list(original.lpa_group.unique()))
    view=original.copy()
    if diabetes_filter=="With T2D": view=view[view.t2d]
    elif diabetes_filter=="Without T2D": view=view[~view.t2d]
    if lpa_filter!="All categories": view=view[view.lpa_group==lpa_filter]
    st.caption(f"Showing {len(view)} of {len(original)} original records")
    show_cols=["case_id","sex","age","lpa_mg_dl","lpa_group","t2d","hypertension","ckd","cad","stroke_tia","heart_failure"]
    st.dataframe(view[show_cols].rename(columns={"case_id":"Case ID","sex":"Sex","age":"Age","lpa_mg_dl":"Lp(a), mg/dL","lpa_group":"Lp(a) category","t2d":"T2D","hypertension":"Hypertension","ckd":"CKD","cad":"CAD","stroke_tia":"Stroke/TIA","heart_failure":"Heart failure"}),use_container_width=True,hide_index=True)
    st.download_button("Download filtered dataset (CSV)",view[show_cols].to_csv(index=False).encode("utf-8"),"lipo_diab_filtered_data.csv","text/csv")
    st.markdown('<div class="section-title">Cohort composition</div>',unsafe_allow_html=True)
    x,y=st.columns(2)
    with x:
        dist=original.groupby("lpa_group",observed=False).size().reset_index(name="Patients")
        fig=px.bar(dist,x="lpa_group",y="Patients",color="lpa_group",title="Patients by Lp(a) category",labels={"lpa_group":"Lp(a) category"},color_discrete_sequence=["#18a6a1","#e6a23c","#547da4"])
        st.plotly_chart(fig,use_container_width=True)
    with y:
        comp=original.assign(Diabetes=original.t2d.map({True:"With T2D",False:"Without T2D"}))
        fig=px.box(comp,x="Diabetes",y="lpa_mg_dl",color="Diabetes",points="all",title="Lp(a) distribution by diabetes status",labels={"lpa_mg_dl":"Lp(a), mg/dL"},color_discrete_sequence=["#18a6a1","#547da4"])
        st.plotly_chart(fig,use_container_width=True)
    st.markdown('<div class="section-title">Recorded cardiovascular diagnoses by Lp(a) group</div>',unsafe_allow_html=True)
    rows=[]
    for grp,g in original.groupby("lpa_group",sort=False):
        for label,col in [("CAD","cad"),("Stroke/TIA","stroke_tia"),("Heart failure","heart_failure")]:
            rows.append({"Lp(a) category":grp,"Diagnosis":label,"n":int(g[col].sum()),"Group n":len(g),"Percentage":100*g[col].mean()})
    plot=pd.DataFrame(rows)
    fig=px.bar(plot,x="Lp(a) category",y="Percentage",color="Diagnosis",barmode="group",text=plot["n"].astype(str)+"/"+plot["Group n"].astype(str),title="Recorded diagnoses within each Lp(a) category",labels={"Percentage":"Patients with diagnosis (%)"},color_discrete_sequence=["#176b78","#e0a14a","#547da4"])
    st.plotly_chart(fig,use_container_width=True)
    st.caption("All graphs describe existing diagnoses in this selected hospitalized cohort; they do not establish causation or forecast future events.")

elif page == "Calculations & Algorithm":
    st.markdown('<div class="hero"><div class="eyebrow">INTERACTIVE CLINICAL MODULE</div><h1>Calculations & Algorithm</h1><p>Enter a patient profile, interpret Lp(a) and glycemic measurements, then see how the proposed LIPO-DIAB dual-marker framework organizes the findings.</p></div>',unsafe_allow_html=True)
    st.markdown("""
    <div class="panel">
    <b style="color:#153b55">How to use this module</b><br>
    1. Enter the laboratory-reported Lp(a) value in the correct unit.<br>
    2. Enter diabetes status and, if available, HbA1c / fasting plasma glucose.<br>
    3. Add known cardiovascular history and review the algorithm output.<br>
    4. Use the cohort analysis tab to compare the patient's marker combination with observed records.
    </div>
    """,unsafe_allow_html=True)
    tab_lpa,tab_glucose,tab_algo,tab_cohort=st.tabs(["① Lp(a) interpretation","② Glycemic assessment","③ LIPO-DIAB algorithm","④ Cohort comparisons"])
    with tab_lpa:
        st.subheader("Lipoprotein(a) classification")
        a,b=st.columns([1,1])
        with a:
            lpa_value=st.number_input("Measured Lp(a)",min_value=0.0,max_value=1000.0,value=25.0,step=0.1,key="calc_lpa")
            lpa_unit=st.radio("Reported unit",["mg/dL","nmol/L"],horizontal=True,key="calc_lpa_unit")
        with b:
            st.markdown("**What this calculation presents**")
            st.write("• A category based on the study's mg/dL thresholds.")
            st.write("• A plain-language interpretation of the result.")
            st.write("• A reminder that Lp(a) is a risk-enhancing marker, not an absolute-risk percentage.")
        if lpa_unit=="mg/dL":
            label,meaning=classify_lpa(lpa_value)
            st.metric("Lp(a) category",label)
            st.info(meaning)
            if lpa_value < 30:
                st.success("Study threshold: <30 mg/dL")
            elif lpa_value <= 50:
                st.warning("Study threshold: 30–50 mg/dL inclusive")
            else:
                st.error("Study threshold: >50 mg/dL")
        else:
            st.warning("The study dataset uses mg/dL. No fixed conversion is applied between mg/dL and nmol/L because conversion depends on apo(a) isoform and assay. Use the laboratory's own reference interpretation; do not classify this value using the mg/dL cut-offs.")
        st.markdown("**Why Lp(a) matters**")
        st.write("Lp(a) is largely genetically determined and is associated with atherosclerotic cardiovascular disease and aortic-valve disease. Lifestyle changes generally have little effect on the Lp(a) concentration itself; overall risk-factor management remains important.")
        st.markdown("**Study cut-offs**")
        st.dataframe(pd.DataFrame([
            {"Category":"Lower","Lp(a) result":"<30 mg/dL","Meaning":"Lower category in this study"},
            {"Category":"Intermediate","Lp(a) result":"30–50 mg/dL","Meaning":"Grey zone; interpret in clinical context"},
            {"Category":"Elevated","Lp(a) result":">50 mg/dL","Meaning":"Risk-enhancing range"}
        ]),hide_index=True,use_container_width=True)
    with tab_glucose:
        st.subheader("Glycemic screening interpretation")
        st.write("These thresholds are commonly used adult screening/diagnostic cut-offs. A diagnosis generally requires confirmation unless unequivocal hyperglycemia is present; clinical context matters.")
        q1,q2,q3=st.columns(3)
        with q1:
            known_t2d=st.selectbox("Known T2D diagnosis",["No","Yes","Unknown"],key="gly_known")
        with q2:
            hba1c=st.number_input("HbA1c (%) — 0 = not available",min_value=0.0,max_value=20.0,value=0.0,step=0.1,key="gly_hba1c")
        with q3:
            fpg=st.number_input("Fasting plasma glucose (mmol/L) — 0 = not available",min_value=0.0,max_value=40.0,value=0.0,step=0.1,key="gly_fpg")
        if known_t2d=="Yes":
            st.success("Known type 2 diabetes is reported. The values below, if entered, can help describe current glycemia but do not replace individualized diabetes monitoring.")
        elif known_t2d=="Unknown":
            st.warning("Diabetes status is unknown. Review clinical history and obtain appropriate testing.")
        else:
            st.info("No established diabetes diagnosis selected. Abnormal screening values require clinical confirmation.")
        results=[]
        if hba1c>0:
            if hba1c>=6.5: results.append(("HbA1c",f"{hba1c:.1f}% — diabetes-range (≥6.5%).", "error"))
            elif hba1c>=5.7: results.append(("HbA1c",f"{hba1c:.1f}% — prediabetes-range (5.7–6.4%).","warning"))
            else: results.append(("HbA1c",f"{hba1c:.1f}% — below the usual prediabetes threshold (<5.7%).","success"))
        if fpg>0:
            if fpg>=7.0: results.append(("Fasting plasma glucose",f"{fpg:.1f} mmol/L — diabetes-range (≥7.0 mmol/L).","error"))
            elif fpg>=5.6: results.append(("Fasting plasma glucose",f"{fpg:.1f} mmol/L — impaired fasting glucose range (5.6–6.9 mmol/L; ADA threshold).","warning"))
            else: results.append(("Fasting plasma glucose",f"{fpg:.1f} mmol/L — below the ADA impaired fasting glucose threshold (<5.6 mmol/L).","success"))
        if results:
            st.markdown("**Calculated interpretation**")
            for name,msg,level in results:
                if level=="error": st.error(f"{name}: {msg}")
                elif level=="warning": st.warning(f"{name}: {msg}")
                else: st.success(f"{name}: {msg}")
        else:
            st.info("Enter HbA1c and/or fasting glucose to display the interpretation.")
        st.markdown("**What these measurements present**")
        st.write("- HbA1c estimates average glycemia over approximately 2–3 months.")
        st.write("- Fasting plasma glucose is a point-in-time fasting measurement.")
        st.write("- Discordant results, anemia, hemoglobin variants, pregnancy and acute illness may affect interpretation; clinical confirmation is required.")
    with tab_algo:
        st.subheader("Proposed LIPO-DIAB cardiovascular marker-stratification algorithm")
        st.markdown("""
        <div class="panel">
        <b style="color:#153b55">Research contribution: LIPO-DIAB Dual-Marker Cardiovascular Flag (LD-CVF)</b><br>
        The proposed framework combines two study variables — type 2 diabetes status and measured Lp(a) category — and checks whether cardiovascular disease is already documented. It produces an explainable marker-priority flag, not a calibrated probability of a future event.
        </div>
        """,unsafe_allow_html=True)
        z1,z2,z3=st.columns(3)
        with z1:
            alg_lpa=st.number_input("Lp(a) (mg/dL)",min_value=0.0,max_value=1000.0,value=25.0,step=0.1,key="alg_lpa")
        with z2:
            alg_t2d=st.selectbox("Type 2 diabetes",["No","Yes"],key="alg_t2d")
        with z3:
            alg_cvd=st.selectbox("Known CAD / stroke / HF",["No","Yes"],key="alg_cvd")
        if st.button("Run LIPO-DIAB algorithm",type="primary",key="run_ldcvf"):
            title,reason,actions=ld_cvf_algorithm(alg_lpa,alg_t2d=="Yes",alg_cvd=="Yes")
            st.markdown(f"### {title}")
            st.markdown(f"**Rule triggered:** {reason}")
            for action in actions: st.write("• "+action)
            st.markdown("**Algorithm logic**")
            st.code("""IF established CAD / stroke-TIA / HF:
    -> Existing CVS disease: secondary-prevention context
ELSE IF T2D = YES AND Lp(a) > 50 mg/dL:
    -> Dual-marker priority flag
ELSE IF T2D = YES OR Lp(a) > 50 mg/dL:
    -> One-major-marker priority flag
ELSE IF Lp(a) = 30–50 mg/dL:
    -> Intermediate Lp(a) context flag
ELSE:
    -> No dual-marker flag identified""",language="text")
            st.caption("This is a transparent, investigator-proposed rule set. It has not been trained, calibrated, externally validated or prospectively tested. It must not be called a validated prediction score.")
        st.markdown("**What the algorithm presents**")
        st.write("- Which rule was triggered and why.")
        st.write("- Whether the patient has one or both of the study's selected markers.")
        st.write("- Whether established cardiovascular disease is already reported.")
        st.write("- Clinical domains that should be reviewed; it does not prescribe treatment.")
        st.warning("Important: because the study is cross-sectional and contains only 19 T2D cases, this prototype cannot predict an individual's future CVS complications. Its research contribution is a testable stratification hypothesis that requires validation in a larger longitudinal cohort.")
    with tab_cohort:
        st.subheader("Observed cohort comparisons")
        st.write("These charts compare existing records. They are not individual future-event predictions.")
        group=original.assign(Diabetes=original.t2d.map({True:"With T2D",False:"Without T2D"}))
        fig=px.box(group,x="Diabetes",y="lpa_mg_dl",points="all",color="Diabetes",title="Lp(a) by diabetes status",labels={"lpa_mg_dl":"Lp(a), mg/dL"},color_discrete_sequence=["#18a6a1","#547da4"])
        st.plotly_chart(fig,use_container_width=True)
        lpa_by_dm=group.groupby("Diabetes").agg(n=("case_id","count"),median_lpa=("lpa_mg_dl","median"),mean_lpa=("lpa_mg_dl","mean")).reset_index()
        st.dataframe(lpa_by_dm.round(2),hide_index=True,use_container_width=True)
        st.markdown("**Recorded CVS complications by diabetes status**")
        comp_rows=[]
        for dm,g in original.groupby("t2d"):
            for label,col in [("CAD","cad"),("Stroke/TIA","stroke_tia"),("Heart failure","heart_failure"),("Any of these","cvd_complication")]:
                comp_rows.append({"Diabetes status":"With T2D" if dm else "Without T2D","Outcome":label,"Cases":int(g[col].sum()),"Group size":len(g),"Percent":100*g[col].mean()})
        comp_df=pd.DataFrame(comp_rows)
        fig=px.bar(comp_df,x="Outcome",y="Percent",color="Diabetes status",barmode="group",text=comp_df["Cases"].astype(str)+"/"+comp_df["Group size"].astype(str),title="Recorded complication prevalence by diabetes status",labels={"Percent":"Records with diagnosis (%)"},color_discrete_sequence=["#18a6a1","#547da4"])
        st.plotly_chart(fig,use_container_width=True)
        st.markdown("**Observed complication frequency by combined Lp(a) and diabetes groups**")
        combined=original.copy()
        combined["Combined group"]=combined.apply(lambda r: ("T2D" if r.t2d else "No T2D")+" · "+("<30" if r.lpa_mg_dl<30 else "30–50" if r.lpa_mg_dl<=50 else ">50")+" mg/dL",axis=1)
        summary=combined.groupby("Combined group").agg(n=("case_id","count"),any_cvs=("cvd_complication","sum"),percent=("cvd_complication","mean")).reset_index()
        summary["percent"]=summary["percent"]*100
        summary["Observed with ≥1 recorded CVS diagnosis"]="—"
        summary.loc[summary.n>=5,"Observed with ≥1 recorded CVS diagnosis"]=summary.loc[summary.n>=5,"percent"].map(lambda x:f"{x:.1f}%")
        st.dataframe(summary[["Combined group","n","any_cvs","Observed with ≥1 recorded CVS diagnosis"]].rename(columns={"n":"Group n","any_cvs":"With recorded CVS history"}),hide_index=True,use_container_width=True)
        st.caption("Percentages are displayed only for combined groups with at least five records. Small cells are suppressed to reduce unstable interpretation; these are sample proportions, not predicted probabilities.")

elif page == "Register New Case":
    st.markdown('<div class="hero"><div class="eyebrow">DATA ENTRY</div><h1>Register New Case</h1><p>Add an anonymized research record. New entries begin at CASE-075.</p></div>',unsafe_allow_html=True)
    case_id=f"CASE-{st.session_state.next_case_number:03d}"
    st.markdown(f"### Next case number: `{case_id}`")
    with st.form("new_case_form"):
        a,b,c=st.columns(3)
        sex=a.selectbox("Sex",["F","M","Other / not recorded"])
        age=b.number_input("Age",min_value=18,max_value=110,value=50)
        lpa=c.number_input("Lp(a), mg/dL",min_value=0.0,max_value=1000.0,value=20.0,step=0.1)
        st.markdown("**Clinical history**")
        d1,d2,d3,d4=st.columns(4)
        t2d=d1.checkbox("Type 2 diabetes")
        htn=d2.checkbox("Hypertension")
        ckd=d3.checkbox("CKD")
        cad=d4.checkbox("Coronary artery disease")
        e1,e2,e3,e4=st.columns(4)
        stroke=e1.checkbox("Stroke / TIA")
        hf=e2.checkbox("Heart failure")
        ckd45=e3.checkbox("CKD stage 4–5")
        cancer=e4.checkbox("Cancer")
        submitted=st.form_submit_button("Save case in this session",type="primary")
    if submitted:
        st.session_state.new_cases.append({"case_id":case_id,"sex":sex,"age":int(age),"lpa_mg_dl":float(lpa),"hypertension":htn,"t2d":t2d,"ckd":ckd,"ckd_45":ckd45,"cad":cad,"stroke_tia":stroke,"heart_failure":hf,"cancer":cancer,"source_ckm_stage":"Not assigned"})
        st.session_state.next_case_number+=1
        st.success(f"{case_id} added to the current session.")
        st.info("New entries are held in the current Streamlit session. Download the JSON backup and merge approved records into the embedded PATIENTS list in app.py before redeployment.")
    if st.session_state.new_cases:
        newdf=pd.DataFrame(st.session_state.new_cases)
        st.dataframe(newdf,use_container_width=True,hide_index=True)
        st.download_button("Download new cases backup (JSON)",newdf.to_json(orient="records",indent=2).encode("utf-8"),"lipo_diab_new_cases_backup.json","application/json")

elif page == "About & Methods":
    st.markdown('<div class="hero"><div class="eyebrow">STUDY DESIGN & PROTOCOL</div><h1>About the Research</h1><p>Study rationale, methods, proposed algorithm and limitations.</p></div>',unsafe_allow_html=True)
    st.markdown("""
### Research title
**Lipoprotein(a) in Patients with Type 2 Diabetes Mellitus: A Retrospective Study of Its Levels and Association with Cardiovascular Comorbidities**

### Research question
How are Lp(a) concentrations distributed in patients with and without T2D, and how do recorded cardiovascular complications differ across Lp(a) categories in this hospitalized cohort?

### Aim
To describe Lp(a) levels in the cohort, compare patients with and without T2D, and explore the relationship between Lp(a) categories, diabetes and recorded cardiovascular complications.

### Research contribution
The investigator-proposed **LIPO-DIAB Dual-Marker Cardiovascular Flag (LD-CVF)** is an explainable rule-based framework combining T2D status and Lp(a) categories. It creates a transparent marker-priority output and connects it to descriptive subgroup comparisons in the dataset. The algorithm is a hypothesis-generating prototype, not a validated prognostic model.

### Dataset and variables
- 74 patients have both a recorded Lp(a) measurement and clinical information.
- 19 patients have recorded type 2 diabetes; the remaining 55 do not.
- The sample is a hospitalized cardiology, nephrology and neurology cohort, not a population-screening or diabetes-centre cohort.
- Variables embedded: age, sex, Lp(a), hypertension, T2D, CKD, advanced CKD, CAD, stroke/TIA, heart failure and cancer.

### Methods
Retrospective cross-sectional analysis. Lp(a) is categorized as <30 mg/dL, 30–50 mg/dL and >50 mg/dL using the thresholds specified in the source study. We use descriptive statistics, medians, proportions and exploratory comparisons. The algorithm applies prespecified transparent rules; it does not fit machine-learning coefficients to this small sample.

### Why the algorithm is not called a validated prediction model
A cross-sectional dataset records existing diagnoses at one point in time. It does not establish when complications developed relative to Lp(a) measurement or diabetes. The diabetic subgroup (n=19) is too small to develop and validate a reliable future-event prediction model. No individual probability, sensitivity, specificity, AUC or calibration claim is made.

### Limitations
- Small sample, particularly the 19-person T2D subgroup.
- Hospital-based selection limits generalizability.
- Cross-sectional design cannot establish causality or predict incident events.
- HbA1c, BMI, waist circumference, smoking, lipid values and kidney measurements are not consistently available.
- Potential confounding, including age and comorbidity burden, cannot be robustly adjusted in this dataset.

### Data protection
The source records are coded, but remain patient-level health data. Keep the repository private and obtain institutional authorization and ethics approval before public release or external sharing.
""")

st.markdown("---")
st.caption("LIPO-DIAB · Research and teaching prototype · Not intended for diagnosis, treatment selection or individual future-event prediction.")
