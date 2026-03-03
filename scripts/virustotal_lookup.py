import requests
import time

api_key = "<YOUR_API_KEY>"

vt_url = "https://www.virustotal.com/api/v3/files/{}"
headers = {"x-apikey": api_key}

input_file = "<PATH>"
output_txt = "<PATH>"

# Parsing
md5_list = []
with open(input_file, "r", encoding="utf-16") as f:
    for line in f:
        if not line.startswith("MD5"): continue

        line = line.strip()
        parts = line.split()
        md5_list.append(parts[1])

# Getting info from VT
with open(output_txt, "w", encoding="utf-8") as out_f:
    for md5 in md5_list:
        print(f"Checking MD5: {md5}")
        try:
            response = requests.get(vt_url.format(md5), headers=headers)
            if response.status_code == 200:
                data = response.json()
                attrs = data["data"]["attributes"]

                first_submission_ts = attrs.get("first_submission_date")
                creation_date = attrs.get("creation_date")

                first_submission = (
                    time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(first_submission_ts))
                    if first_submission_ts else "None"
                )
                creation_date = (
                    time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(creation_date))
                    if creation_date else "None"
                )
                out_f.write(f"MD5: {md5} | Creation Date: {creation_date} | First Submission: {first_submission}\n")
                print(f"First Submission: {first_submission}, Creation Date: {creation_date}")
            
            elif response.status_code == 404:
                out_f.write(f"MD5: {md5} | First Submission: Не найдено\n")
                print(f"MD5 {md5} is not available on VirusTotal")
            
            else:
                out_f.write(f"MD5: {md5} | First Submission: Error {response.status_code}\n")
                print(f"Error {response.status_code} for MD5 {md5}")
            
            time.sleep(15)

        except Exception as e:
            out_f.write(f"MD5: {md5} | First Submission: Exception {e}\n")
            print(f"Error with MD5 {md5}: {e}")

print(f"\nThe result is saved in {output_txt}")