import pandas as pd

def get_aws_metrics():
    # Simulated AWS resource footprint with high-impact cost leaks
    data = [
        {
            "ResourceID": "i-09fa823d11cc1",
            "Type": "EC2 Instance",
            "InstanceType": "t3.2xlarge",
            "Region": "us-east-1",
            "AvgCPU_Util": "1.8%",
            "Status": "Running",
            "MonthlyCost": 268.80,
            "LaunchDate": "2025-11-04"
        },
        {
            "ResourceID": "vol-0bc87f12a",
            "Type": "EBS Volume",
            "Size_GB": 1000,
            "Region": "us-east-1",
            "Status": "Unattached",
            "MonthlyCost": 100.00,
            "LaunchDate": "2026-01-15"
        },
        {
            "ResourceID": "s3://legacy-backup-dump",
            "Type": "S3 Bucket",
            "Size_GB": 2500,
            "Region": "us-west-2",
            "LastAccessed": "Over 120 days ago",
            "MonthlyCost": 57.50,
            "LaunchDate": "2025-05-10"
        },
        {
            "ResourceID": "i-0bc7712e34fa",
            "Type": "EC2 Instance",
            "InstanceType": "t3.medium",
            "Region": "us-east-1",
            "AvgCPU_Util": "82.4%",
            "Status": "Running",
            "MonthlyCost": 33.60,
            "LaunchDate": "2026-03-01"
        }
    ]
    return pd.DataFrame(data)