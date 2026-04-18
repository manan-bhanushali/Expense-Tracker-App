import matplotlib.pyplot as plt

def save_category_plot(data):
    plt.figure()
    data.sort_values().plot(kind="bar")
    plt.title("Category-wise Spending")
    plt.savefig("outputs/category_spending.png")

def save_monthly_plot(data):
    plt.figure()
    data.plot(marker='o')
    plt.title("Monthly Trend")
    plt.savefig("outputs/monthly_trend.png")

def save_pie_chart(data):
    plt.figure()
    data.plot(kind="pie", autopct='%1.1f%%')
    plt.title("Spending Distribution")
    plt.savefig("outputs/pie_chart.png")

def save_payment_plot(data):
    plt.figure()
    data.plot(kind="bar")
    plt.title("Payment Method Usage")
    plt.savefig("outputs/payment_method.png")