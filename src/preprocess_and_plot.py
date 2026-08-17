import os
import pandas as pd
import matplotlib.pyplot as plt

def preprocess_traditional_gpr(data_dir):
    print("Preprocessing Traditional Monthly GPR data...")
    xls_path = os.path.join(data_dir, "data_gpr_export.xls")
    
    # Load data
    df = pd.read_excel(xls_path)
    
    # Drop label columns if they exist
    df = df.drop(columns=['var_name', 'var_label'], errors='ignore')
    
    # Standardize the month column
    df['month'] = pd.to_datetime(df['month'])
    
    # 1. Melt Recent Country-Specific GPR (GPRC_*)
    gprc_cols = [c for c in df.columns if c.startswith('GPRC_')]
    df_gprc = df[['month'] + gprc_cols].copy()
    # Remove prefix GPRC_ for clean country codes
    df_gprc.columns = ['month'] + [c.replace('GPRC_', '') for c in gprc_cols]
    df_gprc_long = df_gprc.melt(id_vars=['month'], var_name='Country', value_name='Recent_GPR')
    
    # 2. Melt Historical Country-Specific GPR (GPRHC_*)
    gprhc_cols = [c for c in df.columns if c.startswith('GPRHC_')]
    df_gprhc = df[['month'] + gprhc_cols].copy()
    # Remove prefix GPRHC_ for clean country codes
    df_gprhc.columns = ['month'] + [c.replace('GPRHC_', '') for c in gprhc_cols]
    df_gprhc_long = df_gprhc.melt(id_vars=['month'], var_name='Country', value_name='Historical_GPR')
    
    # Merge Recent and Historical data on month and Country
    df_trad_long = pd.merge(df_gprc_long, df_gprhc_long, on=['month', 'Country'], how='outer')
    
    # Add overall index for reference
    overall_gpr = df[['month', 'GPR', 'GPRH']].copy()
    overall_gpr.columns = ['month', 'Global_Recent_GPR', 'Global_Historical_GPR']
    
    df_trad_long = pd.merge(df_trad_long, overall_gpr, on='month', how='left')
    
    # Sort and clean
    df_trad_long = df_trad_long.sort_values(by=['Country', 'month']).reset_index(drop=True)
    
    # Save to CSV
    out_path = os.path.join(data_dir, "traditional_country_monthly_long.csv")
    df_trad_long.to_csv(out_path, index=False)
    print(f"Traditional monthly long panel data saved to: {out_path} (Shape: {df_trad_long.shape})")
    return df_trad_long

def preprocess_ai_gpr(data_dir):
    print("Preprocessing AI-GPR Country Monthly data...")
    csv_path = os.path.join(data_dir, "ai_gpr_country_monthly.csv")
    
    # Load data
    df = pd.read_csv(csv_path)
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Extract unique country names
    # Columns are Date, GPR_AI, and Country_role
    all_cols = [c for c in df.columns if c not in ['Date', 'GPR_AI']]
    countries = sorted(list(set([c.rsplit('_', 1)[0] for c in all_cols if '_' in c])))
    
    print(f"Reshaping AI-GPR for {len(countries)} countries...")
    
    # Build a melted panel by country
    records = []
    for country in countries:
        # Expected columns for each country
        cols_c = [f"{country}_all", f"{country}_initiator", f"{country}_respondent", f"{country}_spillover"]
        cols_c = [c for c in cols_c if c in df.columns]
        if not cols_c:
            continue
            
        df_sub = df[['Date', 'GPR_AI'] + cols_c].copy()
        # Rename columns to clean role suffixes
        df_sub.columns = ['Date', 'Global_AI_GPR'] + [c.rsplit('_', 1)[-1] for c in cols_c]
        df_sub['Country'] = country
        records.append(df_sub)
        
    df_ai_long = pd.concat(records, ignore_index=True)
    
    # Reorder columns
    expected_cols = ['Date', 'Country', 'Global_AI_GPR', 'all', 'initiator', 'respondent', 'spillover']
    available_cols = [c for c in expected_cols if c in df_ai_long.columns]
    df_ai_long = df_ai_long[available_cols]
    
    # Rename for clarity
    df_ai_long = df_ai_long.rename(columns={
        'all': 'GPR_AI_all',
        'initiator': 'GPR_AI_initiator',
        'respondent': 'GPR_AI_respondent',
        'spillover': 'GPR_AI_spillover'
    })
    
    # Sort and clean
    df_ai_long = df_ai_long.sort_values(by=['Country', 'Date']).reset_index(drop=True)
    
    # Save to CSV
    out_path = os.path.join(data_dir, "ai_country_monthly_long.csv")
    df_ai_long.to_csv(out_path, index=False)
    print(f"AI-GPR country monthly long panel data saved to: {out_path} (Shape: {df_ai_long.shape})")
    return df_ai_long

def plot_gpr_trends(df_trad, df_ai, results_dir):
    print("Generating exploratory plots...")
    
    # 1. Traditional GPR Trend Plot for Key Countries (Recent Index, post-1985)
    plt.figure(figsize=(12, 6), dpi=150)
    key_countries_trad = ['CHN', 'USA', 'RUS', 'GBR']
    
    # Filter data to post-1985 for Recent Index
    df_trad_filtered = df_trad[(df_trad['month'] >= '1985-01-01') & (df_trad['Country'].isin(key_countries_trad))]
    
    for country in key_countries_trad:
        country_data = df_trad_filtered[df_trad_filtered['Country'] == country]
        plt.plot(country_data['month'], country_data['Recent_GPR'], label=f"{country} (Recent GPR)", alpha=0.85, linewidth=1.5)
        
    plt.title("Traditional Geopolitical Risk (GPR) Index for Key Countries (1985-Present)", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Year", fontsize=12)
    plt.ylabel("GPR Index Value", fontsize=12)
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    
    trad_plot_path = os.path.join(results_dir, "traditional_gpr_key_countries.png")
    plt.savefig(trad_plot_path, dpi=300)
    plt.close()
    print(f"Traditional GPR plot saved to: {trad_plot_path}")
    
    # 2. AI-GPR Trend Plot for Key Countries (GPR_AI_all index, 1960-Present)
    plt.figure(figsize=(12, 6), dpi=150)
    key_countries_ai = ['China', 'USA', 'Russia', 'United Kingdom']
    
    df_ai_filtered = df_ai[df_ai['Country'].isin(key_countries_ai)]
    
    for country in key_countries_ai:
        country_data = df_ai_filtered[df_ai_filtered['Country'] == country]
        plt.plot(country_data['Date'], country_data['GPR_AI_all'], label=f"{country} (AI-GPR All)", alpha=0.85, linewidth=1.5)
        
    plt.title("AI-Based Geopolitical Risk (AI-GPR) Index for Key Countries (1960-Present)", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Year", fontsize=12)
    plt.ylabel("AI-GPR Index Value (Normalized)", fontsize=12)
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    
    ai_plot_path = os.path.join(results_dir, "ai_gpr_key_countries.png")
    plt.savefig(ai_plot_path, dpi=300)
    plt.close()
    print(f"AI-GPR plot saved to: {ai_plot_path}")

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    results_dir = os.path.join(base_dir, "results")
    
    # Process
    df_trad = preprocess_traditional_gpr(data_dir)
    df_ai = preprocess_ai_gpr(data_dir)
    
    # Plot
    plot_gpr_trends(df_trad, df_ai, results_dir)
    print("\nPreprocessing and visualization successfully completed!")

if __name__ == "__main__":
    main()
