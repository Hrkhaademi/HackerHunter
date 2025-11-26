# Hacker Hunter v1.2 - Threat Intelligence (Parsing)
import datetime

scan_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"--- [START THREAT HUNTING] {scan_time} ---")

try:
    with open("../logs/sample_auth.log", "r") as log_file:
        with open("../reports/alert_summary.txt", "w") as report_file:
            
            report_file.write(f"THREAT REPORT - {scan_time}\n")
            report_file.write("----------------------------------------\n")
            report_file.write(f"{'ATTACKER IP':<20} | {'TARGET USER':<15}\n") # هدر جدول
            report_file.write("-" * 40 + "\n")
            
            for line in log_file:
                if "failed" in line:
                    # تجزیه خط برای استخراج اطلاعات
                    # نمونه خط: ... User Reza failed login from 192.168.1.5
                    parts = line.split()
                    
                    # در این فرمت لاگ خاص:
                    # نام کاربر معمولا ایندکس 5 است (Reza)
                    # آدرس آی‌پی آخرین کلمه است (192.168.1.5)
                    target_user = parts[5]
                    attacker_ip = parts[-1] # -1 یعنی آخرین تکه
                    
                    # نمایش تمیز در ترمینال
                    print(f"[FOUND] IP: {attacker_ip} --> User: {target_user}")
                    
                    # ذخیره فرمت‌بندی شده در گزارش
                    report_file.write(f"{attacker_ip:<20} | {target_user:<15}\n")

            report_file.write("----------------------------------------\n")
            print("--- Analysis Completed ---")

except FileNotFoundError:
    print("[ERROR] Logs not found!")
except Exception as e:
    print(f"[ERROR] Something went wrong: {e}")
