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
.stApp {background:linear-gradient(135deg,#f4f8fc 0%,#f7f9fc 55%,#eef5f8 100%);}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#10283f 0%,#173d59 100%);}
[data-testid="stSidebar"] * {color:#f2f7fb !important;}
.hero {background:linear-gradient(115deg,#102c46 0%,#17617a 100%);padding:28px 32px;border-radius:20px;color:white;margin-bottom:20px;box-shadow:0 12px 30px rgba(16,44,70,.14);}
.hero h1 {font-family:Manrope,sans-serif;font-size:2.25rem;font-weight:800;margin:0;color:white;letter-spacing:-1px;}
.hero p {color:#d8eaf2;margin:8px 0 0 0;font-size:1rem;}
.kpi {background:white;border:1px solid #e4ebf2;border-radius:16px;padding:17px 19px;box-shadow:0 4px 14px rgba(20,52,80,.045);min-height:112px;}
.kpi-label {font-size:.78rem;color:#718096;font-weight:600;text-transform:uppercase;letter-spacing:.06em;}
.kpi-value {font-family:Manrope,sans-serif;font-size:2rem;font-weight:800;color:#143b55;margin-top:4px;}
.kpi-sub {font-size:.78rem;color:#8493a3;margin-top:1px;}
.panel {background:white;border:1px solid #e4ebf2;border-radius:16px;padding:20px 22px;margin-bottom:14px;}
.section-title {font-family:Manrope,sans-serif;color:#153b55;font-weight:800;font-size:1.22rem;margin:8px 0 12px;}
.small-note {font-size:.82rem;color:#64748b;}
div.stButton>button {border-radius:10px;font-weight:700;}
[data-testid="stMetric"] {background:white;padding:12px 15px;border:1px solid #e5edf3;border-radius:13px;}
</style>
""", unsafe_allow_html=True)

# Lp(a) bands are used as descriptive categories; do not convert mg/dL to nmol/L.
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
    return base

if "new_cases" not in st.session_state: st.session_state.new_cases = []
if "next_case_number" not in st.session_state: st.session_state.next_case_number = 75

with st.sidebar:
    st.markdown("# 🧬 LIPO-DIAB")
    st.caption("Lipoprotein(a) × Type 2 Diabetes")
    st.markdown("---")
    page = st.radio("NAVIGATION", ["Overview", "Research Dataset", "Diabetes Assessment", "CVS Complications", "Lp(a) Calculator", "Register New Case", "About & Methods"], label_visibility="collapsed")
    st.markdown("---")
    st.caption("RETROSPECTIVE PILOT PROJECT")
    st.caption("74 embedded anonymized records")
    st.caption("Educational research prototype")

df = to_df()
original = df[df.record_type == "Original dataset"].copy()

if page == "Overview":
    st.markdown('<div class="hero"><h1>LIPO-DIAB</h1><p>Exploring Lipoprotein(a) in Type 2 Diabetes and its relationship with cardiovascular complications.</p></div>', unsafe_allow_html=True)
    t2d_n = int(original.t2d.sum())
    c1,c2,c3,c4 = st.columns(4)
    for col,label,value,sub in [
        (c1,"Clinical records",f"{len(original)}","Anonymized source cases"),
        (c2,"Type 2 diabetes",f"{t2d_n}",f"{t2d_n/len(original)*100:.1f}% of cohort"),
        (c3,"Lp(a) >30 mg/dL",f"{int((original.lpa_mg_dl>30).sum())}","Intermediate + elevated"),
        (c4,"CVS history",f"{int(original.cvd_complication.sum())}","CAD, stroke/TIA or HF")]:
        with col: st.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>',unsafe_allow_html=True)
    st.markdown('<div class="section-title">Research at a glance</div>',unsafe_allow_html=True)
    left,right=st.columns([1.15,1])
    with left:
        st.markdown('<div class="panel">**Study question**<br>How are Lp(a) levels distributed in patients with type 2 diabetes, and how do they compare with patients without diabetes? Are higher Lp(a) categories accompanied by more recorded cardiovascular complications in this hospital cohort?</div>',unsafe_allow_html=True)
        st.markdown('<div class="panel">**What this prototype does**<br>• Displays the 74-record retrospective dataset<br>• Compares Lp(a) between diabetes groups<br>• Summarizes recorded cardiovascular history<br>• Provides transparent Lp(a) interpretation and screening prompts</div>',unsafe_allow_html=True)
    with right:
        chart=original.assign(Diabetes=original.t2d.map({True:"With T2D",False:"Without T2D"}))
        fig=px.box(chart,x="Diabetes",y="lpa_mg_dl",color="Diabetes",points="all",title="Lp(a) distribution by diabetes status",labels={"lpa_mg_dl":"Lp(a), mg/dL"},color_discrete_sequence=["#16a6a1","#527da5"])
        fig.update_layout(showlegend=False,plot_bgcolor="white",paper_bgcolor="white",margin=dict(l=15,r=15,t=50,b=15))
        st.plotly_chart(fig,use_container_width=True)
    st.info("This is an exploratory retrospective dataset. The app does not produce a validated diabetes or cardiovascular-event prediction probability.")

elif page == "Research Dataset":
    st.markdown('<div class="hero"><h1>Research Dataset</h1><p>Explore the embedded anonymized cohort and compare clinical characteristics.</p></div>',unsafe_allow_html=True)
    f1,f2=st.columns(2)
    diabetes_filter=f1.selectbox("Diabetes subgroup",["All patients","With T2D","Without T2D"])
    lpa_filter=f2.selectbox("Lp(a) category",["All categories"]+list(original.lpa_group.unique()))
    view=df.copy()
    if diabetes_filter=="With T2D": view=view[view.t2d]
    elif diabetes_filter=="Without T2D": view=view[~view.t2d]
    if lpa_filter!="All categories": view=view[view.lpa_group==lpa_filter]
    st.caption(f"Showing {len(view)} records")
    show_cols=["case_id","sex","age","lpa_mg_dl","lpa_group","t2d","hypertension","ckd","cad","stroke_tia","heart_failure","record_type"]
    st.dataframe(view[show_cols].rename(columns={"case_id":"Case ID","sex":"Sex","age":"Age","lpa_mg_dl":"Lp(a), mg/dL","lpa_group":"Lp(a) category","t2d":"T2D","hypertension":"Hypertension","ckd":"CKD","cad":"CAD","stroke_tia":"Stroke/TIA","heart_failure":"Heart failure","record_type":"Record source"}),use_container_width=True,hide_index=True)
    st.download_button("Download currently filtered data (CSV)",view[show_cols].to_csv(index=False).encode("utf-8"),"lipo_diab_filtered_data.csv","text/csv")
    st.markdown('<div class="section-title">Comparison graphs</div>',unsafe_allow_html=True)
    a,b=st.columns(2)
    with a:
        comp=original.assign(Diabetes=original.t2d.map({True:"With T2D",False:"Without T2D"}))
        fig=px.violin(comp,x="Diabetes",y="lpa_mg_dl",box=True,points="all",color="Diabetes",title="Lp(a) by diabetes status",labels={"lpa_mg_dl":"Lp(a), mg/dL"},color_discrete_sequence=["#17a6a1","#547da4"])
        st.plotly_chart(fig,use_container_width=True)
    with b:
        counts=original.groupby(["lpa_group","t2d"]).size().reset_index(name="Patients")
        counts["Diabetes status"]=counts.t2d.map({True:"With T2D",False:"Without T2D"})
        fig=px.bar(counts,x="lpa_group",y="Patients",color="Diabetes status",barmode="group",title="Diabetes status across Lp(a) categories",labels={"lpa_group":"Lp(a) category"},color_discrete_sequence=["#16a6a1","#527da5"])
        st.plotly_chart(fig,use_container_width=True)

elif page == "Diabetes Assessment":
    st.markdown('<div class="hero"><h1>Diabetes Assessment</h1><p>Educational interpretation of glycemic measurements — not a diagnosis.</p></div>',unsafe_allow_html=True)
    st.markdown('<div class="panel">Enter available measurements to see whether they fall within commonly used screening ranges. A single result may require repeat testing and clinical confirmation, especially without unequivocal symptoms.</div>',unsafe_allow_html=True)
    known=st.radio("Known type 2 diabetes diagnosis?",["No","Yes","Unknown"],horizontal=True)
    a,b=st.columns(2)
    with a: hba1c=st.number_input("HbA1c (%)",min_value=0.0,max_value=20.0,value=0.0,step=0.1,help="Enter 0 if not available")
    with b: fpg=st.number_input("Fasting plasma glucose (mmol/L)",min_value=0.0,max_value=40.0,value=0.0,step=0.1,help="Enter 0 if not available")
    if st.button("Assess glycemic measurements",type="primary"):
        if known=="Yes": st.success("Known diabetes is reported. This tool does not independently verify the diagnosis.")
        elif known=="Unknown": st.warning("Diabetes status is unknown. Review clinical records and obtain appropriate testing.")
        else:
            flags=[]
            if hba1c>0:
                if hba1c>=6.5: flags.append("HbA1c is in the diabetes-range (≥6.5%).")
                elif hba1c>=5.7: flags.append("HbA1c is in the prediabetes-range (5.7–6.4%).")
                else: flags.append("HbA1c is below the usual prediabetes threshold (<5.7%).")
            if fpg>0:
                if fpg>=7.0: flags.append("Fasting glucose is in the diabetes-range (≥7.0 mmol/L).")
                elif fpg>=5.6: flags.append("Fasting glucose is in the impaired fasting glucose range (5.6–6.9 mmol/L; ADA criteria).")
                else: flags.append("Fasting glucose is below the impaired fasting glucose threshold (<5.6 mmol/L).")
            if not flags: st.warning("Enter at least one measurement.")
            else:
                for x in flags: st.write("• "+x)
                st.info("Screening interpretation only. Confirm abnormal results according to applicable clinical guidelines; thresholds and interpretation may differ in pregnancy, anemia, hemoglobin variants and other conditions.")

elif page == "CVS Complications":
    st.markdown('<div class="hero"><h1>Cardiovascular Complications</h1><p>Explore recorded CAD, stroke/TIA and heart failure across Lp(a) groups.</p></div>',unsafe_allow_html=True)
    st.caption("The charts describe existing recorded diagnoses in this sample; they do not forecast future events.")
    c1,c2,c3=st.columns(3)
    for col,label,colname in [(c1,"Coronary artery disease","cad"),(c2,"Stroke / TIA","stroke_tia"),(c3,"Heart failure","heart_failure")]:
        n=int(original[colname].sum()); pct=n/len(original)*100
        with col: st.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{n}</div><div class="kpi-sub">{pct:.1f}% of 74 records</div></div>',unsafe_allow_html=True)
    rows=[]
    for grp,g in original.groupby("lpa_group",sort=False):
        for label,col in [("CAD","cad"),("Stroke/TIA","stroke_tia"),("Heart failure","heart_failure")]:
            rows.append({"Lp(a) category":grp,"Complication":label,"Patients":int(g[col].sum()),"Group size":len(g),"Percentage":100*g[col].mean()})
    plot=pd.DataFrame(rows)
    a,b=st.columns(2)
    with a:
        fig=px.bar(plot,x="Lp(a) category",y="Percentage",color="Complication",barmode="group",title="Recorded cardiovascular complications by Lp(a) category",labels={"Percentage":"Patients with recorded diagnosis (%)"},color_discrete_sequence=["#177e89","#e09f3e","#567da5"])
        st.plotly_chart(fig,use_container_width=True)
    with b:
        cv=original.assign(CVS_history=original.cvd_complication.map({True:"At least one recorded CVS diagnosis",False:"No recorded CAD / stroke / HF"}))
        tab=cv.groupby(["lpa_group","CVS_history"]).size().reset_index(name="Patients")
        fig=px.bar(tab,x="lpa_group",y="Patients",color="CVS_history",barmode="group",title="Any recorded CVS complication",color_discrete_sequence=["#177e89","#a9bac9"])
        st.plotly_chart(fig,use_container_width=True)
    st.dataframe(plot,use_container_width=True,hide_index=True)
    st.warning("Small subgroup sizes and the hospitalized sampling frame limit interpretation. No causal or prospective predictive inference is possible.")
    st.markdown('<div class="section-title">Interactive cardiovascular risk-factor review</div>',unsafe_allow_html=True)
    st.caption("This transparent checklist highlights recorded risk markers and established disease. It does not calculate a future-event probability.")
    with st.form("cvs_profile_form"):
        q1,q2,q3=st.columns(3)
        profile_age=q1.number_input("Age (years)",min_value=18,max_value=110,value=55)
        profile_lpa=q2.number_input("Lp(a) (mg/dL)",min_value=0.0,max_value=1000.0,value=25.0,step=0.1)
        profile_t2d=q3.checkbox("Type 2 diabetes")
        q4,q5,q6=st.columns(3)
        profile_htn=q4.checkbox("Hypertension")
        profile_ckd=q5.checkbox("Chronic kidney disease")
        profile_smoke=q6.checkbox("Current smoking")
        q7,q8=st.columns(2)
        profile_cvd=q7.checkbox("Known CAD / stroke / heart failure")
        profile_family=q8.checkbox("Family history of premature CVD")
        run_profile=st.form_submit_button("Review risk-factor profile",type="primary")
    if run_profile:
        markers=[]
        if profile_lpa>50: markers.append("Lp(a) above 50 mg/dL")
        elif profile_lpa>=30: markers.append("Lp(a) in the 30–50 mg/dL intermediate range")
        if profile_t2d: markers.append("Type 2 diabetes")
        if profile_htn: markers.append("Hypertension")
        if profile_ckd: markers.append("Chronic kidney disease")
        if profile_smoke: markers.append("Current smoking")
        if profile_age>=55: markers.append("Age 55 years or older (simple checklist marker, not a validated threshold)")
        if profile_family: markers.append("Family history of premature CVD")
        if profile_cvd:
            st.error("Established cardiovascular disease is reported. This is a secondary-prevention clinical context, not a primary-prevention prediction.")
        else:
            st.info("No established cardiovascular event was selected. Review the risk markers below with a qualified clinician.")
        if markers:
            st.markdown("**Risk markers selected:**")
            for marker in markers: st.write("• "+marker)
        else:
            st.success("No listed risk markers were selected. This does not establish that cardiovascular risk is low.")
        st.caption(f"Number of selected checklist markers: {len(markers)}. This count is not a validated score and must not be interpreted as a percentage or risk category.")

elif page == "Lp(a) Calculator":
    st.markdown('<div class="hero"><h1>Lp(a) Calculator</h1><p>Classify a measured Lp(a) result and view its research interpretation.</p></div>',unsafe_allow_html=True)
    value=st.number_input("Lipoprotein(a) concentration",min_value=0.0,max_value=1000.0,value=25.0,step=0.1)
    unit=st.radio("Unit",["mg/dL","nmol/L"],horizontal=True)
    if unit=="nmol/L": st.warning("This prototype's category thresholds are defined in mg/dL. Do not use a fixed conversion factor between mg/dL and nmol/L. Enter a laboratory-reported mg/dL result for classification.")
    else:
        grp=lpa_group(value)
        if value<30: st.success(f"{value:.1f} mg/dL — lower category (<30 mg/dL)")
        elif value<=50: st.warning(f"{value:.1f} mg/dL — intermediate / grey zone (30–50 mg/dL)")
        else: st.error(f"{value:.1f} mg/dL — elevated category (>50 mg/dL)")
        st.markdown("**Interpretation:** Lp(a) is a genetically influenced cardiovascular risk marker. It should be interpreted alongside the person's overall clinical profile; this classification is not an individual absolute-risk estimate.")
    st.markdown('<div class="panel"><b>Study categories used in the source document</b><br>Below 30 mg/dL: lower category<br>30–50 mg/dL inclusive: intermediate / grey zone<br>Above 50 mg/dL: elevated category</div>',unsafe_allow_html=True)

elif page == "Register New Case":
    st.markdown('<div class="hero"><h1>Register New Case</h1><p>Start new entries at CASE-075. Use anonymized information only.</p></div>',unsafe_allow_html=True)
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
        st.info("Important: session entries are not permanently saved on Streamlit Cloud. Download a backup below, then incorporate approved records into the embedded PATIENTS list in app.py before redeployment.")
    if st.session_state.new_cases:
        newdf=pd.DataFrame(st.session_state.new_cases)
        st.dataframe(newdf,use_container_width=True,hide_index=True)
        st.download_button("Download new cases backup (JSON)",newdf.to_json(orient="records",indent=2).encode("utf-8"),"lipo_diab_new_cases_backup.json","application/json")

elif page == "About & Methods":
    st.markdown('<div class="hero"><h1>About the Research</h1><p>Retrospective pilot analysis and educational digital prototype.</p></div>',unsafe_allow_html=True)
    st.markdown("""
### Research focus
Lipoprotein(a) [Lp(a)] levels in a hospitalized cohort, with particular attention to patients with type 2 diabetes and recorded cardiovascular comorbidities.

### Dataset
- 74 patients have both a recorded Lp(a) measurement and clinical information in the source document.
- 19 of the 74 patients have recorded type 2 diabetes.
- The cohort includes cardiology, nephrology and neurology patients; it is not a diabetes-centre or population-screening sample.
- The embedded variables include age, sex, Lp(a), hypertension, T2D, CKD, advanced CKD, CAD, stroke/TIA, heart failure and cancer.

### Analytical approach
Descriptive statistics and exploratory comparisons only. The small diabetic subgroup does not support training or validating a machine-learning model or producing a reliable individualized prediction probability.

### Important limitations
- Retrospective cross-sectional design; association does not establish causation.
- Small sample, especially the 19-person T2D subgroup.
- Hospital-based selection limits generalizability.
- Several important measurements are incomplete or unavailable, including HbA1c, BMI, waist circumference and some renal/lipid results.
- The diabetes screening and cardiovascular assessment modules are educational demonstrations, not validated diagnostic or prognostic instruments.

### Data protection
The source records are anonymized in this app, but remain patient-level health data. Keep the GitHub repository private and obtain institutional authorization and ethics approval before any public release or external sharing.
""")

st.markdown("---")
st.caption("LIPO-DIAB · Research and teaching prototype · Not intended for clinical diagnosis or treatment decisions.")
