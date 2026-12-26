# Note: Insert the following codes into your original workshop code.

# 01. Customise DataFrame Display
# Insert after "import pandas as pd", before displaying the dataset.

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

# display.width -> control the display width
# display.max_columns -> maximum number of columns to display

# 02. Handling Duplicated Data
# Insert after loading the dataset, during the Data Cleaning stage.

# 2.1 Check how many duplicated records
duplicated_data = data.duplicated(subset=['Full Name']).sum()
print(duplicated_data)
# duplicated() -> check duplicated records
# sum() -> count the total number of duplicates

# 2.2 Display all records with duplicated names
full_duplicated_data = data[data.duplicated(subset=['Full Name'], keep=False)]
print(full_duplicated_data)
# keep=False -> display all occurrences, including the first one

# 2.3 Remove duplicated records
updated_data = data.drop_duplicates(subset=['Full Name'])
print(updated_data)
# drop_duplicates() -> remove duplicates and keep the first occurrence by default

# 2.4 Compare dataset information before and after cleaning
data.info()
updated_data.info()
# info() -> display dataset information
# Use updated_data for further analysis if needed.

# Note: Records with the same Full Name may belong to different people.
# Always inspect the duplicated records before removing them.
