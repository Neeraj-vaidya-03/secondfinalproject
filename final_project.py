
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime 

class DataExplorer:
    
    def __init__(self):
        self.df = None
        
    def load_data(self):
        file_path = input("Enter csv file path:")
        
        try:
            self.df = pd. read_csv(file_path)
            print("\nData loaded sucessfully")
            print("Total row:",self.df.shape[0])
            print("Total columns:", self.df.shape[1])
        except Exception as e:
            print("Error of loading data:", e)
            
    def explore_data(self):
        if self.df is None:
            print("Please load the data first")
            return
        
        print("\nFirst 5 rows:")
        print(self.df.head())

        print("\nLast 5 rows:")
        print(self.df.tail())

        print("\nColumn names:")
        print(self.df.columns)

        print("\nData types:")
        print(self.df.dtypes)

        print("\nBasic info:")
        self.df.info()
        
    
    def add_discounted_price(self):
        if self.df is None:
            print("Please load data first")
            return
        
        discount = float(input("Enter discount percentage:"))
        
        self.df["Discounted_price"] = self.df["Price"] -(self.df["Price"]*discount/100)
        print(self.df[["Product","Price","Discounted_price"]].head())
        
    def handle_date(self):
        if self.df is None:
            print("Load data first")
            return
        
        self.df["Date"] = pd.to_datetime(self.df["Date"])
        self.df["Year"] = self.df["Date"].dt.year
        self.df["Month"] = self.df["Date"].dt.month
        self.df["Month_name"] = self.df["Date"].dt.month_name()
        
        print("\n Date columns added successfully")
        print(self.df[["Date","Year","Month_name"]].head())      
     
    def sales_summary_up_to_today(self):
        if self.df is None:
            print("Please load the data first")
            return
        
        self.df["Date"] = pd.to_datetime(self.df["Date"])
        today = datetime.today()
        
        filtered_df = self.df[self.df["Date"] <= today]
        product_qty = filtered_df.groupby("Product")["Quantity Sold"].sum()
        
        highest_product = product_qty.idxmax()
        highest_quantity = product_qty.max()
        
        print("\n Hoghest quantity Sold Up To Today:")
        print("Product:", highest_product)
        print("Quantity:", highest_quantity)
        
    def dynamic_visualization(self):
        if self.df is None:
            print("Please load data first")
            return
        
        print("\n choose Graph Type")
        print("1.Bar chart")
        print("2. Line Graph")
        print("3. Heatmap")
        
        choice = input("Enter the choice (1-3)")
        
        print("\n Available columns")
        print(list(self.df.columns))
        
        if choice == '1':
            x_col = input("Enter X-axis column:")
            y_col = input("Enter y-axis column:")
            color = input("Enter bar color:")
            rotation = int(input("Enter x-label rotation(0/45/70)"))
            
            data = self.df.groupby(x_col)[y_col].sum()
            
            plt.figure(figsize=(10,6))
            plt.bar(data.index, data.values, color=color, label=y_col)
            plt.xlabel(x_col)
            plt.ylabel(y_col)
            plt.title(f"{y_col} by {x_col}")
            plt.xticks(rotation = rotation)
            plt.legend()
            plt.tight_layout()
            plt.show()
            
        elif choice == '2':
            x_col = input("Enter X-axis column (Date): ")
            y_col = input("Enter Y-axis column: ")
            color = input("Enter line color: ")

            self.df[x_col] = pd.to_datetime(self.df[x_col])
            data = self.df.groupby(x_col)[y_col].sum()

            plt.figure(figsize=(8, 5))
            plt.plot(data.index, data.values, marker='o',
                 color=color, label=y_col)
            plt.xlabel(x_col)
            plt.ylabel(y_col)
            plt.title(f"{y_col} Trend Over Time")
            plt.xticks(rotation=45)
            plt.legend()
            plt.tight_layout()
            plt.show()
            
        elif choice == '3':
             print("Heatmap works on numeric columns only")
             numeric_df = self.df.select_dtypes(include='number')
             plt.figure(figsize=(6, 4))
             sns.heatmap(numeric_df.corr(),
                    annot=True,
                    cmap='coolwarm')
             plt.title("Heatmap of Numeric Columns")
             plt.tight_layout()
             plt.show()

        else:
            print("Invalid choice")
            
        
    def main_menu(self):
        while True:
            print("\n Eplore data menu")
            print("1.Load data")
            print("2.Explore data")
            print("3.Add discount price")
            print("4.Handle data")
            print("5.Sales summary upto to today")
            print("6.Dynamic Visulization")
            print("7.Exit")
        
            
            choice = (input("Enter the choice (1-7):"))
            
            if choice == '1':
                self.load_data()
            elif choice == '2':
                self.explore_data()
            elif choice == '3':
                self.add_discounted_price()
            elif choice == '4':
                self.handle_date()
            elif choice == '5':
                self.sales_summary_up_to_today()
            elif choice == '6':
                self.dynamic_visualization()
            elif choice == '7':
                print("Program is Ended")
                break
            else:
                print("Invalid choice")
                
                
explorer = DataExplorer()
explorer.main_menu()
        
        
       
    
        
                

        