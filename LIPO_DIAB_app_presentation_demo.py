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
if "care_plans" not in st.session_state: st.session_state.care_plans = {}
if "doctor_reviews" not in st.session_state: st.session_state.doctor_reviews = {}
if "demo_mode_active" not in st.session_state: st.session_state.demo_mode_active = False

DEMO_CASE_ID = "Pt 3"  # Existing source-cohort record selected for its clinically illustrative profile.

def load_presentation_demo():
    """Populate existing widgets from Pt 3 without inventing absent clinical measurements."""
    demo = next((x for x in PATIENTS if x["case_id"] == DEMO_CASE_ID), None)
    if demo is None:
        st.error(f"Presentation case {DEMO_CASE_ID} was not found in the embedded source cohort.")
        return

    # Research Dataset filters
    st.session_state["dataset_diabetes_filter_demo"] = "With T2D"
    st.session_state["dataset_lpa_filter_demo"] = "Elevated (>50 mg/dL)"

    # Algorithm calculator: source-record values only; unavailable glycemic labs stay unavailable.
    st.session_state["alg_lpa_v4"] = float(demo["lpa_mg_dl"])
    st.session_state["alg_unit_v4"] = "mg/dL"
    st.session_state["alg_t2d_v4"] = "Yes" if demo["t2d"] else "No"
    st.session_state["alg_hba1c_v4"] = 0.0
    st.session_state["alg_fpg_v4"] = 0.0
    st.session_state["alg_cvd_v4"] = "Yes" if any(demo[k] for k in ("cad", "stroke_tia", "heart_failure")) else "No"

    # Cohort comparison defaults: the selected case plus two real comparator records.
    st.session_state["demo_compare_cases"] = ["Pt 3", "Pt 14", "Pt 1"]
    st.session_state["cohort_group_choice_v5"] = "Lp(a) category"
    st.session_state["cohort_outcome_choice_v5"] = "Any recorded CVS complication"
    st.session_state["cohort_lpa_filter_v5"] = [
        "Lower (<30 mg/dL)", "Intermediate (30–50 mg/dL)", "Elevated (>50 mg/dL)"
    ]
    st.session_state["cohort_dm_filter_v5"] = "With T2D"

    # Doctor Portal: choose the same existing anonymized record and pre-populate a transparent draft review.
    st.session_state["doctor_case_v6"] = DEMO_CASE_ID
    st.session_state[f"doctor_note_{DEMO_CASE_ID}"] = (
        "Presentation demonstration using the existing coded source record. "
        "Lp(a), T2D and recorded comorbidities are taken from the dataset. "
        "No additional laboratory values or treatment decisions are inferred."
    )
    st.session_state[f"doctor_status_{DEMO_CASE_ID}"] = "Reviewed — follow-up planned"
    alg_result = ld_cvf_algorithm(
        float(demo["lpa_mg_dl"]), bool(demo["t2d"]),
        bool(any(demo[k] for k in ("cad", "stroke_tia", "heart_failure")))
    )
    st.session_state.doctor_reviews[DEMO_CASE_ID] = {
        "algorithm_title": alg_result[0], "rule": alg_result[1], "prompts": alg_result[2],
        "note": st.session_state[f"doctor_note_{DEMO_CASE_ID}"],
        "status": "Demonstration draft — clinician approval pending",
        "review_date": str(date.today())
    }

    # LIPO-CARE form: only fields supported by the source record are populated.
    # Unknown measurements are explicitly left as unavailable (0 sentinel / Unknown).
    st.session_state["care_case_v6"] = DEMO_CASE_ID
    st.session_state["care_bp_demo"] = "Not available in source record"
    st.session_state["care_hba1c_demo"] = 0.0
    st.session_state["care_ldl_demo"] = 0.0
    st.session_state["care_egfr_demo"] = 0.0
    st.session_state["care_uacr_demo"] = 0.0
    st.session_state["care_uacr_unit_demo"] = "Not available"
    st.session_state["care_bmi_demo"] = 0.0
    st.session_state["care_smoking_demo"] = "Unknown"
    st.session_state["care_family_demo"] = "Unknown"
    st.session_state["care_cvd_demo"] = "Yes"
    st.session_state["care_priorities_demo"] = [
        "Glycemic control review", "Blood pressure assessment",
        "Lipid / LDL-C review", "Kidney risk review",
        "Lp(a) and inherited-risk education", "Secondary-prevention review"
    ]
    st.session_state["care_notes_demo"] = (
        "Demonstration draft only. Existing source data record Lp(a), T2D, hypertension, CKD, CAD, stroke/TIA and heart failure. "
        "BP, HbA1c, LDL-C, eGFR, UACR, BMI, smoking and family history are not supplied in this source record; "
        "they must be obtained and reviewed by the treating clinician. No treatment is prescribed by this demo."
    )
    st.session_state["care_followup_demo"] = date.today()
    st.session_state["care_status_demo"] = "Draft — pending clinician approval"
    st.session_state["care_reviewer_demo"] = "Research demonstration — approval pending"
    st.session_state.care_plans[DEMO_CASE_ID] = {
        "case_id": DEMO_CASE_ID, "review_date": str(date.today()),
        "blood_pressure": "Not available in source record", "hba1c_percent": None,
        "ldl_value": None, "egfr": None, "uacr": None,
        "uacr_unit": "Not available", "bmi": None, "smoking": "Unknown",
        "family_history": "Unknown", "established_cvd": "Yes",
        "priorities": st.session_state["care_priorities_demo"],
        "plan_notes": st.session_state["care_notes_demo"],
        "follow_up_date": str(date.today()),
        "status": "Draft — pending clinician approval",
        "reviewer_role": "Research demonstration — approval pending"
    }
    st.session_state.demo_mode_active = True

