from src.data_generator import generate_data
from src.analysis import preprocess, category_analysis, monthly_analysis, payment_analysis
from src.utils import save_category_plot, save_monthly_plot, save_pie_chart, save_payment_plot

# Generate Data
df = generate_data()

# Process
df = preprocess(df)

# Analysis
cat = category_analysis(df)
mon = monthly_analysis(df)
pay = payment_analysis(df)

# Visualization
save_category_plot(cat)
save_monthly_plot(mon)
save_pie_chart(cat)
save_payment_plot(pay)

# Insights
print("Top Category:", cat.idxmax())
print("Total Spend:", df["Amount"].sum())