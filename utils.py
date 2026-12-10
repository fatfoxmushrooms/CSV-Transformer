import pandas as pd

# Function to process the CSV data before displaying and before downloading
def process_csv_data(df): 
    # 1. Set all values in "Custom text" to an empty string instead of removing the column
    if 'Custom text' in df.columns:
        df['Custom text'] = ''

    # 2. Remove quotation marks from strings in the DataFrame
    for col in df.select_dtypes(include="object"):
        df[col] = df[col].str.replace('"', '', regex=False)

    # 3. Add a new column 'Parcel Size' and populate it with the value 'Parcel'
    df['Parcel Size'] = 'Parcel'

    # 4. Modify the 'Delivery method' column
    if 'Delivery method' in df.columns:
        df['Delivery method'] = df['Delivery method'].replace({
            'Tracked 48': '2 - 4 Business Days',
            'Tracked 24': 'Royal Mail Tracked 24'
        })

    # 5. Add a new column 'Service Code' and populate based on 'Delivery method'
    if 'Delivery method' in df.columns:
        df['Delivery method'] = (
            df['Delivery method']
            .astype(str)
            .str.replace('\u00a0', ' ', regex=False)
            .str.strip()
        )

        df['Service Code'] = df['Delivery method'].map({
            '2 - 4 Business Days': 'TPN24',
            'Royal Mail Tracked 24': 'TPN24',
            'Next Day - Tracked 24': 'TPN24',
            'Direct to giftee - Christmas Shipping': 'TPN24'
        }).fillna('')

    # 6. Update 'Recipient name' with 'Recipient Full Name' if it's not empty
    if 'Recipient Full Name' in df.columns and 'Recipient name' in df.columns:
        df['Recipient name'] = df.apply(
            lambda row: row['Recipient Full Name'] if row['Recipient Full Name'] else row['Recipient name'], axis=1
        )

    # 7. Rename 'Delivery zip/postal code' to 'Delivery ZIP/postal code' if it exists
    if 'Delivery zip/postal code' in df.columns:
        df.rename(columns={'Delivery zip/postal code': 'Delivery ZIP/postal code'}, inplace=True)

    # 8. Reorder columns
    desired_order = [
        'Order number', 'Date created', 'Total order quantity', 'Contact email', 'Note from customer',
        'Item', 'Variant', 'SKU', 'Qty', 'Quantity refunded', 'Price', 'Weight', 'Custom text',
        'Deposit amount', 'Delivery method', 'Recipient name', 'Delivery country', 'Delivery city',
        'Delivery address', 'Delivery ZIP/postal code', 'Service Code', 'Parcel Size'
    ]

    # Ensure all columns in desired order are in the DataFrame before reordering
    df = df.reindex(columns=desired_order)
    return df

def adjust_all_columns_to_string(df):
    # Replace NaN values with empty strings
    df = df.where(pd.notnull(df), '')
    # Convert all columns to string
    return df.astype(str)

# Function to convert DataFrame to CSV
def convert_df_to_csv(df):
    return df.to_csv(index=False).encode('utf-8')
