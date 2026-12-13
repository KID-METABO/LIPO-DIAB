import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# LIPO-DIAB | Retrospective research prototype
# The anonymized 74-record appendix is embedded below so it is retained with this code.
# IMPORTANT: Keep this repository PRIVATE unless institutional ethics approval explicitly
# authorizes public release of these patient-level health data.

PATIENTS = [
    {
        "id": "Pt 1",
        "sex": "F",
        "age": 51,
        "lpa_mg_dl": 97.7,
        "hypertension": True,
        "t2d": True,
        "ckd": True,
        "ckd_45": False,
        "cad": True,
        "stroke_tia": False,
        "heart_failure": False,
        "cancer": False,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Pt 2",
        "sex": "F",
        "age": 63,
        "lpa_mg_dl": 94.3,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 3",
        "sex": "M",
        "age": 61,
        "lpa_mg_dl": 93.0,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": true,
        "cad": true,
        "stroke_tia": true,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4b"
    },
    {
        "id": "Pt 5",
        "sex": "F",
        "age": 77,
        "lpa_mg_dl": 79.1,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Pt 10",
        "sex": "M",
        "age": 76,
        "lpa_mg_dl": 66.7,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 11",
        "sex": "M",
        "age": 68,
        "lpa_mg_dl": 66.5,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Pt 14",
        "sex": "F",
        "age": 64,
        "lpa_mg_dl": 64.2,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": true,
        "cad": true,
        "stroke_tia": true,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4b"
    },
    {
        "id": "Pt 16",
        "sex": "M",
        "age": 67,
        "lpa_mg_dl": 62.5,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 18",
        "sex": "F",
        "age": 84,
        "lpa_mg_dl": 57.3,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": true,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4b"
    },
    {
        "id": "Pt 20",
        "sex": "F",
        "age": 74,
        "lpa_mg_dl": 53.0,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": true,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Pt 21",
        "sex": "M",
        "age": 51,
        "lpa_mg_dl": 52.2,
        "hypertension": false,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "0–1"
    },
    {
        "id": "Pt 23",
        "sex": "F",
        "age": 79,
        "lpa_mg_dl": 46.3,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 24",
        "sex": "F",
        "age": 61,
        "lpa_mg_dl": 45.3,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 25",
        "sex": "F",
        "age": 51,
        "lpa_mg_dl": 45.0,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": true,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Pt 26",
        "sex": "M",
        "age": 56,
        "lpa_mg_dl": 44.6,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 28",
        "sex": "F",
        "age": 64,
        "lpa_mg_dl": 39.5,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 29",
        "sex": "F",
        "age": 47,
        "lpa_mg_dl": 39.0,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Pt 30",
        "sex": "F",
        "age": 66,
        "lpa_mg_dl": 38.9,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": true,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Pt 31",
        "sex": "M",
        "age": 75,
        "lpa_mg_dl": 34.9,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 32",
        "sex": "F",
        "age": 67,
        "lpa_mg_dl": 33.7,
        "hypertension": true,
        "t2d": true,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Pt 33",
        "sex": "F",
        "age": 76,
        "lpa_mg_dl": 33.1,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": true,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Pt 34",
        "sex": "M",
        "age": 70,
        "lpa_mg_dl": 32.4,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 1",
        "sex": "M",
        "age": 58,
        "lpa_mg_dl": 28.6,
        "hypertension": false,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "0–1"
    },
    {
        "id": "Ctrl 2",
        "sex": "M",
        "age": 45,
        "lpa_mg_dl": 26.7,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 3",
        "sex": "M",
        "age": 64,
        "lpa_mg_dl": 25.4,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 4",
        "sex": "F",
        "age": 54,
        "lpa_mg_dl": 25.3,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 5",
        "sex": "F",
        "age": 71,
        "lpa_mg_dl": 24.5,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 6",
        "sex": "M",
        "age": 78,
        "lpa_mg_dl": 24.4,
        "hypertension": false,
        "t2d": true,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 7",
        "sex": "M",
        "age": 63,
        "lpa_mg_dl": 22.4,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": true,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 8",
        "sex": "F",
        "age": 73,
        "lpa_mg_dl": 21.6,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 9",
        "sex": "F",
        "age": 69,
        "lpa_mg_dl": 20.8,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 10",
        "sex": "M",
        "age": 69,
        "lpa_mg_dl": 20.5,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": true,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 11",
        "sex": "M",
        "age": 42,
        "lpa_mg_dl": 20.2,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 12",
        "sex": "M",
        "age": 67,
        "lpa_mg_dl": 19.4,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 13",
        "sex": "M",
        "age": 62,
        "lpa_mg_dl": 19.2,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 14",
        "sex": "F",
        "age": 65,
        "lpa_mg_dl": 18.9,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 15",
        "sex": "F",
        "age": 47,
        "lpa_mg_dl": 18.5,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 16",
        "sex": "M",
        "age": 45,
        "lpa_mg_dl": 18.0,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": true,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 17",
        "sex": "F",
        "age": 67,
        "lpa_mg_dl": 17.7,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 18",
        "sex": "M",
        "age": 45,
        "lpa_mg_dl": 17.6,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": true,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 19",
        "sex": "M",
        "age": 69,
        "lpa_mg_dl": 17.3,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 20",
        "sex": "M",
        "age": 54,
        "lpa_mg_dl": 15.3,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 21",
        "sex": "M",
        "age": 55,
        "lpa_mg_dl": 15.0,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 22",
        "sex": "F",
        "age": 72,
        "lpa_mg_dl": 14.3,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": true,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 23",
        "sex": "M",
        "age": 54,
        "lpa_mg_dl": 13.9,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 24",
        "sex": "F",
        "age": 74,
        "lpa_mg_dl": 13.8,
        "hypertension": false,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "0–1"
    },
    {
        "id": "Ctrl 25",
        "sex": "M",
        "age": 54,
        "lpa_mg_dl": 12.7,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": true,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 26",
        "sex": "F",
        "age": 60,
        "lpa_mg_dl": 12.3,
        "hypertension": false,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "0–1"
    },
    {
        "id": "Ctrl 27",
        "sex": "F",
        "age": 58,
        "lpa_mg_dl": 11.4,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 28",
        "sex": "M",
        "age": 53,
        "lpa_mg_dl": 10.8,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 29",
        "sex": "F",
        "age": 55,
        "lpa_mg_dl": 10.1,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 30",
        "sex": "F",
        "age": 41,
        "lpa_mg_dl": 10.0,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 31",
        "sex": "F",
        "age": 55,
        "lpa_mg_dl": 9.9,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 32",
        "sex": "F",
        "age": 48,
        "lpa_mg_dl": 9.8,
        "hypertension": false,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "0–1"
    },
    {
        "id": "Ctrl 33",
        "sex": "F",
        "age": 47,
        "lpa_mg_dl": 9.2,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 34",
        "sex": "F",
        "age": 55,
        "lpa_mg_dl": 8.1,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 35",
        "sex": "F",
        "age": 64,
        "lpa_mg_dl": 8.0,
        "hypertension": false,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "0–1"
    },
    {
        "id": "Ctrl 36",
        "sex": "M",
        "age": 70,
        "lpa_mg_dl": 7.2,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 37",
        "sex": "M",
        "age": 57,
        "lpa_mg_dl": 6.8,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 38",
        "sex": "F",
        "age": 50,
        "lpa_mg_dl": 6.7,
        "hypertension": true,
        "t2d": true,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": true,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 39",
        "sex": "F",
        "age": 71,
        "lpa_mg_dl": 6.7,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 40",
        "sex": "M",
        "age": 70,
        "lpa_mg_dl": 6.4,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 41",
        "sex": "F",
        "age": 41,
        "lpa_mg_dl": 6.2,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 42",
        "sex": "F",
        "age": 51,
        "lpa_mg_dl": 5.4,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 43",
        "sex": "M",
        "age": 48,
        "lpa_mg_dl": 5.1,
        "hypertension": false,
        "t2d": true,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 44",
        "sex": "M",
        "age": 77,
        "lpa_mg_dl": 5.0,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 45",
        "sex": "F",
        "age": 49,
        "lpa_mg_dl": 4.5,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 46",
        "sex": "F",
        "age": 68,
        "lpa_mg_dl": 3.7,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": true,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4b"
    },
    {
        "id": "Ctrl 47",
        "sex": "M",
        "age": 74,
        "lpa_mg_dl": 3.5,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 48",
        "sex": "F",
        "age": 53,
        "lpa_mg_dl": 3.2,
        "hypertension": true,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 49",
        "sex": "M",
        "age": 85,
        "lpa_mg_dl": 3.2,
        "hypertension": false,
        "t2d": false,
        "ckd": false,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    },
    {
        "id": "Ctrl 50",
        "sex": "M",
        "age": 74,
        "lpa_mg_dl": 3.0,
        "hypertension": false,
        "t2d": true,
        "ckd": true,
        "ckd_45": true,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "3"
    },
    {
        "id": "Ctrl 51",
        "sex": "F",
        "age": 66,
        "lpa_mg_dl": 1.6,
        "hypertension": false,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": false,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": true,
        "source_ckm_stage_not_used": "2"
    },
    {
        "id": "Ctrl 52",
        "sex": "F",
        "age": 69,
        "lpa_mg_dl": 1.4,
        "hypertension": true,
        "t2d": false,
        "ckd": true,
        "ckd_45": false,
        "cad": true,
        "stroke_tia": false,
        "heart_failure": false,
        "cancer": false,
        "source_ckm_stage_not_used": "4a"
    }
]