with st.sidebar:
    st.markdown("# 🧬 LIPO-DIAB")
    st.caption("Lipoprotein(a) × Type 2 Diabetes")
    st.markdown("---")
    page = st.radio("NAVIGATION", [
        "Overview", "Research Dataset", "LIPO-DIAB Algorithm",
        "Cohort Comparisons", "Doctor Portal", "LIPO-CARE", "Register New Case", "About & Methods"
    ], label_visibility="collapsed", key="navigation_page")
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
    st.markdown("### Conference demonstration")
    demo_left, demo_right = st.columns([1, 2])
    with demo_left:
        if st.button("▶ Load demonstration case — Pt 3", type="primary", use_container_width=True, key="load_presentation_demo"):
            load_presentation_demo()
            st.success("Pt 3 loaded across the research modules. Open Algorithm, Cohort Comparisons, Doctor Portal and LIPO-CARE from the sidebar.")
            st.rerun()
    with demo_right:
        st.caption("Loads one existing anonymized source-cohort record into the relevant filters, calculators and review forms. Values absent from the source record remain explicitly unavailable; no clinical measurements are fabricated.")
    if st.session_state.get("demo_mode_active", False):
        st.success("Presentation mode is loaded: Pt 3 · 61 years · Lp(a) 93.0 mg/dL · T2D · CKD · CAD · stroke/TIA · heart failure. This is an existing source record, not a synthetic case.")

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
    st.markdown("### How to use this dashboard")
    st.write("Start with the research question and cohort snapshot, inspect the original records in Research Dataset, use Cohort Comparisons to compare individual cases or subgroups, and then open the LIPO-DIAB Algorithm to test the proposed rule set with a hypothetical or authorized clinical profile.")
    st.markdown("### What the current evidence can answer")
    st.write("The dataset can describe Lp(a) distributions and the coexistence of diabetes with already recorded cardiovascular diagnoses. It cannot establish temporal sequence, causation, or future event risk.")
    st.caption("The algorithm is a research hypothesis and exploratory decision-support concept. It is not a validated future-event prediction model.")

elif page == "Research Dataset":
    st.markdown('<div class="hero"><div class="eyebrow">SOURCE COHORT</div><h1>Research Dataset</h1><p>Explore the 74 embedded anonymized clinical records and inspect the variables used in the analysis.</p></div>',unsafe_allow_html=True)
    f1,f2=st.columns(2)
    diabetes_filter=f1.selectbox("Diabetes subgroup",["All patients","With T2D","Without T2D"], key="dataset_diabetes_filter_demo")
    lpa_filter=f2.selectbox("Lp(a) category",["All categories"]+list(original.lpa_group.unique()), key="dataset_lpa_filter_demo")
    view=original.copy()
    if diabetes_filter=="With T2D": view=view[view.t2d]
    elif diabetes_filter=="Without T2D": view=view[~view.t2d]
    if lpa_filter!="All categories": view=view[view.lpa_group==lpa_filter]
    st.caption(f"Showing {len(view)} of {len(original)} original records")
    show_cols=["case_id","sex","age","lpa_mg_dl","lpa_group","t2d","hypertension","ckd","cad","stroke_tia","heart_failure"]
    st.dataframe(view[show_cols].rename(columns={"case_id":"Case ID","sex":"Sex","age":"Age","lpa_mg_dl":"Lp(a), mg/dL","lpa_group":"Lp(a) category","t2d":"T2D","hypertension":"Hypertension","ckd":"CKD","cad":"CAD","stroke_tia":"Stroke/TIA","heart_failure":"Heart failure"}),use_container_width=True,hide_index=True)
    st.download_button("Download filtered dataset (CSV)",view[show_cols].to_csv(index=False).encode("utf-8"),"lipo_diab_filtered_data.csv","text/csv")
    with st.expander("Variable guide — what each field represents"):
        st.markdown("""
        - **Case ID:** anonymized record label used to identify a row within this dataset.
        - **Age and sex:** basic demographic descriptors.
        - **Lp(a), mg/dL:** laboratory measurement of lipoprotein(a), a largely genetically determined lipoprotein-associated risk marker.
        - **T2D:** whether type 2 diabetes is recorded in the clinical history.
        - **Hypertension:** documented high blood pressure diagnosis.
        - **CKD:** chronic kidney disease recorded in the source dataset.
        - **CAD, stroke/TIA, heart failure:** recorded cardiovascular diagnoses used in the exploratory complication summaries.
        - **Lp(a) category:** study grouping (<30, 30–50, >50 mg/dL); it is a descriptive grouping, not a diagnosis.
        """)
    st.caption("The dataset view is a research extract. Confirm variable definitions and coding against the original case records before formal statistical reporting.")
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

