import matplotlib.pyplot as plt
from analysis import *
import matplotlib.pyplot as plt

def monthly_group_profit_chart(month_group):
    plt.figure(figsize=(12, 6))
    month_group.plot(x='Month', y='Profit', kind='bar', ax=plt.gca())
    plt.title('Monthly Profit by Product')
    plt.xlabel('Month')
    plt.ylabel('Profit')
    plt.grid()
    plt.legend()
    plt.show()


def kpi_cards(total_sales, total_profit, total_volume, profit_margin, average_price):

    fig, axes = plt.subplots(1, 5, figsize=(20,4))

    kpis = [
        ("Total Sales", f"${total_sales:,.0f}"),
        ("Total Profit", f"${total_profit:,.0f}"),
        ("Total Quantity", f"{total_volume:,.0f}"),
        ("Profit margin", f"{profit_margin:.2f}%"),
        ("Average price", f"${average_price:,.2f}")
    ]

    for ax, (title, value) in zip(axes, kpis):
        ax.axis("off")
        ax.text(0.5, 0.6, value, fontsize=22, fontweight="bold", ha="center")
        ax.text(0.5, 0.35, title, fontsize=12, ha="center")

    plt.tight_layout()
    plt.show()


# plot grouped data, two charts in same line
def year_category_group_chart(top_5_products_profit, category_group):
    fig, axes = plt.subplots(1, 2, figsize=(20, 6))

    # Yearly profit by product
    top_5_products_profit.plot(x='Product Name', y='Profit', kind='bar', ax=axes[0])
    axes[0].set_title('Profit by Product')
    axes[0].set_xlabel('Product Name')
    axes[0].set_ylabel('Profit')
    axes[0].grid()
    axes[0].legend()

    # Profit by category and product
    category_group.plot(x='Category', y='Profit', kind='bar', ax=axes[1])
    axes[1].set_title('Profit by Category and Product')
    axes[1].set_xlabel('Category')
    axes[1].set_ylabel('Profit')
    axes[1].grid()
    axes[1].legend()
    plt.tight_layout()
    plt.show()



# plot grouped data, two charts in same line
def mouse_keyboard_evolution_chart(mouse_price_evolution, keyboard_price_evolution):
    fig, axes = plt.subplots(1, 2, figsize=(20, 6))

    # Price evolution of Mouse
    mouse_price_evolution.plot(x='Month', y='Item Price', kind='line', ax=axes[0])
    axes[0].set_title('Mouse Price Evolution')
    axes[0].set_xlabel('Month')
    axes[0].set_ylabel('Price')

    # Price evolution of Keyboard
    keyboard_price_evolution.plot(x='Month', y='Item Price', kind='line', ax=axes[1])
    axes[1].set_title('Keyboard Price Evolution')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Price')

    plt.tight_layout()
    plt.show()




def volatility_cards(v22, v23, v24):
    fig, axes = plt.subplots(1,3, figsize=(20,4))

    data = [
        ("2022 Volatility", v22),
        ("2023 Volatility", v23),
        ("2024 Volatility", v24)
    ]
    for ax,(title,val) in zip(axes,data):
        ax.axis("off")
        ax.text(0.5,0.6,f"{val:,.0f}",fontsize=26,ha="center",fontweight="bold")
        ax.text(0.5,0.35,title,fontsize=12,ha="center")
    plt.show()