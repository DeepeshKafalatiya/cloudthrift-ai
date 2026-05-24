# analyzer.py
import time

def generate_optimization_report(df_string):
    # Purely static presentation simulation
    time.sleep(1)
    
    report = """
### 💰 Financial Summary
* **Current Monthly Spend:** `$459.90`
* **Potential Monthly Savings:** `$337.50` *(73% Cost Reduction)*
* **New Optimized Spend:** `$122.40`

---

### 🔍 Found Cost Leaks (Where you are wasting money)

1. **🚨 Server is too big (EC2 Instance i-09fa823d11cc1)**
   * **The Problem:** You are paying $268.80/month for a massive server, but its average CPU usage is only **1.8%**. It is mostly sitting idle!
   * **Fix:** Change it to a smaller `t3.medium` server. Saving: **$235.20/month**.

2. **⚠️ Forgotten Storage (EBS Volume vol-0bc87f12a)**
   * **The Problem:** You have a 1000 GB storage drive costing $100.00/month that is **Unattached** (not connected to any server). You are paying for nothing!
   * **Fix:** Delete this volume. Saving: **$100.00/month**.

3. **❄️ Old Backup Files (S3 Bucket legacy-backup-dump)**
   * **The Problem:** You have 2500 GB of data that hasn't been opened in over 120 days.
   * **Fix:** Move it to low-cost Archive Storage. Saving: **$42.00/month**.
"""
    return report