elif page == "LIPO-DIAB Algorithm":
    st.markdown(
        '<div class="hero"><div class="eyebrow">INVESTIGATOR-PROPOSED FRAMEWORK</div>'
        '<h1>LIPO-DIAB Algorithm</h1><p>A transparent 10-step framework combining Lp(a), type 2 diabetes status and existing cardiovascular history to organize clinical risk-marker information.</p></div>',
        unsafe_allow_html=True
    )
    st.markdown("## The 10-step algorithm")
    st.caption("Read the framework from Step 1 to Step 10. The interactive calculation section is directly below.")
    steps = [
        ("01", "Collect the patient profile", "Record age, sex and relevant clinical history. Use an anonymized identifier only."),
        ("02", "Confirm the Lp(a) measurement", "Enter the laboratory-reported Lp(a) result and its unit. This prototype's cohort cut-offs are defined in mg/dL."),
        ("03", "Check the measurement unit", "If the result is in nmol/L, do not convert it using a fixed factor. Use the laboratory's interpretation; the study's mg/dL thresholds cannot be directly applied."),
        ("04", "Classify the Lp(a) concentration", "For mg/dL: <30 = lower study category; 30–50 = intermediate category; >50 = elevated category."),
        ("05", "Establish diabetes status", "Determine whether type 2 diabetes is already diagnosed. HbA1c and fasting glucose may provide glycemic context but do not independently establish the patient's history."),
        ("06", "Review glycemic measurements", "If available, interpret HbA1c and fasting plasma glucose using standard adult thresholds, with confirmation and clinical context where required."),
        ("07", "Check established cardiovascular disease", "Identify recorded coronary artery disease, stroke/TIA or heart failure. Existing disease changes the interpretation to a secondary-prevention context."),
        ("08", "Combine the two study markers", "Integrate the T2D status with the Lp(a) category. The combination is a proposed marker-priority flag, not a calculated event probability."),
        ("09", "Generate an explainable output", "Display the triggered rule, the marker combination and the reason for the classification. Show clinical domains that warrant clinician review."),
        ("10", "Interpret and document responsibly", "Review blood pressure, lipids, kidney function, smoking and family history with the treating clinician. Document missing data; do not use the output as a diagnosis or treatment prescription.")
    ]
    for code, heading, detail in steps:
        st.markdown(
            f'<div class="panel" style="display:flex;gap:16px;align-items:flex-start;margin-bottom:10px">'
            f'<div style="font-size:25px;font-weight:800;color:#159b98;min-width:42px">{code}</div>'
            f'<div><b style="font-size:17px;color:#153b55">{heading}</b><br><span>{detail}</span></div></div>',
            unsafe_allow_html=True
        )

    st.divider()
    st.markdown("## Interactive calculations")
    st.write("Enter the available measurements below. The app will interpret Lp(a), glycemic values and the combined marker profile.")
    a,b,c = st.columns(3)
    with a:
        alg_lpa = st.number_input("Measured Lp(a)", min_value=0.0, max_value=1000.0, value=25.0, step=0.1, key="alg_lpa_v4")
        alg_unit = st.selectbox("Lp(a) unit", ["mg/dL", "nmol/L"], key="alg_unit_v4")
    with b:
        alg_t2d = st.selectbox("Established type 2 diabetes?", ["No", "Yes", "Unknown"], key="alg_t2d_v4")
        hba1c = st.number_input("HbA1c (%) — 0 = unavailable", min_value=0.0, max_value=20.0, value=0.0, step=0.1, key="alg_hba1c_v4")
    with c:
        fpg = st.number_input("Fasting plasma glucose (mmol/L) — 0 = unavailable", min_value=0.0, max_value=40.0, value=0.0, step=0.1, key="alg_fpg_v4")
        alg_cvd = st.selectbox("Known CAD / stroke-TIA / heart failure?", ["No", "Yes", "Unknown"], key="alg_cvd_v4")

    st.markdown("### Calculation results")
    if alg_unit == "mg/dL":
        lpa_label, lpa_meaning = classify_lpa(alg_lpa)
        r1,r2 = st.columns(2)
        r1.metric("Lp(a) study category", lpa_label)
        r2.metric("Recorded Lp(a)", f"{alg_lpa:.1f} mg/dL")
        st.info(lpa_meaning)
    else:
        st.warning("No mg/dL-to-nmol/L conversion is performed. The dataset cut-offs are in mg/dL; interpret this result using the reporting laboratory's reference guidance.")

    gly_results = []
    if hba1c > 0:
        if hba1c >= 6.5:
            gly_results.append(("HbA1c", f"{hba1c:.1f}% — diabetes-range (≥6.5%); confirm according to clinical guidance unless unequivocal hyperglycemia is present.", "warning"))
        elif hba1c >= 5.7:
            gly_results.append(("HbA1c", f"{hba1c:.1f}% — prediabetes-range (5.7–6.4%).", "warning"))
        else:
            gly_results.append(("HbA1c", f"{hba1c:.1f}% — below the usual prediabetes threshold (<5.7%).", "success"))
    if fpg > 0:
        if fpg >= 7.0:
            gly_results.append(("Fasting plasma glucose", f"{fpg:.1f} mmol/L — diabetes-range (≥7.0 mmol/L); clinical confirmation may be required.", "warning"))
        elif fpg >= 5.6:
            gly_results.append(("Fasting plasma glucose", f"{fpg:.1f} mmol/L — impaired fasting glucose range (5.6–6.9 mmol/L; ADA threshold).", "warning"))
        else:
            gly_results.append(("Fasting plasma glucose", f"{fpg:.1f} mmol/L — below the ADA impaired fasting glucose threshold (<5.6 mmol/L).", "success"))
    if gly_results:
        for name, message, level in gly_results:
            (st.warning if level == "warning" else st.success)(f"{name}: {message}")
    else:
        st.info("No glycemic measurement entered. HbA1c and fasting glucose are optional inputs in this research prototype.")
    st.caption("HbA1c reflects average glycemia over roughly 2–3 months; fasting plasma glucose is a point-in-time measurement. Conditions affecting red-cell turnover or acute illness may alter interpretation.")

    if st.button("Run LIPO-DIAB algorithm", type="primary", key="run_ldcvf_v4") or st.session_state.get("demo_mode_active", False):
        if alg_unit != "mg/dL":
            st.error("Algorithm classification requires an Lp(a) result in mg/dL because the study cut-offs are defined in that unit. No unit conversion is assumed.")
        elif alg_t2d == "Unknown" or alg_cvd == "Unknown":
            st.warning("Some key clinical status is unknown. Please obtain the missing history before interpreting the combined output.")
        else:
            title, reason, actions = ld_cvf_algorithm(alg_lpa, alg_t2d == "Yes", alg_cvd == "Yes")
            st.markdown(f"### {title}")
            st.markdown(f"**Rule triggered:** {reason}")
            for action in actions:
                st.write("• " + action)
            st.markdown("**Rule sequence applied**")
            st.code("""1. If established CAD / stroke-TIA / HF is present:
   -> Existing cardiovascular disease: secondary-prevention context
2. Else if T2D = YES and Lp(a) >50 mg/dL:
   -> Dual-marker priority flag
3. Else if T2D = YES or Lp(a) >50 mg/dL:
   -> One-major-marker priority flag
4. Else if Lp(a) = 30–50 mg/dL:
   -> Intermediate Lp(a) context flag
5. Else:
   -> No dual-marker flag identified""", language="text")
            st.caption("This is an investigator-proposed rule set. It has not been trained, calibrated, externally validated or prospectively tested. It does not calculate an individual's probability of a future cardiovascular event.")
    st.markdown("### What the calculations present")
    st.markdown("""
    - **Lp(a) category:** maps the measured mg/dL value to the study's three prespecified categories.
    - **Glycemic interpretation:** places entered HbA1c and fasting glucose values into commonly used adult screening ranges.
    - **Combined marker flag:** explains the rule triggered by T2D, Lp(a) and known cardiovascular history.
    - **Clinical review prompts:** highlights domains for clinician review rather than prescribing treatment.
    - **Limitations:** missing values remain unknown; no assumed unit conversion or individual future-event probability is generated.
    """)
    st.warning("The 74-record retrospective dataset contains only 19 records with T2D. This algorithm is a hypothesis-generating research framework, not a validated diabetes or cardiovascular prediction model.")

