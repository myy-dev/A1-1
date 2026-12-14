# 분석 노트북 실행 방법

## 실행 환경 준비

주문 데이터는 `data/transactions.csv`에, 상품 사진은 `data/images/`에 들어 있다. Python 3.12 이상에서 프로젝트 루트를 열고 다음 명령을 실행한다.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Python 3.14.5에서 `requirements.txt`에 지정된 버전으로 노트북 전체 실행을 확인했다.

## 노트북 실행

```sh
python -m jupyterlab notebooks/analysis_report.ipynb
```

1. 노트북에서 `.venv`의 Python 커널을 선택한 뒤 `Restart Kernel and Run All Cells`를 실행한다.
2. 데이터 탐색과 전처리, RFM 고객 분석, 첫 구매월별 재구매율을 위에서부터 확인한다.
3. Plotly로 만든 선택 과제 차트는 `docs/segments.html`을 브라우저에서 열어 확인한다.

## 파이프라인 사용 예제

가상환경을 활성화한 뒤 프로젝트 루트에서 Python을 열고 아래 코드를 실행한다.

```python
from src.pipeline import DataAnalyzer

analyzer = DataAnalyzer("data/transactions.csv")
analyzer.load_data()
analyzer.add_features()
analyzer.handle_missing_values(group_col="product_category", strategy="median")

rfm = analyzer.calculate_rfm()
print(rfm.head())

outliers, lower, upper = analyzer.detect_outliers(rfm["monetary"], multiplier=1.5)
print(f"IQR 하한 {lower:,.2f}, 상한 {upper:,.2f}, 이상치 후보 {outliers.sum():,}명")

_, retention = analyzer.purchase_cohorts()
print(retention.iloc[:5, :4].mul(100).round(2))
```

마지막 표는 첫 구매월별 M0~M3 재구매율을 퍼센트로 표시한다.
