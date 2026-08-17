import os
import urllib.request
import ssl
import sys

def download_file(url, dest_path):
    print(f"Starting download: {url} ...")
    try:
        # Create request with User-Agent to bypass potential 403 Forbidden blocks
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
        )
        # Handle SSL verification bypass if needed
        context = ssl._create_unverified_context()
        
        with urllib.request.urlopen(req, context=context) as response, open(dest_path, 'wb') as out_file:
            meta = response.info()
            file_size_header = meta.get("Content-Length")
            if file_size_header:
                file_size = int(file_size_header)
                print(f"File size: {file_size / (1024*1024):.2f} MB")
            else:
                print("File size unknown")
                
            block_size = 1024 * 64
            downloaded = 0
            while True:
                buffer = response.read(block_size)
                if not buffer:
                    break
                downloaded += len(buffer)
                out_file.write(buffer)
                if file_size_header:
                    percent = downloaded * 100 / file_size
                    # print percentage progress inline
                    sys.stdout.write(f"\rDownloading... {percent:.1f}%")
                    sys.stdout.flush()
            print(f"\nSuccessfully downloaded and saved to: {dest_path}\n")
    except Exception as e:
        print(f"\nError downloading {url}: {e}\n")

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    
    datasets = {
        # Traditional GPR Data (Caldara & Iacoviello)
        "Traditional Monthly GPR (Excel)": (
            "https://www.matteoiacoviello.com/gpr_files/data_gpr_export.xls",
            os.path.join(data_dir, "data_gpr_export.xls")
        ),
        "Traditional Monthly GPR (Stata)": (
            "https://www.matteoiacoviello.com/gpr_files/data_gpr_export.dta",
            os.path.join(data_dir, "data_gpr_export.dta")
        ),
        "Traditional Daily Recent GPR (Excel)": (
            "https://www.matteoiacoviello.com/gpr_files/data_gpr_daily_recent.xls",
            os.path.join(data_dir, "data_gpr_daily_recent.xls")
        ),
        "Traditional Daily Recent GPR (Stata)": (
            "https://www.matteoiacoviello.com/gpr_files/data_gpr_daily_recent.dta",
            os.path.join(data_dir, "data_gpr_daily_recent.dta")
        ),
        
        # AI-GPR Data (Iacoviello & Tong, 2026)
        "AI-GPR Country Monthly (CSV)": (
            "https://www.matteoiacoviello.com/ai_gpr_files/ai_gpr_country_monthly.csv",
            os.path.join(data_dir, "ai_gpr_country_monthly.csv")
        ),
        "AI-GPR Bilateral Monthly (CSV)": (
            "https://www.matteoiacoviello.com/ai_gpr_files/ai_gpr_bilateral_monthly.csv",
            os.path.join(data_dir, "ai_gpr_bilateral_monthly.csv")
        ),
        "AI-GPR Main Monthly Index (CSV)": (
            "https://www.matteoiacoviello.com/ai_gpr_files/ai_gpr_data_monthly.csv",
            os.path.join(data_dir, "ai_gpr_data_monthly.csv")
        ),
        "AI-GPR Main Daily Index (CSV)": (
            "https://www.matteoiacoviello.com/ai_gpr_files/ai_gpr_data_daily.csv",
            os.path.join(data_dir, "ai_gpr_data_daily.csv")
        )
    }
    
    print("=== GPR Data Downloader Starting ===")
    for name, (url, dest) in datasets.items():
        print(f"\n--- Downloading: {name} ---")
        download_file(url, dest)
    print("\n=== All GPR Downloads Completed ===")

if __name__ == "__main__":
    main()
