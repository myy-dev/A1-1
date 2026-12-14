# 분석 데이터

Microsoft AdventureWorks OLTP는 가상 자전거 회사의 주문 및 상품 정보를 담은 교육용 데이터베이스다. 이 프로젝트는 온라인 주문 고객의 재구매와 구매액을 분석한다. 금액은 원본 판매액 단위로 보고하며, 실제 시장에 일반화하려면 별도의 검증이 필요하다.

출처: [공식 데이터 설명](https://github.com/microsoft/sql-server-samples/tree/master/samples/databases/adventure-works) · [사용한 원본 ZIP](https://github.com/microsoft/sql-server-samples/releases/tag/adventureworks#install-scripts) · [Microsoft MIT 라이선스](https://github.com/microsoft/sql-server-samples/blob/master/license.txt)

## 표본과 결합 기준

1. `SalesOrderHeader.OnlineOrderFlag = 1`인 주문을 모두 선택했다. 대상 기간은 2022-05-30부터 2025-06-29까지다. 고객 18,484명이 주문 27,659건을 생성했다.
2. 주문번호로 `SalesOrderDetail`을 연결했다. CSV 한 행은 주문 한 건의 상품 항목이다. 같은 주문번호가 여러 번 나타날 수 있다. CSV에는 60,398행, 11열이 있다.
3. 상품 ID로 `Product`의 이름을 연결하고 소분류 ID → `ProductSubcategory` → `ProductCategory`를 따라 대분류를 가져왔다. 액세서리 36,092행, 자전거 15,205행, 의류 9,101행이다.
4. 상품마다 어떤 사진이 연결되어 있는지 `ProductProductPhoto`에서 확인했다. `ProductPhoto.LargePhoto`에 저장된 사진은 GIF 파일로 복원했고, ‘사진 없음’을 표시하는 대체 이미지는 제외했다. 온라인에서 판매된 상품 130종 중 95종은 사진이 있고 35종은 사진이 없다. 여러 상품이 같은 사진을 쓰기 때문에, 중복을 빼면 사진은 22장이다.

5. 주문의 상품 내역 60,398행 중 31,966행에 사진이 연결되고, 28,432행에는 사진이 없다. RFM 분석에는 사진 유무와 관계없이 60,398행을 모두 사용했다.

[원본 추출 스크립트](../scripts/prepare_data.py)는 위 과정을 재현한 학습용 코드다. 실행하면 스크립트 옆의 `raw/`에서 원본 CSV를 읽어 `data/`에 거래 CSV와 GIF를 생성한다. 분석 노트북은 프로젝트 루트의 `data/`를 사용한다.

## 입력 열

| 열 | 의미 |
| --- | --- |
| `customer_id`, `order_id` | 고객과 주문 식별자. 구매 빈도는 고객별 고유 주문 수 |
| `order_date` | 주문일. 가입일은 제공되지 않음 |
| `product_id`, `product_name`, `product_category` | 상품 식별자, 원본 상품명, 원본 상품 대분류 |
| `quantity`, `unit_price`, `discount_rate` | 주문 항목의 수량, 단가, 할인율. 이 온라인 표본에서는 수량 1, 할인율 0 |
| `line_amount` | 할인 적용 후 상품 금액. 세금·배송비 제외. 전체 합계 29,358,677.2207 |
| `image_path` | `data/` 기준 GIF 상대 경로. 원본 상품 사진이 없으면 빈 값 |

과제 입력은 `data/transactions.csv`와 `data/images/`에 압축 해제한 상태로 보관한다.