st.set_page_config(
    page_title="LIPO-DIAB | Lp(a) & Diabetes",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#17324D"
TEAL = "#19A7A0"
PALE = "#EAF3F5"

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #F5F8FB; }
    [data-testid="stSidebar"] { background: #FFFFFF; border-right: 1px solid #E6EDF2; }
    [data-testid="stSidebar"] h1 { color: #17324D; }
    .hero {
        background: linear-gradient(120deg, #17324D 0%, #205B70 100%);
        padding: 28px 30px; border-radius: 18px; color: white; margin-bottom: 20px;
    }
    .hero h1 { color: white; font-size: 2.15rem; margin: 0 0 5px 0; }
    .hero p { color: #DCEAF0; margin: 0; font-size: 1rem; }
    .metric-card {
        background: white; padding: 18px 20px; border-radius: 15px;
        border: 1px solid #E6EDF2; box-shadow: 0 2px 10px rgba(23,50,77,.04);
    }
    .metric-label { color: #718096; font-size: .88rem; }
    .metric-value { color: #17324D; font-size: 2rem; font-weight: 700; }
    .metric-note { color: #718096; font-size: .78rem; }
    .section-card {
        background: white; padding: 20px; border-radius: 15px;
        border: 1px solid #E6EDF2; margin-bottom: 14px;
    }
    .small-muted { color: #6B7C8F; font-size: .85rem; }
    div[data-testid="stMetric"] {
        background: white; padding: 14px; border: 1px solid #E6EDF2;
        border-radius: 14px;
    }
    .stButton>button { border-radius: 10px; font-weight: 600; }
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

df = pd.DataFrame(PATIENTS)

# New cases are held in Streamlit session state during the session.
# To preserve them permanently, export the registry and merge the new entries
# into PATIENTS in app.py (or connect an approved persistent database).
if "new_cases" not in st.session_state:
    st.session_state.new_cases = []

def all_cases_df():
    base = pd.DataFrame(PATIENTS)
    extra = pd.DataFrame(st.session_state.new_cases)
    if not extra.empty:
        return pd.concat([base, extra], ignore_index=True)
    return base

# Exact category boundaries: <30, 30–50 inclusive, and >50 mg/dL.
df["lpa_group"] = df["lpa_mg_dl"].apply(
    lambda x: "Below 30" if x < 30 else ("30–50" if x <= 50 else "Above 50")
)
def lpa_category(value):
    if value < 30:
        return "Lower range (<30 mg/dL)"
    elif value <= 50:
        return "Intermediate range (30–50 mg/dL)"
    return "Elevated range (>50 mg/dL)"

def lpa_color(category):
    if category.startswith("Lower"):
        return "🟢"
    if category.startswith("Intermediate"):
        return "🟠"
    return "🔴"

def pct(n, d):
    return f"{(100*n/d):.1f}%" if d else "—"

# Sidebar navigation
with st.sidebar:
    st.markdown("# 🫀 LIPO-DIAB")
    st.caption("Lipoprotein(a) & Type 2 Diabetes")
    st.markdown("---")
    page = st.radio(
        "NAVIGATE",
        ["🏠 Home", "🧭 Working Algorithm", "📝 Case Registration", "🗂 Case Registry",
         "🧮 Lp(a) Calculator", "📈 Risk Assessment Demo", "📊 Research Findings", "ℹ️ About the Research"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.caption("RESEARCH DATASET")
    st.markdown(f"**{len(df)}** source records")
    st.markdown(f"**{int(df.t2d.sum())}** with type 2 diabetes")
    st.markdown(f"**{len(st.session_state.new_cases)}** newly registered this session")
    st.markdown("---")
    st.caption("Educational research prototype. Not for clinical decisions.")

total = len(df)
t2d_df = df[df["t2d"]]
t2d_n = len(t2d_df)
elevated = int((df["lpa_mg_dl"] > 50).sum())
above30 = int((df["lpa_mg_dl"] >= 30).sum())

if page == "🏠 Home":
    st.markdown(f"""
    <div class="hero">
      <h1>LIPO-DIAB</h1>
      <p>Exploring Lipoprotein(a) in the context of Type 2 Diabetes Mellitus</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Research overview")
    st.write("A retrospective exploratory study of Lp(a) measurements and recorded clinical characteristics, with a focused analysis of the type 2 diabetes subgroup.")
    c1, c2, c3, c4 = st.columns(4)
    for col, label, value, note in [
        (c1, "Clinical records", total, "Matched records in source appendix"),
        (c2, "Type 2 diabetes", t2d_n, "Diabetes subgroup"),
        (c3, "Lp(a) ≥30 mg/dL", above30, pct(above30,total)+" of cohort"),
        (c4, "Lp(a) >50 mg/dL", elevated, pct(elevated,total)+" of cohort"),
    ]:
        with col:
            st.markdown(f"""<div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div></div>""", unsafe_allow_html=True)

    st.markdown("### Explore the platform")
    a,b,c = st.columns(3)
    with a:
        st.markdown('<div class="section-card"><h4>🧭 Working algorithm</h4><p class="small-muted">A transparent rule-based interpretation of Lp(a), diabetes status and recorded cardiovascular history.</p></div>', unsafe_allow_html=True)
    with b:
        st.markdown('<div class="section-card"><h4>🧮 Lp(a) calculator</h4><p class="small-muted">Enter an Lp(a) result to view its category and contextual explanation.</p></div>', unsafe_allow_html=True)
    with c:
        st.markdown('<div class="section-card"><h4>📊 Research findings</h4><p class="small-muted">Explore cohort distributions and the diabetes subgroup descriptively.</p></div>', unsafe_allow_html=True)

    st.info("The dataset is a hospitalized mixed-specialty cohort, not a diabetes-centre cohort. Only 19 of the 74 records are marked as having type 2 diabetes.")
    st.caption("Source: anonymized 74-patient appendix supplied for this research project. Verify all figures against primary records before academic submission.")

elif page == "🧭 Working Algorithm":
    st.title("🧭 Working Algorithm")
    st.caption("Rule-based educational workflow — not a diagnostic or validated cardiovascular risk score.")
    st.markdown("#### Step 1 · Establish diabetes status")
    diabetes = st.radio("Does the patient have type 2 diabetes?", ["Yes", "No", "Unknown"], horizontal=True)
    st.markdown("#### Step 2 · Enter Lp(a)")
    value = st.number_input("Lp(a) concentration (mg/dL)", min_value=0.0, max_value=500.0, value=30.0, step=0.5)
    category = lpa_category(value)
    st.markdown("#### Step 3 · Record known cardiovascular disease")
    cvd = st.multiselect("Known clinical history", ["Coronary artery disease / myocardial infarction", "Stroke / TIA", "Heart failure"])
    st.markdown("#### Step 4 · Interpretation")
    st.markdown(f"### {lpa_color(category)} {category}")
    if diabetes == "Yes" and value > 50:
        st.warning("Type 2 diabetes is present and Lp(a) is in the elevated range. This combination supports clinician review of the patient's overall cardiovascular risk factors and lipid management.")
    elif diabetes == "Yes" and value >= 30:
        st.warning("Type 2 diabetes is present and Lp(a) is in the intermediate range. Interpret alongside the full clinical profile.")
    elif diabetes == "Yes":
        st.success("Type 2 diabetes is present; this Lp(a) result is below 30 mg/dL. A lower Lp(a) result does not remove the cardiovascular risk associated with diabetes.")
    else:
        st.info("Interpret Lp(a) as one risk marker in the context of the full clinical history.")
    if cvd:
        st.write("Recorded cardiovascular history:", ", ".join(cvd))
    st.markdown("---")
    st.markdown("**Algorithm output:** Lp(a) category + diabetes context + recorded cardiovascular history.")
    st.caption("Thresholds shown in mg/dL: <30 lower range; 30–50 intermediate/grey zone; >50 elevated range. Do not mathematically convert mg/dL to nmol/L using a fixed factor. Lp(a) alone does not make a treatment decision.")


elif page == "📝 Case Registration":
    st.title("📝 Case Registration")
    st.caption("Register a new anonymized case. The next available ID begins at CASE-075.")
    current_cases = all_cases_df()
    next_number = 75
    existing_ids = set(current_cases["id"].astype(str))
    while f"CASE-{next_number:03d}" in existing_ids:
        next_number += 1
    st.markdown(f"### Next case number: `CASE-{next_number:03d}`")
    with st.form("new_case_form", clear_on_submit=True):
        left, right = st.columns(2)
        with left:
            age = st.number_input("Age (years)", min_value=18, max_value=110, value=45)
            sex = st.selectbox("Sex", ["Female", "Male", "Not recorded"])
            lpa = st.number_input("Lp(a) (mg/dL)", min_value=0.0, max_value=500.0, value=30.0, step=0.1)
            t2d = st.selectbox("Type 2 diabetes", ["Yes", "No", "Unknown"])
            hypertension = st.checkbox("Hypertension")
            ckd = st.checkbox("Chronic kidney disease")
        with right:
            cad = st.checkbox("Coronary artery disease")
            stroke = st.checkbox("Stroke / TIA")
            hf = st.checkbox("Heart failure")
            ckd45 = st.checkbox("Advanced CKD (stage 4–5)")
            cancer = st.checkbox("Cancer")
        consent_ack = st.checkbox("I confirm this record is anonymized and authorized for this research workspace.")
        submitted = st.form_submit_button("➕ Register case", type="primary")
        if submitted:
            if not consent_ack:
                st.error("Please confirm anonymization and authorization before registering.")
            else:
                new_record = {
                    "id": f"CASE-{next_number:03d}",
                    "sex": sex,
                    "age": int(age),
                    "lpa_mg_dl": float(lpa),
                    "hypertension": bool(hypertension),
                    "t2d": t2d == "Yes",
                    "ckd": bool(ckd),
                    "ckd_45": bool(ckd45),
                    "cad": bool(cad),
                    "stroke_tia": bool(stroke),
                    "heart_failure": bool(hf),
                    "cancer": bool(cancer),
                    "newly_registered": True,
                    "registration_date": datetime.now().strftime("%Y-%m-%d"),
                }
                st.session_state.new_cases.append(new_record)
                st.success(f"{new_record['id']} registered for this session.")
                st.info("For permanent retention, download the updated registry and merge the new record into PATIENTS in app.py, then commit the change to GitHub.")
    st.markdown("---")
    st.markdown("**Persistence note:** the original 74 records are embedded in app.py. New form entries are kept in session state and can be exported; they do not automatically rewrite the GitHub source code.")

elif page == "🗂 Case Registry":
    st.title("🗂 Case Registry")
    st.caption("Anonymized records embedded in this app's Python source.")
    f1, f2, f3 = st.columns(3)
    with f1:
        diabetes_filter = st.selectbox("Diabetes status", ["All", "T2D yes", "T2D no"])
    with f2:
        group_filter = st.selectbox("Lp(a) group", ["All", "<30 mg/dL", "30–50 mg/dL", ">50 mg/dL"])
    with f3:
        search = st.text_input("Search anonymized ID", placeholder="e.g. Pt 3")
    view = all_cases_df().copy()
    if diabetes_filter == "T2D yes":
        view = view[view.t2d]
    elif diabetes_filter == "T2D no":
        view = view[~view.t2d]
    if group_filter == "<30 mg/dL":
        view = view[view.lpa_mg_dl < 30]
    elif group_filter == "30–50 mg/dL":
        view = view[(view.lpa_mg_dl >= 30) & (view.lpa_mg_dl <= 50)]
    elif group_filter == ">50 mg/dL":
        view = view[view.lpa_mg_dl > 50]
    if search:
        view = view[view.id.str.contains(search, case=False, na=False)]
    display = view[["id","sex","age","lpa_mg_dl","hypertension","t2d","ckd","cad","stroke_tia","heart_failure"]].copy()
    display.columns = ["Case ID","Sex","Age","Lp(a) mg/dL","Hypertension","T2D","CKD","CAD","Stroke/TIA","Heart failure"]
    st.metric("Records shown", len(display))
    st.dataframe(display, use_container_width=True, hide_index=True)
    with st.expander("View complete embedded dataset"):
        st.dataframe(view, use_container_width=True, hide_index=True)
    st.download_button("Download filtered table (CSV)", display.to_csv(index=False).encode("utf-8"), "lipo_diab_filtered_cases.csv", "text/csv")
    st.caption("Do not publish patient-level records without documented institutional authorization and ethics approval.")

elif page == "🧮 Lp(a) Calculator":
    st.title("🧮 Lp(a) Calculator")
    st.write("Enter a laboratory result in **mg/dL**. The calculator classifies the result using the study's stated thresholds.")
    x, y = st.columns([1,1])
    with x:
        val = st.number_input("Lp(a) result (mg/dL)", min_value=0.0, max_value=500.0, value=42.0, step=0.1)
        units_note = st.selectbox("Patient context", ["Type 2 diabetes", "No diabetes", "Diabetes status unknown"])
    with y:
        cat = lpa_category(val)
        st.markdown(f"<div class='metric-card'><div class='metric-label'>Interpretation</div><div class='metric-value'>{lpa_color(cat)}</div><h3>{cat}</h3><p class='metric-note'>Based on mg/dL thresholds</p></div>", unsafe_allow_html=True)
    if val < 30:
        st.success("Below 30 mg/dL: lower Lp(a) range in this classification.")
    elif val <= 50:
        st.warning("30–50 mg/dL: intermediate or grey zone. Interpret with the complete clinical picture.")
    else:
        st.error("Above 50 mg/dL: elevated Lp(a) range; consider it as an additional risk marker during clinician-led assessment.")
    st.info(f"Patient context selected: {units_note}. This calculator does not calculate an absolute cardiovascular risk or recommend medication.")
    st.caption("Do not convert between mg/dL and nmol/L using a universal conversion factor; assay and apo(a) isoform variation make fixed conversion unreliable.")


elif page == "📈 Risk Assessment Demo":
    st.title("📈 Diabetes & Cardiovascular Risk Assessment Demo")
    st.caption("Transparent educational flags — not a validated prediction model and not a substitute for clinical assessment.")
    st.markdown("### A. Diabetes-related assessment")
    st.write("Enter available clinical measurements. This section flags values that may warrant clinical review; it does not diagnose diabetes.")
    a, b, c = st.columns(3)
    with a:
        known_diabetes = st.selectbox("Known type 2 diabetes?", ["No", "Yes", "Unknown"], key="risk_known_dm")
        fasting_glucose = st.number_input("Fasting plasma glucose (mg/dL)", min_value=0.0, max_value=600.0, value=0.0, step=1.0, help="Enter 0 if unavailable.")
    with b:
        hba1c = st.number_input("HbA1c (%)", min_value=0.0, max_value=25.0, value=0.0, step=0.1, help="Enter 0 if unavailable.")
        age_risk = st.number_input("Age (years)", min_value=18, max_value=110, value=45, key="risk_age")
    with c:
        bmi = st.number_input("BMI (kg/m²)", min_value=0.0, max_value=80.0, value=0.0, step=0.1, help="Enter 0 if unavailable.")
        family_history = st.selectbox("Family history of diabetes", ["Unknown", "No", "Yes"])

    if known_diabetes == "Yes":
        st.success("Known diabetes recorded. This is a known diagnosis, not a prediction.")
    elif hba1c >= 6.5 or fasting_glucose >= 126:
        st.warning("One or more entered values are in a diabetes-range threshold. This is a screening flag only; diagnosis requires appropriate confirmatory clinical testing unless unequivocal hyperglycemia is present.")
    elif (5.7 <= hba1c < 6.5) or (100 <= fasting_glucose < 126):
        st.warning("One or more entered values are in a commonly used prediabetes-range threshold. Clinical confirmation and interpretation are required.")
    elif hba1c > 0 or fasting_glucose > 0:
        st.info("Entered glucose measurements do not cross the displayed diabetes/prediabetes screening thresholds. This does not rule out diabetes.")
    else:
        st.info("Enter HbA1c or fasting glucose to see screening flags. Missing values are not treated as normal.")

    st.markdown("---")
    st.markdown("### B. Cardiovascular complication risk-factor profile")
    st.write("This summarizes risk markers and established disease history. It does not generate an individual probability.")
    lpa_input = st.number_input("Lp(a) (mg/dL)", min_value=0.0, max_value=500.0, value=30.0, step=0.1, key="risk_lpa")
    hypertension_input = st.checkbox("Hypertension", key="risk_htn")
    ckd_input = st.checkbox("Chronic kidney disease", key="risk_ckd")
    smoking = st.checkbox("Current smoking", key="risk_smoking")
    known_cvd = st.multiselect("Known cardiovascular disease", ["Coronary artery disease / myocardial infarction", "Stroke / TIA", "Heart failure", "Peripheral arterial disease"])
    flags = []
    if lpa_input > 50: flags.append("Lp(a) above 50 mg/dL")
    elif lpa_input >= 30: flags.append("Lp(a) in the 30–50 mg/dL intermediate range")
    if known_diabetes == "Yes": flags.append("Known type 2 diabetes")
    if hypertension_input: flags.append("Hypertension")
    if ckd_input: flags.append("Chronic kidney disease")
    if smoking: flags.append("Current smoking")
    if age_risk >= 60: flags.append("Age 60 years or older")
    if known_cvd: flags.append("Established cardiovascular disease: " + ", ".join(known_cvd))
    st.markdown("#### Assessment summary")
    if flags:
        for item in flags:
            st.markdown(f"- ⚠️ {item}")
    else:
        st.info("No risk-factor flags selected or entered. Missing information and unmeasured factors may still matter.")
    st.warning("This is a risk-factor checklist, not a validated cardiovascular risk calculator. It does not predict whether a complication will occur, estimate a percentage, or recommend treatment. Clinical assessment should use an appropriate validated tool and local guidance.")

elif page == "📊 Research Findings":
    st.title("📊 Research Findings")
    st.caption("Descriptive summaries of the 74-record appendix. These are not causal findings.")
    lpa_counts = df["lpa_group"].value_counts().reindex(["Below 30","30–50","Above 50"]).fillna(0)
    a,b = st.columns(2)
    with a:
        fig = px.bar(x=lpa_counts.index, y=lpa_counts.values, labels={"x":"Lp(a) category","y":"Number of patients"}, title="Lp(a) distribution in 74 records")
        fig.update_layout(showlegend=False, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        t2d_counts = pd.Series({"T2D": int(df.t2d.sum()), "No recorded T2D": int((~df.t2d).sum())})
        fig2 = px.pie(names=t2d_counts.index, values=t2d_counts.values, hole=.58, title="Diabetes status in the cohort")
        fig2.update_layout(paper_bgcolor="white")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Lp(a) categories by diabetes status")
    cross = pd.crosstab(df["lpa_group"], df["t2d"]).rename(columns={False:"No T2D", True:"T2D"})
    st.dataframe(cross, use_container_width=True)
    st.markdown("### Cardiovascular comorbidities in the diabetes subgroup")
    if t2d_n:
        outcomes = ["hypertension","ckd","cad","stroke_tia","heart_failure"]
        labels = ["Hypertension","CKD","CAD","Stroke/TIA","Heart failure"]
        counts = [int(t2d_df[c].sum()) for c in outcomes]
        fig3 = px.bar(x=labels, y=counts, labels={"x":"Recorded condition","y":"Number of T2D patients"}, title="Recorded comorbidities among 19 T2D patients")
        fig3.update_layout(showlegend=False, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig3, use_container_width=True)

    st.markdown("### Compare Lp(a) values by diabetes status")
    fig4 = px.box(df, x=df["t2d"].map({True:"T2D", False:"No recorded T2D"}), y="lpa_mg_dl",
                  points="all", labels={"x":"Diabetes status","lpa_mg_dl":"Lp(a) (mg/dL)"},
                  title="Individual Lp(a) values by diabetes status")
    fig4.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig4, use_container_width=True)

    st.markdown("### Cardiovascular comorbidity prevalence by Lp(a) category")
    outcomes = ["hypertension", "ckd", "cad", "stroke_tia", "heart_failure"]
    outcome_labels = {"hypertension":"Hypertension", "ckd":"CKD", "cad":"CAD",
                      "stroke_tia":"Stroke/TIA", "heart_failure":"Heart failure"}
    comp_rows = []
    for grp in ["Below 30", "30–50", "Above 50"]:
        subset = df[df["lpa_group"] == grp]
        for col in outcomes:
            comp_rows.append({"Lp(a) category":grp, "Comorbidity":outcome_labels[col],
                              "Prevalence (%)": round(100*subset[col].mean(),1) if len(subset) else 0,
                              "n":len(subset)})
    comp_df = pd.DataFrame(comp_rows)
    fig5 = px.bar(comp_df, x="Comorbidity", y="Prevalence (%)", color="Lp(a) category",
                  barmode="group", title="Recorded comorbidities across Lp(a) categories",
                  hover_data=["n"])
    fig5.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig5, use_container_width=True)

    st.markdown("### Diabetes subgroup: Lp(a) category comparison")
    if t2d_n:
        t2d_counts = t2d_df["lpa_group"].value_counts().reindex(["Below 30","30–50","Above 50"]).fillna(0)
        st.bar_chart(t2d_counts)
        st.caption("Counts shown for the 19 patients with recorded type 2 diabetes.")

    st.warning("The diabetes subgroup contains only 19 patients. Treat subgroup comparisons as exploratory; do not infer causality or claim predictive performance.")
    st.caption("Figures are recalculated from the embedded appendix. They should be independently checked against source records before publication.")

elif page == "ℹ️ About the Research":
    st.title("ℹ️ About the Research")
    st.markdown("### Research question")
    st.write("How are Lp(a) levels distributed in this hospitalized cohort, and what patterns are observed among patients with type 2 diabetes and recorded cardiovascular comorbidities?")
    st.markdown("### Dataset")
    st.write("The source document describes 74 patients with matched Lp(a) and clinical information, drawn from cardiology, nephrology and neurology services. Nineteen are recorded as having type 2 diabetes. The wider laboratory register included additional measurements without matched clinical records.")
    st.markdown("### Study design")
    st.write("Retrospective, cross-sectional, observational pilot analysis. The app is a research/teaching demonstration, not a clinical decision system.")
    st.markdown("### Limitations")
    st.markdown("""
    - Small diabetes subgroup (n=19).
    - Hospital-based sample; not representative of the general population or all people with diabetes.
    - Several clinical and laboratory variables are missing.
    - Cross-sectional data cannot establish causation or direction of association.
    - No predictive model or independent clinical validation has been performed.
    """)
    st.markdown("### Data protection")
    st.error("This app contains patient-level health information from an anonymized source appendix. Keep the GitHub repository private and do not deploy a publicly accessible patient registry unless your institution has explicitly approved that disclosure.")
    st.caption("Research interpretation and clinical decisions remain the responsibility of qualified clinicians.")

st.markdown("---")
st.caption("LIPO-DIAB · Research prototype · Risk flags are educational only; they do not predict outcomes or make clinical decisions.")
