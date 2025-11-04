import pandas as pd
from typing import Any

# Define the columns
def update_dataframe(
    df: pd.DataFrame,
    Product_reference_num: str,
    investment_objective: str,
    investment_strategy: str,
    investment_policy: str,
    ESG: str,
    fund_name: str
) -> pd.DataFrame:
    """
    Update or insert fund information into the dataframe.

    Args:
        df: The dataframe to update
        Product_reference_num: FCA product reference number
        investment_objective: Fund's investment objective
        investment_strategy: Fund's investment strategy
        investment_policy: Fund's investment policy
        ESG: Whether fund is ESG-focused
        fund_name: Name of the fund

    Returns:
        Updated dataframe with the new or modified record
    """
    # Create a dictionary for the new record
    new_record = {
        'Product_reference_num': Product_reference_num,
        'fund_name': fund_name,
        'investment_objective': investment_objective,
        'investment_strategy': investment_strategy,
        'investment_policy': investment_policy,
        'ESG': ESG
    }

    # Check if a record with the given prr already exists
    if Product_reference_num in df['Product_reference_num'].values:
        # Update the existing record
        idx = df[df['Product_reference_num'] == Product_reference_num].index[0]
        df.loc[idx] = new_record
    else:
        # Convert the new record to a DataFrame
        new_df = pd.DataFrame([new_record])
        # Concatenate the existing DataFrame with the new record
        df = pd.concat([df, new_df], ignore_index=True)

    return df