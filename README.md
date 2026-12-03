# การเปรียบเทียบการดูดซับเสียงของแผ่น MPP จาก PP Resin และ Recycled PP

โปรเจกต์นี้เปรียบเทียบการดูดซับเสียงของแผ่นเจาะรูขนาดเล็ก (Micro-Perforated Panel หรือ MPP) ที่ผลิตจากพอลิโพรพิลีนใหม่ (PP Resin หรือ Virgin PP) กับพอลิโพรพิลีนรีไซเคิล (Recycled PP) โดยใช้สัมประสิทธิ์การดูดซับเสียงตามความถี่ `α(f)` เป็นตัวชี้วัด

## ขอบเขตการทดลอง

- เปรียบเทียบกราฟ `α(f)` ของชิ้นงานทั้งสองในช่วงความถี่ที่แล็บยืนยันว่าใช้ได้ทั้งคู่ และระบุเงื่อนไขติดตั้งควบคู่กับกราฟ
- ใบรายงานแล็บยืนยันว่าผลทดสอบเดิมเป็น `α(f)` ตาม ISO 10534-2 และระบุจำนวนชิ้นทดสอบรวม 12 ชิ้น ตามข้อมูลการติดตั้งที่แจ้งไว้ ชิ้นงานวางชิดผนังแข็งโดยไม่ได้กำหนดระยะช่องอากาศด้านหลัง (Air Gap) รอยนูนจากการกลึงอาจทำให้เกิดช่องว่างเฉพาะจุด ใบรายงานไม่ได้ระบุระยะช่องอากาศ
- หากวัดซ้ำเพื่อศึกษาผลของชนิด PP ให้กำหนด Air Gap เท่ากันทั้งคู่และควบคุมความหนาแผ่น ขนาด จำนวนและการจัดวางรู รวมถึงวิธีติดตั้ง บันทึกขนาดที่วัดได้จริงหลังผลิต

## 🗂️ Project Structure

```
├── README.md               <- Project description and setup guide
├── data
│   ├── external            <- Data from third party sources
│   ├── interim             <- Intermediate data that has been transformed
│   ├── processed           <- The final, canonical data sets for modeling
│   └── raw                 <- The original, immutable data dump
│
├── docs                    <- Project documentation
│
├── models                  <- Trained and serialized models, model summaries
│
├── notebooks               <- Jupyter notebooks (Naming: 1.0-exploration.ipynb)
│
├── references              <- Data dictionaries, manuals, and explanatory materials
│
├── reports                 <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures             <- Graphics and plots for reports
│
├── requirements.txt        <- The dependencies file for reproducing the environment
│
├── src                     <- Source code for use in this project
│   ├── __init__.py         <- Makes src a Python module
│   ├── data                <- Scripts to download or generate data
│   ├── features            <- Scripts to turn raw data into features for modeling
│   ├── models              <- Scripts to train models and then use trained models
│   └── visualization       <- Scripts to create exploratory and results oriented visualizations
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+

### Installation

1. Clone the repository:
```bash
git clone https://github.com/PunsaTG/test-101.git
cd test-101
```

2. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## ข้อมูลและการสร้างกราฟ

โฟลเดอร์ [reports/](reports/) มีใบรายงาน CBIT เลขที่ 2612001 และ Excel `SAC_จิตรลดา.xlsx` ซึ่งมีค่า α เฉลี่ยจากการรวมผลท่อใหญ่และท่อเล็กหนึ่งชุดต่อวัสดุ การทดสอบนัยสำคัญของความต่างระหว่างวัสดุต้องใช้ผลรายชิ้นเพิ่มเติม

เก็บไฟล์ต้นฉบับของแล็บไว้และแปลงผลวัดลง CSV แยกไฟล์สำหรับ PP Resin และ Recycled PP ใช้หัวคอลัมน์ `frequency_hz,alpha` และใส่หนึ่งแถวต่อหนึ่งความถี่ในแต่ละไฟล์ ค่า `alpha` เป็นสัมประสิทธิ์ เช่น `0.45` สำหรับ `45%`

รันจากรากโปรเจกต์เพื่อสร้างกราฟแยกของแต่ละวัสดุและกราฟซ้อนเปรียบเทียบเป็น PNG ที่ 300 dpi แทน `resin.csv` และ `recycle.csv` ด้วยพาธของไฟล์แต่ละชุด

```powershell
python src/visualization/plot_pp_absorption.py --resin resin.csv --recycle recycle.csv --output-dir reports/figures/pp
```

กราฟทั้งสามใช้สเกลแกนเดียวกันและคงจุดความถี่จากแต่ละไฟล์ หากมีหลายรอบทดสอบ ให้เลือกคู่ที่วัดภายใต้เงื่อนไขติดตั้งเดียวกันและระบุรอบทดสอบก่อนนำเข้า

คำสั่งด้านล่างสร้างกราฟสาธิตจากค่าจำลองทุก 1 Hz ในช่วง 250–3,000 Hz (2,751 จุดต่อวัสดุ) พร้อมป้าย `SIMULATED DATA` บนทุกรูป

```powershell
python src/visualization/plot_pp_absorption.py --demo --output-dir reports/figures/pp-demo
```

## งานทำนายเดิม

การทดลอง XGBoost และ Gaussian Process Regression (GPR) สำหรับข้อมูลช่วง 1–100 Hz ยังอ้างอิงได้จาก [notebooks/](notebooks/) และ [src/models/](src/models/) ชุดข้อมูลของงานเดิมอยู่ใน `data/raw/material_100hz_data.csv` และ `data/raw/experiment_design_27points.csv`

## 📝 License

This project is licensed under the MIT License.

## ✉️ Contact

PunsaTG - GitHub: [PunsaTG](https://github.com/PunsaTG)