elif page == "Cohort Comparisons":
    st.markdown(
        '<div class="hero"><div class="eyebrow">INTERACTIVE RETROSPECTIVE ANALYSIS</div>'
        '<h1>Cohort Comparisons</h1><p>Compare individual anonymized cases, explore diabetes and Lp(a) subgroups, and visualize recorded cardiovascular history. All outputs describe this dataset; they are not predictions of future events.</p></div>',
        unsafe_allow_html=True
    )

    st.markdown("## 1. Compare individual cases")
    st.write(
        "Select two or more records to compare their Lp(a) measurements, diabetes status, "
        "and recorded clinical history side by side. The charts update when you change the selected cases."
    )
    case_options = original["case_id"].astype(str).tolist()
    default_cases = case_options[:min(3, len(case_options))]
    selected_cases = st.multiselect(
        "Choose cases to compare",
        options=case_options,
        default=default_cases,
        help="Select at least two anonymized case IDs. You can compare more than two cases.",
        key="demo_compare_cases"
    )
    if len(selected_cases) >= 2:
        case_view = original[original["case_id"].isin(selected_cases)].copy()
        case_view["Diabetes status"] = case_view["t2d"].map({True: "T2D", False: "No T2D"})
        case_view["Lp(a) category"] = case_view["lpa_group"]
        case_view["Recorded CVS diagnoses"] = case_view["any_cvs_count"]
        case_view["Any recorded CVS history"] = case_view["cvd_complication"].map({True: "Yes", False: "No"})

        display_case = case_view[[
            "case_id", "age", "sex", "lpa_mg_dl", "Lp(a) category",
            "Diabetes status", "hypertension", "ckd", "cad",
            "stroke_tia", "heart_failure", "Recorded CVS diagnoses"
        ]].rename(columns={
            "case_id": "Case ID", "age": "Age", "sex": "Sex",
            "lpa_mg_dl": "Lp(a), mg/dL", "hypertension": "Hypertension",
            "ckd": "CKD", "cad": "CAD", "stroke_tia": "Stroke/TIA",
            "heart_failure": "Heart failure"
        })
        st.dataframe(display_case, hide_index=True, use_container_width=True)

        st.markdown("### Individual Lp(a) comparison")
        fig = px.bar(
            case_view, x="case_id", y="lpa_mg_dl", color="Lp(a) category",
            text=case_view["lpa_mg_dl"].map(lambda v: f"{v:.1f}"),
            title="Measured Lp(a) in selected cases",
            labels={"case_id": "Anonymized case", "lpa_mg_dl": "Lp(a), mg/dL"},
            color_discrete_map={
                "Lower (<30 mg/dL)": "#18a6a1",
                "Intermediate (30–50 mg/dL)": "#e6a23c",
                "Elevated (>50 mg/dL)": "#c45b63"
            }
        )
        fig.add_hline(y=30, line_dash="dash", line_color="#e6a23c", annotation_text="30 mg/dL")
        fig.add_hline(y=50, line_dash="dash", line_color="#c45b63", annotation_text="50 mg/dL")
        fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Clinical feature comparison")
        feature_labels = {
            "t2d": "Type 2 diabetes", "hypertension": "Hypertension",
            "ckd": "Chronic kidney disease", "cad": "Coronary artery disease",
            "stroke_tia": "Stroke / TIA", "heart_failure": "Heart failure"
        }
        feature_rows = []
        for _, row in case_view.iterrows():
            for key, label in feature_labels.items():
                feature_rows.append({
                    "Case": row["case_id"], "Clinical feature": label,
                    "Recorded": "Present" if bool(row[key]) else "Not recorded"
                })
        feature_df = pd.DataFrame(feature_rows)
        feature_df["Value"] = feature_df["Recorded"].map({"Present": 1, "Not recorded": 0})
        heat = px.imshow(
            feature_df.pivot(index="Clinical feature", columns="Case", values="Value"),
            aspect="auto", color_continuous_scale=["#eef3f7", "#159b98"],
            zmin=0, zmax=1, title="Recorded clinical features across selected cases",
            labels={"color": "Recorded"}
        )
        st.plotly_chart(heat, use_container_width=True)
        st.caption("A blank/false field in this embedded dataset is displayed as 'Not recorded' for this comparison; verify the source case sheet before interpreting it as a confirmed absence.")
    else:
        st.info("Select at least two cases to activate the individual case comparison and its graphs.")

    st.divider()
    st.markdown("## 2. Compare clinical subgroups")
    st.write(
        "Choose the grouping variable and outcome. The app will generate a group-level graph and a numerical summary "
        "using the original 74-record dataset."
    )
    g1, g2 = st.columns(2)
    group_choice = g1.selectbox(
        "Group patients by",
        ["Diabetes status", "Lp(a) category", "Combined diabetes + Lp(a) category"],
        key="cohort_group_choice_v5"
    )
    outcome_choice = g2.selectbox(
        "Compare outcome",
        ["Lp(a) concentration", "Any recorded CVS complication", "CAD", "Stroke / TIA", "Heart failure", "Hypertension", "CKD"],
        key="cohort_outcome_choice_v5"
    )

    cohort = original.copy()
    cohort["Diabetes status"] = cohort["t2d"].map({True: "With T2D", False: "Without T2D"})
    cohort["Combined group"] = cohort.apply(
        lambda r: ("T2D" if r.t2d else "No T2D") + " · " +
        ("<30" if r.lpa_mg_dl < 30 else "30–50" if r.lpa_mg_dl <= 50 else ">50") + " mg/dL",
        axis=1
    )
    group_col = {
        "Diabetes status": "Diabetes status",
        "Lp(a) category": "lpa_group",
        "Combined diabetes + Lp(a) category": "Combined group"
    }[group_choice]
    outcome_col = {
        "Lp(a) concentration": "lpa_mg_dl",
        "Any recorded CVS complication": "cvd_complication",
        "CAD": "cad", "Stroke / TIA": "stroke_tia",
        "Heart failure": "heart_failure", "Hypertension": "hypertension",
        "CKD": "ckd"
    }[outcome_choice]

    if outcome_choice == "Lp(a) concentration":
        summary = cohort.groupby(group_col, observed=False).agg(
            Records=("case_id", "count"),
            Mean=("lpa_mg_dl", "mean"),
            Median=("lpa_mg_dl", "median"),
            Minimum=("lpa_mg_dl", "min"),
            Maximum=("lpa_mg_dl", "max")
        ).reset_index()
        fig = px.box(
            cohort, x=group_col, y="lpa_mg_dl", color=group_col, points="all",
            title=f"Lp(a) concentration across {group_choice.lower()}",
            labels={"lpa_mg_dl": "Lp(a), mg/dL", group_col: group_choice}
        )
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(summary.round(2), hide_index=True, use_container_width=True)
        st.caption("The box shows the distribution and median; individual points represent observed records. Group means and medians are descriptive.")
    else:
        summary = cohort.groupby(group_col, observed=False).agg(
            Group_size=("case_id", "count"),
            Cases_with_outcome=(outcome_col, "sum"),
            Proportion=(outcome_col, "mean")
        ).reset_index()
        summary["Percentage"] = summary["Proportion"] * 100
        summary["Cases / group size"] = summary.apply(
            lambda r: f"{int(r['Cases_with_outcome'])}/{int(r['Group_size'])}", axis=1
        )
        fig = px.bar(
            summary, x=group_col, y="Percentage", color=group_col,
            text="Cases / group size",
            title=f"{outcome_choice} across {group_choice.lower()}",
            labels={"Percentage": "Records with finding (%)", group_col: group_choice},
            color_discrete_sequence=["#159b98", "#547da4", "#e6a23c", "#c45b63", "#8b78b8", "#6a9b76"]
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(yaxis_range=[0, 100], showlegend=False, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(
            summary[ [group_col, "Group_size", "Cases_with_outcome", "Percentage", "Cases / group size"] ].round(1),
            hide_index=True, use_container_width=True
        )
        st.caption("Percentages are within-group sample proportions. They are not adjusted for age or other confounders and are not future-event probabilities.")

    st.divider()
    st.markdown("## 3. Explore the complete cohort")
    lpa_group_filter = st.multiselect(
        "Include Lp(a) categories",
        options=original["lpa_group"].dropna().unique().tolist(),
        default=original["lpa_group"].dropna().unique().tolist(),
        key="cohort_lpa_filter_v5"
    )
    dm_filter = st.radio(
        "Diabetes subgroup",
        ["All records", "With T2D", "Without T2D"],
        horizontal=True,
        key="cohort_dm_filter_v5"
    )
    filtered = original[original["lpa_group"].isin(lpa_group_filter)].copy()
    if dm_filter == "With T2D":
        filtered = filtered[filtered["t2d"]]
    elif dm_filter == "Without T2D":
        filtered = filtered[~filtered["t2d"]]
    st.metric("Records included in current view", len(filtered))
    if not filtered.empty:
        filtered["Diabetes status"] = filtered["t2d"].map({True: "With T2D", False: "Without T2D"})
        fig = px.scatter(
            filtered, x="age", y="lpa_mg_dl", color="Diabetes status",
            symbol="cvd_complication", hover_name="case_id",
            hover_data=["lpa_group", "cad", "stroke_tia", "heart_failure"],
            title="Age and Lp(a): each point represents one record",
            labels={"age": "Age (years)", "lpa_mg_dl": "Lp(a), mg/dL"}
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("### Recorded cardiovascular diagnoses in the filtered records")
        outcome_rows = []
        for label, col in [
            ("CAD", "cad"), ("Stroke / TIA", "stroke_tia"),
            ("Heart failure", "heart_failure")
        ]:
            n = int(filtered[col].sum())
            outcome_rows.append({"Diagnosis": label, "Cases": n, "Records": len(filtered), "Percentage": 100*n/len(filtered)})
        outcome_table = pd.DataFrame(outcome_rows)
        fig = px.bar(
            outcome_table, x="Diagnosis", y="Percentage", text="Cases",
            title="Recorded cardiovascular diagnoses in selected cohort",
            labels={"Percentage": "Records with diagnosis (%)"},
            color="Diagnosis", color_discrete_sequence=["#176b78", "#e0a14a", "#547da4"]
        )
        fig.update_layout(yaxis_range=[0, 100], showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(outcome_table.round(1), hide_index=True, use_container_width=True)
    else:
        st.warning("No records match the selected filters.")

    st.info(
        "Interpretation: these comparisons describe recorded diagnoses in a selected hospitalized cohort. "
        "They do not establish that Lp(a) or diabetes caused a complication, and they do not estimate an individual's "
        "chance of a future cardiovascular event. Small subgroups should be interpreted cautiously."
    )

elif page == "Doctor Portal":
    st.markdown('<div class="hero"><div class="eyebrow">CLINICIAN REVIEW WORKSPACE</div><h1>Doctor&#39;s Portal</h1><p>Review anonymized cases, inspect the LIPO-DIAB output and document a clinician-supervised assessment.</p></div>', unsafe_allow_html=True)
    st.warning("Research prototype only. This portal does not authenticate clinicians or replace the medical record. Never enter patient names, hospital numbers or other identifiers.")
    registry = df.copy()
    chosen = st.selectbox("Select anonymized case", registry.case_id.astype(str).tolist(), key="doctor_case_v6")
    patient = registry[registry.case_id.astype(str) == chosen].iloc[0]
    a,b = st.columns(2)
    with a:
        st.subheader("Patient snapshot")
        st.metric("Age", int(patient.age)); st.metric("Lp(a)", f"{patient.lpa_mg_dl:.1f} mg/dL")
        st.write("**Sex:**", patient.sex); st.write("**T2D:**", "Recorded" if patient.t2d else "Not recorded")
        st.write("**Lp(a) category:**", patient.lpa_group)
    with b:
        st.subheader("Recorded history")
        history = {"Hypertension":patient.hypertension,"CKD":patient.ckd,"CAD":patient.cad,"Stroke/TIA":patient.stroke_tia,"Heart failure":patient.heart_failure}
        st.dataframe(pd.DataFrame([{"Clinical feature":k,"Recorded":bool(v)} for k,v in history.items()]), use_container_width=True, hide_index=True)
    if st.button("Generate LIPO-DIAB interpretation", type="primary", key="doctor_run_v6") or (st.session_state.get("demo_mode_active", False) and chosen == DEMO_CASE_ID):
        result = ld_cvf_algorithm(float(patient.lpa_mg_dl), bool(patient.t2d), bool(patient.cvd_complication))
        st.session_state.doctor_reviews[chosen] = {"algorithm_title":result[0],"rule":result[1],"prompts":result[2]}
    if chosen in st.session_state.doctor_reviews:
        review = st.session_state.doctor_reviews[chosen]
        st.markdown("### Algorithm interpretation")
        st.subheader(review.get("algorithm_title", "Not yet run")); st.write("**Rule:**", review.get("rule", ""))
        for item in review.get("prompts", []): st.write("•", item)
    st.markdown("### Clinician review")
    note = st.text_area("Assessment notes (de-identified only)", key=f"doctor_note_{chosen}")
    status = st.selectbox("Review status", ["Not reviewed", "Reviewed — follow-up planned", "Reviewed — no further action documented"], key=f"doctor_status_{chosen}")
    if st.button("Save review in this session", key="doctor_save_v6"):
        st.session_state.doctor_reviews[chosen] = {**st.session_state.doctor_reviews.get(chosen, {}), "note":note, "status":status, "review_date":str(date.today())}
        st.success("Review saved for this session. Download a backup before closing.")
    if chosen in st.session_state.doctor_reviews:
        st.download_button("Download doctor review (JSON)", pd.Series(st.session_state.doctor_reviews[chosen]).to_json(indent=2).encode(), f"{chosen}_doctor_review.json", "application/json")

elif page == "LIPO-CARE":
    st.markdown('<div class="hero"><div class="eyebrow">PROPOSED CLINICAL ACTION PATHWAY</div><h1>LIPO-CARE</h1><p>Lipoprotein(a)-Informed Cardiovascular Assessment, Review and Education</p></div>', unsafe_allow_html=True)
    st.write("LIPO-CARE translates the LIPO-DIAB marker assessment into a structured clinician-supervised review, education and follow-up workflow. It is a proposed framework, not a treatment protocol.")
    stages = [
        ("1 · IDENTIFY", "Confirm coded patient identity, Lp(a) value and unit, established T2D status, and known CAD, stroke/TIA or heart failure."),
        ("2 · COMPREHENSIVE ASSESSMENT", "Review blood pressure, HbA1c, fasting glucose, full lipid profile (especially LDL-C), serum creatinine/eGFR, urine albumin-to-creatinine ratio, smoking, BMI, family history and current medication list."),
        ("3 · INTERPRET AND STRATIFY", "Review the LIPO-DIAB rule and its explanation. Distinguish primary prevention from secondary prevention. Interpret Lp(a) with overall clinical risk; do not treat the marker flag as an absolute-risk score."),
        ("4 · INDIVIDUALIZED ACTION PLAN", "Document clinician-selected priorities: glycemic review, BP assessment, lipid/LDL-C management, kidney-risk review, smoking cessation support, lifestyle counselling, inherited Lp(a) education and family-history discussion."),
        ("5 · EDUCATION AND SHARED DECISION-MAKING", "Explain that Lp(a) is largely genetically determined. Healthy lifestyle supports overall cardiovascular health but should not be promised to lower Lp(a). Discuss family implications where appropriate."),
        ("6 · MONITOR AND DOCUMENT", "Record what was reviewed, agreed actions, barriers, planned follow-up date, tests to consider and whether the plan was reviewed/approved by a clinician.")]
    for heading, detail in stages:
        with st.expander(heading, expanded=True): st.write(detail)
    st.divider(); st.markdown("## LIPO-CARE clinical review and plan builder")
    case_ids = df.case_id.astype(str).tolist()
    selected_case = st.selectbox("Select anonymized case", case_ids, key="care_case_v6")
    patient = df[df.case_id.astype(str) == selected_case].iloc[0]
    st.info(f"Selected profile: {int(patient.age)} years · {patient.sex} · Lp(a) {patient.lpa_mg_dl:.1f} mg/dL · {'T2D recorded' if patient.t2d else 'T2D not recorded'} · {patient.lpa_group}")
    with st.form("lipo_care_form_v6"):
        st.markdown("### A. Cardiometabolic measurements")
        c1,c2,c3 = st.columns(3)
        bp = c1.text_input("Blood pressure (mmHg)", key="care_bp_demo")
        hba1c = c2.number_input("HbA1c (%) — 0 if unavailable", 0.0, 20.0, 0.0, 0.1, key="care_hba1c_demo")
        ldl = c3.number_input("LDL-C value — specify unit in notes", 0.0, 1000.0, 0.0, 0.1, key="care_ldl_demo")
        c4,c5,c6 = st.columns(3)
        egfr = c4.number_input("eGFR — 0 if unavailable", 0.0, 200.0, 0.0, 0.1, key="care_egfr_demo")
        uacr = c5.number_input("Urine ACR — 0 if unavailable", 0.0, 100000.0, 0.0, 0.1, key="care_uacr_demo")
        uacr_unit = c5.selectbox("ACR unit", ["mg/g", "mg/mmol", "Not available"], key="care_uacr_unit_demo")
        bmi = c6.number_input("BMI — 0 if unavailable", 0.0, 100.0, 0.0, 0.1, key="care_bmi_demo")
        st.markdown("### B. Additional risk context")
        q1,q2,q3 = st.columns(3)
        smoking = q1.selectbox("Smoking", ["Unknown", "Never", "Former", "Current"], key="care_smoking_demo")
        family = q2.selectbox("Premature CVD family history", ["Unknown", "No", "Yes"], key="care_family_demo")
        cvd_status = q3.selectbox("Established CVD", ["Unknown", "No", "Yes"], key="care_cvd_demo")
        st.markdown("### C. Clinician-selected priorities")
        priority_options = ["Glycemic control review", "Blood pressure assessment", "Lipid / LDL-C review", "Kidney risk review", "Smoking cessation support", "Lifestyle and weight counselling", "Lp(a) and inherited-risk education", "Family history discussion", "Secondary-prevention review"]
        priorities = st.multiselect("Select relevant review priorities", priority_options, key="care_priorities_demo")
        plan_notes = st.text_area("Clinician plan / rationale", height=120, key="care_notes_demo")
        follow_up = st.date_input("Planned follow-up date", value=date.today(), key="care_followup_demo")
        plan_status = st.selectbox("Plan status", ["Draft — pending clinician approval", "Reviewed and approved by clinician", "Deferred — further information needed"], key="care_status_demo")
        reviewer = st.text_input("Reviewer role (avoid personal identifiers)", key="care_reviewer_demo")
        save_plan = st.form_submit_button("Save LIPO-CARE plan", type="primary")
    if save_plan:
        st.session_state.care_plans[selected_case] = {"case_id":selected_case,"review_date":str(date.today()),"blood_pressure":bp,"hba1c_percent":hba1c or None,"ldl_value":ldl or None,"egfr":egfr or None,"uacr":uacr or None,"uacr_unit":uacr_unit,"bmi":bmi or None,"smoking":smoking,"family_history":family,"established_cvd":cvd_status,"priorities":priorities,"plan_notes":plan_notes,"follow_up_date":str(follow_up),"status":plan_status,"reviewer_role":reviewer}
        st.success("LIPO-CARE plan saved in this Streamlit session. Export a backup before closing.")
    if selected_case in st.session_state.care_plans:
        st.markdown("### Saved care plan")
        st.json(st.session_state.care_plans[selected_case])
        st.download_button("Download LIPO-CARE plan (JSON)", pd.Series(st.session_state.care_plans[selected_case]).to_json(indent=2).encode(), f"{selected_case}_LIPO_CARE.json", "application/json")
    with st.expander("Clinical safeguards and interpretation"):
        st.markdown("- Lp(a) is largely genetically determined; lifestyle changes support overall cardiovascular health but should not be represented as reliably lowering Lp(a).\n- Elevated Lp(a) is a risk-enhancing marker, not a diagnosis or a stand-alone estimate of absolute risk.\n- Review LDL-C and modifiable risk factors using current local guidelines and clinician judgment.\n- Existing CAD, stroke/TIA or heart failure requires an appropriate secondary-prevention context.\n- Family testing discussions should follow local guidance and clinician judgment.\n- This prototype does not prescribe drugs, doses or treatment targets.")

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
        st.caption("Enter only authorized, de-identified information. Use the same definitions and units as the original study dataset so future records remain comparable.")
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

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">RESEARCH PROFILE & SCIENTIFIC METHODOLOGY</div>
        <h1>About LIPO-DIAB</h1>
        <p>A retrospective clinical research project investigating Lipoprotein(a),
        Type 2 Diabetes Mellitus and cardiovascular comorbidities.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
## 1. Research title

**Lipoprotein(a) in Patients with Type 2 Diabetes Mellitus:
A Retrospective Study of Its Levels and Association with Cardiovascular Comorbidities**

## 2. Background and rationale

Lipoprotein(a) [Lp(a)] is an LDL-like lipoprotein particle containing apolipoprotein(a). Elevated Lp(a) is recognized as an important, largely genetically determined cardiovascular risk-associated factor.

Type 2 Diabetes Mellitus (T2D) is associated with an increased burden of cardiovascular and renal complications. The coexistence of diabetes, elevated Lp(a), hypertension and other comorbidities may identify clinically important patterns in hospitalized patients.

However, the relationship between Lp(a) concentrations, diabetes status and recorded cardiovascular comorbidities requires further investigation in different clinical populations.

**LIPO-DIAB** was developed as a research platform to organize patient-level clinical information, compare subgroups, explore these associations and demonstrate an explainable dual-marker assessment framework.

## 3. Research problem and knowledge gap

- The distribution of Lp(a) in patients with and without T2D deserves further clinical evaluation.
- The coexistence of elevated Lp(a), diabetes and established cardiovascular comorbidities may represent an important clinical pattern.
- Clinical datasets can be difficult to interpret without structured comparison and visualization.
- There is a need for transparent, explainable research tools that connect clinical variables with descriptive analysis.

The project addresses these questions through retrospective data analysis and a proposed rule-based research algorithm.

## 4. Research question

How are Lp(a) concentrations distributed among patients with and without T2D, and how do recorded cardiovascular complications differ across Lp(a) categories in this hospitalized cohort?

## 5. Aim

To investigate Lp(a) levels in patients with and without T2D and explore their association with recorded cardiovascular comorbidities using retrospective clinical data and a structured analytical framework.

## 6. Specific objectives

1. Describe the distribution of Lp(a) concentrations in the study cohort.
2. Compare Lp(a) levels between patients with and without T2D.
3. Categorize Lp(a) concentrations into predefined research groups.
4. Examine the distribution of hypertension, CKD, CAD, stroke/TIA and heart failure.
5. Compare clinical characteristics across selected patient subgroups.
6. Develop an explainable dual-marker algorithm using T2D status and Lp(a) categories.
7. Develop a digital platform for patient-level review, cohort comparison and visualization.
8. Propose a clinician-supervised pathway for structured cardiovascular risk-factor review.

## 7. Study design

**Study type:** Retrospective observational, cross-sectional clinical study.

**Study approach:** Quantitative descriptive and exploratory comparative analysis.

**Study population:** Hospitalized patients represented in the available clinical dataset, originating from cardiology, nephrology and neurology clinical settings.

**Study sample:** 74 patient records with recorded Lp(a) measurements and clinical information.

The project analyzes existing clinical records. It does not involve prospective patient recruitment or an intervention as part of the current retrospective dataset.

## 8. Clinical dataset and authenticity

The project uses **real patient-level clinical data**, organized into coded/de-identified records for research analysis.

The current embedded dataset contains:

- 74 clinical patient records.
- 19 patients with recorded Type 2 Diabetes Mellitus.
- 55 patients without recorded Type 2 Diabetes Mellitus.

These are clinical records, not artificially generated or simulated demonstration cases.

The available variables include:

- Age
- Sex
- Lipoprotein(a) concentration
- Type 2 Diabetes Mellitus status
- Hypertension
- Chronic kidney disease
- Advanced CKD status
- Coronary artery disease
- Stroke / transient ischemic attack
- Heart failure
- Cancer

The original dataset is retained separately from newly registered cases within the application.

**Data integrity:** The platform is designed to preserve the recorded source values. Missing or unrecorded clinical information must not automatically be interpreted as a confirmed absence of disease.

## 9. Methodology

The research process is organized into the following stages:

**Stage 1 — Clinical data collection**

Existing patient records containing Lp(a) measurements and relevant clinical information are assembled into a structured research dataset.

**Stage 2 — Data organization**

Records are coded and organized using consistent variable names and formats. Clinical characteristics and disease-status variables are structured for analysis.

**Stage 3 — Variable identification**

The principal study variables are identified:

- Main biomarker: Lp(a), measured in mg/dL.
- Main clinical grouping variable: T2D status.
- Additional clinical variables: hypertension, CKD, CAD, stroke/TIA and heart failure.

**Stage 4 — Lp(a) categorization**

For the current research framework, Lp(a) is divided into three categories:

- <30 mg/dL — Lower study category.
- 30–50 mg/dL — Intermediate study category.
- >50 mg/dL — Elevated study category.

These are the predefined analytical categories used by this project and should not be interpreted as a complete assessment of an individual's cardiovascular risk.

**Stage 5 — Descriptive statistical analysis**

The platform calculates and displays:

- Number of records.
- Mean and median Lp(a).
- Minimum and maximum values.
- Frequency and percentage distributions.
- Distribution of recorded clinical characteristics.

**Stage 6 — Comparative analysis**

Patients are compared according to:

- T2D versus non-T2D status.
- Lp(a) category.
- Combined T2D and Lp(a) categories.
- Selected cardiovascular and renal comorbidities.

**Stage 7 — Visualization**

Graphs and tables are generated to demonstrate the distribution of Lp(a), differences between selected groups and patterns of recorded clinical comorbidities.

**Stage 8 — Algorithm development**

The proposed LIPO-DIAB Dual-Marker Cardiovascular Flag is applied to combine T2D status and Lp(a) category into an explainable research output.

**Stage 9 — Clinical interpretation**

The algorithm output is reviewed alongside the available clinical history. It is not intended to replace comprehensive clinical assessment.

**Stage 10 — Research interpretation**

The findings are interpreted in the context of the study design, sample size, available variables and limitations.

## 10. Statistical analysis

The current platform uses descriptive and exploratory comparative methods.

The principal analytical measures include:

- Mean and median.
- Minimum and maximum.
- Absolute frequency.
- Relative frequency and percentages.
- Group-wise comparisons.
- Graphical distribution analysis.

Box plots, bar charts and clinical-feature comparison graphs are used to present the available data.

The current analysis is exploratory. Statistical significance testing and adjusted multivariable modelling should only be reported when the corresponding analyses have actually been performed and their assumptions assessed.

## 11. LIPO-DIAB algorithm

The project proposes the **LIPO-DIAB Dual-Marker Cardiovascular Flag (LD-CVF)**.

It combines two principal study markers:

1. Type 2 Diabetes Mellitus status.
2. Lipoprotein(a) concentration category.

The framework produces an explainable marker-priority output and provides prompts for further clinical review.

The algorithm is designed to demonstrate how two clinical markers can be organized into a transparent research assessment.

It is a proposed, hypothesis-generating research framework. It is not a validated cardiovascular prediction score and does not calculate an individual's probability of future cardiovascular events.

## 12. Digital research platform

The LIPO-DIAB website was developed using Python and Streamlit.

Its principal modules include:

- **Overview:** General study dashboard and summary.
- **Research Dataset:** Structured access to the embedded research records.
- **LIPO-DIAB Algorithm:** Rule-based dual-marker assessment.
- **Cohort Comparisons:** Individual case comparisons, subgroup analysis and graphical outputs.
- **Doctor Portal:** Anonymized case review and documentation of clinician-supervised assessments.
- **LIPO-CARE:** Proposed clinical review, education and follow-up pathway.
- **Register New Case:** Entry of additional coded research records.
- **About & Methods:** Research protocol, methodology and project information.

The platform serves as a research and educational tool for organizing and exploring clinical information.

## 13. Proposed clinical application — LIPO-CARE

LIPO-CARE stands for:

**Lipoprotein(a)-Informed Cardiovascular Assessment, Review and Education.**

It is a proposed clinical follow-up framework intended to connect the research findings with structured clinical review.

Its proposed components include:

1. Verification of Lp(a), diabetes status and existing comorbidities.
2. Comprehensive cardiovascular and renal risk-factor assessment.
3. Review of blood pressure, glycemic status and lipid profile where available.
4. Clinician-led interpretation of the patient's overall clinical profile.
5. Patient education and shared decision-making.
6. Documentation and appropriate follow-up planning.

LIPO-CARE is a proposed framework, not a validated treatment guideline or an automated treatment recommendation system.

## 14. Expected research contribution

The project aims to contribute:

- A structured analysis of Lp(a) in patients with and without T2D.
- A clearer understanding of recorded clinical comorbidity patterns in the study cohort.
- An explainable dual-marker research algorithm.
- A digital platform for interactive clinical dataset exploration.
- A proposed pathway connecting research observations with clinician-supervised assessment.

## 15. Limitations

- The current sample consists of 74 patient records.
- The T2D subgroup contains 19 patients.
- The dataset represents a hospitalized clinical population and may not reflect the general population.
- The retrospective cross-sectional design cannot establish causality or temporal relationships.
- HbA1c, BMI, waist circumference, smoking status, lipid measurements and detailed kidney parameters are not consistently available.
- Potential confounding factors cannot be robustly adjusted using the currently available variables.
- The current algorithm has not undergone independent clinical validation.
- The platform does not generate validated individual future-event probabilities.

## 16. Future directions

Further development may include:

- Expansion of the dataset following appropriate institutional authorization.
- Prospective clinical data collection.
- Inclusion of HbA1c, lipid profile, blood pressure and renal function parameters.
- More detailed statistical analysis and adjustment for confounding factors.
- External validation of the proposed algorithm.
- Evaluation of the proposed LIPO-CARE pathway in an appropriate clinical setting.
- Development of a secure, institutionally approved clinical research platform.

## 17. Ethics, confidentiality and data protection

The project uses coded/de-identified patient-level clinical information.

Patient confidentiality must be maintained. Direct identifiers must not be entered into the public-facing research application.

Access, storage, analysis and any external sharing of clinical data must comply with applicable institutional policies, ethics committee requirements and data-protection regulations.

The presence of de-identified data does not itself establish ethics approval or permission for public release. The repository should remain private unless the appropriate institutional authorization permits otherwise.

## 18. Researcher

**SHAH PEERZADA FURQAN AHMAD**

Student, 3rd Course

Asfendiyarov Kazakh National Medical University

E-mail: shahfurqan008@gmail.com

Instagram: _furqan_1

## 19. Supervisor

**Kulman Nyssanbayeva, MD, PhD**

E-mail: nysanbayeva.k@kaznmu.kz

    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div style="text-align:center; padding:18px 8px;">
        <h3 style="margin-bottom:6px;">LIPO-DIAB</h3>
        <p style="margin:0;">
        Research and teaching prototype · Clinical data analysis ·
        Explainable research framework
        </p>
        <p style="font-size:12px; opacity:0.7; margin-top:10px;">
        Not intended for diagnosis, treatment selection or individual
        future-event prediction.
        </p>
    </div>
    """, unsafe_allow_html=True)
