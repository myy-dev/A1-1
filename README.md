# 쇼핑몰 고객 분석 및 단골 고객 찾기

## 프로젝트 개요 (Project Overview)

이커머스 멀티모달 데이터 분석과 RFM 기반 고객 세분화를 통한 단골 고객 발굴 및 비즈니스 전략을 도출하는 프로젝트

## 프로젝트 구조 (Project Structure)

```text
.
├── data/
│   ├── transactions.csv         # 온라인 주문 상품 내역
│   ├── images/                  # 상품 사진 22장 (GIF)
│   └── source.txt               # 원본 출처, 추출 범위, 라이선스
├── docs/
│   ├── data.md                  # 데이터 설명과 표본 선정 기준
│   ├── run-notebook.md          # 분석 노트북 실행 방법
│   ├── insights.md              # 고객군별 비즈니스 인사이트
│   ├── segments.html            # 인터랙티브 RFM 차트
│   ├── cohort.md                # 첫 구매월별 재구매율 분석
│   └── cohort-heatmap.png       # 월차별 재구매율 히트맵
├── notebooks/
│   └── analysis_report.ipynb    # 실행 결과를 담은 분석 노트북
├── scripts/
│   └── prepare_data.py          # 원본 CSV에서 거래 내역과 상품 사진 추출
├── src/
│   └── pipeline.py              # DataAnalyzer 분석 클래스
├── requirements.txt             # 분석 실행에 필요한 패키지와 버전
└── README.md                    # 프로젝트 개요, 체크리스트, 결과물 링크
```

## 수행 항목 체크리스트

### 데이터 로드 및 기본 탐색

- [x] 최소 1,000건 이상, 8개 이상 컬럼의 이커머스 데이터셋 확보
- [x] 수치형·범주형·날짜형·이미지(배열) 중 최소 3가지 이상의 데이터 유형 포함
- [x] 상품명과 이미지 배열을 확보하여 필수 멀티모달 피처 엔지니어링 수행
- [x] 공개 라이선스(CC-BY, MIT 등) 데이터 우선 사용 및 출처와 라이선스 명시
- [x] `info()`, `describe()`, `head()`로 데이터 구조 확인 및 마크다운 해석 작성
- [x] RFM 계산용 `customer_id`, `order_date`, `amount` 또는 `price * qty` 확보
- [x] Recency 기준일을 데이터의 최종 거래일 또는 별도 분석 기준일로 정의
- [x] 탐색 결과 해석마다 수치 근거 1개 이상과 시사점 1문장 이상 작성

### 분석 파이프라인 모듈화 (OOP)

- [x] `src/pipeline.py`에 `DataAnalyzer` 클래스 구현
- [x] `load_data()`: 원본 데이터 로드
- [x] `handle_missing_values()`: 결측치 처리
- [x] `detect_outliers()`: IQR 기반 이상치 탐지
- [x] `calculate_rfm()`: 고객별 RFM 계산
- [x] 이상치 임계값, 결측치 대치 전략 등 주요 파라미터를 메서드 인자로 전달
- [x] 수치·텍스트·이미지 배열을 NumPy 벡터 연산으로 통합 처리
- [x] 전처리·피처 엔지니어링·요약 통계를 재사용 가능한 클래스 파이프라인으로 구성

### 멀티모달 데이터 피처 엔지니어링

- [x] NumPy 배열 연산으로 이미지별 평균(Mean)과 표준편차(Std) 계산
- [x] 이미지 통계량을 새로운 수치형 컬럼으로 추가
- [x] 이미지 통계량 계산에 `for` 반복문 대신 벡터 연산 사용
- [x] 상품명 단어 수 또는 문자열 길이를 파생변수로 추가

### 결측치 및 이상치 처리

- [x] 컬럼별 결측치 현황 확인
- [x] `GroupBy` 통계를 활용한 결측치 대치 로직 1가지 이상 적용
- [x] IQR 이상치 탐지 로직을 직접 함수로 구현
- [x] 이상치 처리 전후 분포 변화 시각화

### 통계 분석

