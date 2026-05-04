import requests
import pandas as pd
import os
from dotenv import load_dotenv

def fetch_inpc_banxico(api_token, series_id='SP1'):
    """
    Fetches the monthly INPC index from the Banxico SIE API, 
    calculates MoM inflation, and saves the outputs.
    """
    print(f"Fetching series {series_id} from Banxico...")
    
    # Corrected v1 REST API endpoint
    url = f"https://www.banxico.org.mx/SieAPIRest/service/v1/series/{series_id}/datos"
    headers = {'Bmx-Token': api_token}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Check for HTTP errors
        data = response.json()
        
        # Extract the time series observations
        obs = data['bmx']['series'][0]['datos']
        
        # Convert to a Pandas DataFrame
        df = pd.DataFrame(obs)
        df['fecha'] = pd.to_datetime(df['fecha'], format='%d/%m/%Y')
        df['dato'] = df['dato'].astype(float)
        
        # Clean up the index
        df.rename(columns={'fecha': 'Date', 'dato': 'INPC'}, inplace=True)
        df.set_index('Date', inplace=True)
        
        # Calculate Month-over-Month percentage change
        df['INPC_MoM'] = df['INPC'].pct_change() * 100
        
        # Define output paths
        raw_path = os.path.join('data', 'raw', 'inpc_raw.csv')
        processed_path = os.path.join('data', 'processed', 'inpc_processed.csv')
        
        # Save the raw index data
        df[['INPC']].to_csv(raw_path)
        
        # Save the processed MoM data (dropping the first NaN row)
        df[['INPC_MoM']].dropna().to_csv(processed_path)
        
        print(f"Success! Raw INPC data saved to {raw_path}")
        print(f"Success! Processed MoM data saved to {processed_path}")
        print("\nLatest observations:")
        print(df.tail())
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")

if __name__ == "__main__":
    # Load environment variables from the .env file
    load_dotenv()
    
    # Safely get the token
    TOKEN = os.getenv("BANXICO_TOKEN")
    
    if not TOKEN:
        print("Error: No API token found. Please check your .env file.")
    else:
        fetch_inpc_banxico(TOKEN)