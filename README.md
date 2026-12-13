# E-commerce Sales Analysis | تحليل مبيعات متجر أونلاين

SQL database, ERD, business analysis and an interactive dashboard (Arabic and English) built from a real online store dataset.

![Dashboard](docs/dashboard.png)

## Data
[Olist](https://github.com/olist/work-at-olist-data) Brazilian e-commerce data: about 99,000 orders with customers, items, products, payments and reviews. The data belongs to Olist and is downloaded by the script, not stored here.

## Findings (delivered orders, Jan 2017 to Aug 2018)
- Revenue 13.2M reais (excluding freight) from 96,211 orders; average order 137.
- Health and beauty, watches and gifts, and bed and bath are the top categories.
- São Paulo (SP) brings about 38% of revenue.
- Late orders are rated 2.27 out of 5, on-time orders 4.29. This is a strong association, not proof of cause.
- Only 3% of customers ordered more than once in this period.
- Credit cards cover 78.5% of payment value.

## Entity relationship diagram
![ERD](docs/erd.png)

## Run it
```bash
pip install -r requirements.txt
python -m src.load       # build data/store.db
python -m src.analyze    # answer the questions, build dashboard/index.html
```
Exploratory analysis with charts: [`notebooks/eda.ipynb`](notebooks/eda.ipynb).

Open `dashboard/index.html` in a browser. SQL is in `sql/`; DAX measures for Power BI are in `powerbi/measures.dax` (not tested in Power BI).

---

<div dir="rtl">

## بالعربي
مشروع تحليل بيانات على متجر أونلاين حقيقي من البرازيل: قاعدة بيانات SQL، ورسمة ERD، وإجابة أسئلة بيزنس، ولوحة تفاعلية بالعربي والإنجليزي.

**أهم النتايج:**
- الطلبات المتأخرة تقييمها 2.27 من 5، والطلبات اللي في ميعادها 4.29.
- 3% بس من العملاء طلبوا أكتر من مرة.
- ولاية ساو باولو لوحدها حوالي 38% من الإيرادات.

</div>