- [x] 주요 수치형 변수의 평균, 중앙값, 표준편차, 사분위수 계산 및 해석
- [x] 최소 2쌍 이상의 변수에 대한 상관계수 계산 및 해석
- [x] 모든 통계 해석에 수치 근거 1개 이상과 시사점 1문장 이상 포함

### 시각화

- [x] 히스토그램: 수치형 변수의 분포
- [x] 박스플롯: 이상치 처리 전후 비교
- [x] 막대그래프: 범주별 빈도 또는 RFM 세그먼트별 고객 수
- [x] 히트맵: 상관행렬 또는 RFM 세그먼트 분포
- [x] 산점도: 두 수치형 변수의 관계
- [x] 라인차트: 월별 매출 등 시계열 추세
- [x] 각 차트를 1개 이상 작성하고 모든 차트에 제목과 축 레이블 포함

### RFM 기반 고객 세분화

- [x] 고객별 Recency, Frequency, Monetary 값 및 점수 계산
- [x] 고객을 최소 4개 그룹으로 세분화
- [x] 각 세그먼트의 고객 수, 구매 특성 등 분석
- [x] 세분화 결과에 근거한 비즈니스 전략을 README에 정리

### 분석 리포트 및 README

- [x] `notebooks/analysis_report.ipynb`에 전처리 결과, 시각화, 통계 분석, RFM 결과 포함
- [x] 주요 분석 단계마다 마크다운 설명 작성
- [x] README에 실제 사용 데이터 설명 작성
- [x] README에 데이터 준비, 의존성 설치, 노트북 실행 순서, 파이프라인 사용 방법 작성
- [x] README에 비즈니스 인사이트 3가지 이상 작성
- [x] 각 인사이트에 근거 수치 또는 그래프 1개 이상 포함
- [x] 각 인사이트에 대상 세그먼트, 실행 방법, 기대 효과 포함
- [x] 각 인사이트에 추가로 필요한 데이터 또는 반증 가능성 1문장 포함

### 보너스 과제 (선택)

- [x] NumPy로 이미지 히스토그램 분포 또는 간단한 엣지 특성을 계산하여 고급 피처 추가
- [x] 첫 관측 온라인 구매월 기준 재구매율(Retention Rate)을 계산하는 코호트 분석 및 히트맵 작성
- [x] Plotly로 RFM 세분화 결과를 인터랙티브 차트로 시각화

## 제약 사항 (Constraints)

- 과제에서 허용하는 Python 버전은 3.8 이상이며, 이 프로젝트의 고정 의존성을 설치하려면 Python 3.12 이상 필요
- 허용 라이브러리: NumPy, Pandas, Matplotlib, Seaborn
- 보너스 인터랙티브 시각화에 한하여 Plotly 사용 허용
- OpenCV, Pillow 등 이미지 처리 전용 라이브러리 사용 금지
- Scikit-learn, NLTK 등 머신러닝·자연어 처리 라이브러리 사용 금지
- `pandas-profiling`, `sweetviz` 등 자동 EDA 라이브러리 사용 금지
- 이미지 피처는 NumPy 배열 연산으로 직접 계산
- 이미지 입력은 `imread()` 사용 가능하며, 반환된 NumPy 배열을 직접 조작
- CSV에 문자열로 저장된 배열은 `numpy.fromstring()` 또는 `ast.literal_eval()`로 복구 가능
- 이미지 리사이즈는 `arr[::n, ::n]` 형태의 NumPy 슬라이싱으로 단순 다운샘플링 가능
- 데이터 출처를 반드시 명시하고 라이선스 이용 조건 준수

## 결과물 (Deliverables)

### 데이터와 실행 방법

- [데이터 구성과 출처](docs/data.md)
- [분석 노트북 실행 방법](docs/run-notebook.md)

### 분석 결과

- [전체 분석 노트북](notebooks/analysis_report.ipynb)
- [고객군별 비즈니스 인사이트](docs/insights.md)
- [인터랙티브 RFM 차트](docs/segments.html)
- [첫 구매월 기준 재구매율과 코호트 히트맵](docs/cohort.md)
