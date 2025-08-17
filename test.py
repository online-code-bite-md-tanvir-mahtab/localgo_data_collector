import pandas as pd





cat_data = pd.read_csv("alibaba_data.csv")
# print(csv_file_link)  # Display the first few rows of the DataFrame

for idx, (title, link) in enumerate(zip(cat_data["Title"], cat_data["Link"])):
      # Replace spaces with underscores in title
    print(pd.read_csv(f"alibaba_{title.replace(" & ","")}_product_datas.csv").head()) # Print each title in the DataFrame