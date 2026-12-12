# LinkedIn post — Pharmacy Chain Analytics

Suggested images (in order): `reports/figures/01_monthly_revenue_profit.png`,
`02_branch_revenue_margin.png`, `03_category_revenue_margin.png`,
`04_peak_hours.png`. The synthetic-data disclosure line stays in the text.

---

## النسخة العربية

💊 خلصت مشروع تحليل بيانات كامل لسلسلة صيدليات — من بناء البيانات لحد SQL وExcel وPower BI ولوحة تحليل تفاعلية.

حللت سنة كاملة (2025) من عمليات سلسلة صيدليات افتراضية من 6 فروع: 156,791 عملية بيع، 454,876 وحدة، 122 منتج في 7 فئات، و24 صيدلي.

📊 أهم النتائج:
• إيرادات 6.51 مليون دولار، هامش ربح إجمالي 27.9% وصافي ربح $345,270 (5.3%)
• متوسط سلة الشراء $42 ونسبة العملاء المتكررين 57%
• نمو الإيرادات +10.5% في النصف التاني من السنة، والذروة الساعة 20:00 وفي شهر ديسمبر، ويوم الجمعة هو الأهدى
• أقوى فرع: New Cairo بهامش صافي +7.2% — وفرع Zamalek بيخسر (-2.9%) بسبب الإيجار العالي مقابل حركة أقل
• أكبر فئة إيرادات: أدوية الأمراض المزمنة، لكن أعلى هامش ربح في العناية الشخصية (44%)
• نفاد المخزون حصل في 9.1% من حالات المنتج-الفرع-الشهر، وخسائر انتهاء الصلاحية $41,162
• التزام الموردين بالتسليم في الميعاد 84% ومتوسط زمن التوريد 4.5 يوم

🛠️ المشروع يشمل:
• بيانات على مستوى كل سطر بيع بموسمية وساعات ذروة وسلوك عملاء واقعي
• تحليل ربحية لكل فرع وفئة ومنتج، وأداء الصيادلة، والمخزون والنواقص وقرب انتهاء الصلاحية
• قاعدة بيانات SQL بـ12 استعلام تحليلي، وملف Excel بمؤشرات ومعادلات حية
• نموذج Power BI بنظام Star Schema ومقاييس DAX
• لوحة تحليل تفاعلية بفلاتر الفرع والشهر والفئة، وتقرير مفصل بالإنجليزية بتوصيات عملية

المشروع مبني ببيانات تجريبية لسلسلة صيدليات افتراضية، وهدفه عرض منهجية تحليل بيانات الصيدليات كاملة بشكل قابل لإعادة الإنتاج.

🔗 اللوحة التفاعلية: https://geniusengineer998.github.io/pharmacy-analytics/
🔗 المشروع كامل على GitHub: https://github.com/GeniusEngineer998/pharmacy-analytics

#DataAnalysis #Python #Pandas #SQL #Excel #PowerBI #HealthcareAnalytics #تحليل_بيانات

---

## English version

💊 I built a complete pharmacy chain data analysis project — from data generation to SQL, Excel, Power BI and an interactive dashboard.

I analysed one full year (2025) of a fictional 6-branch pharmacy chain: 156,791 transactions, 454,876 units, 122 SKUs across 7 categories, and 24 pharmacists.

📊 Key findings:
• $6,507,510 revenue, 27.9% gross margin and $345,270 net profit (5.3%)
• $42 average basket and 57% repeat customers
• Revenue grew +10.5% in H2 vs H1; peak hour 20:00, peak month December, Friday is the quietest day
• Best branch: New Cairo (+7.2% net margin) — while Zamalek loses money (-2.9%) because high rent meets lower footfall
• Chronic Care is the biggest revenue category, but Personal Care earns the best margin (44%)
• Stockouts hit 9.1% of SKU-branch-months; expiry write-offs cost $41,162
• Suppliers delivered on time 84% of the time, with a 4.5-day average lead time

🛠️ The project includes:
• Line-level sales data with realistic seasonality, peak hours and customer behaviour
• Profitability by branch, category and product; pharmacist performance; inventory, stockouts and near-expiry analysis
• SQL database with 12 analytical queries and an Excel workbook with live-formula KPIs
• Power BI star-schema model with DAX measures
• Interactive dashboard with branch/month/category filters and a detailed English report with prioritised recommendations

The project uses synthetic data for a fictional pharmacy chain and demonstrates a complete, reproducible pharmacy data analysis methodology.

🔗 Live dashboard: https://geniusengineer998.github.io/pharmacy-analytics/
🔗 Full project on GitHub: https://github.com/GeniusEngineer998/pharmacy-analytics

#DataAnalysis #Python #Pandas #SQL #Excel #PowerBI #HealthcareAnalytics #DataVisualization
