import urllib.request
import urllib.parse
import json
import os

def upload_file(url, filepath, fieldname="file"):
    filename = os.path.basename(filepath)
    boundary = "----WebKitFormBoundary7MA4YWxkTrZu0gW"
    
    # Read file content
    with open(filepath, 'rb') as f:
        file_content = f.read()
        
    # Construct multipart/form-data payload
    parts = []
    parts.append(f'--{boundary}'.encode('utf-8'))
    parts.append(f'Content-Disposition: form-data; name="{fieldname}"; filename="{filename}"'.encode('utf-8'))
    parts.append(b'Content-Type: application/pdf')
    parts.append(b'')
    parts.append(file_content)
    parts.append(f'--{boundary}--'.encode('utf-8'))
    parts.append(b'')
    
    body = b'\r\n'.join(parts)
    
    req = urllib.request.Request(url, data=body)
    req.add_header('Content-Type', f'multipart/form-data; boundary={boundary}')
    
    try:
        with urllib.request.urlopen(req) as response:
            res_body = response.read()
            return json.loads(res_body.decode('utf-8'))
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.read().decode('utf-8')}")
        raise
    except Exception as e:
        print(f"Error: {e}")
        raise

def analyze_match(url):
    req = urllib.request.Request(url, data=b'', method='POST')
    try:
        with urllib.request.urlopen(req) as response:
            res_body = response.read()
            return json.loads(res_body.decode('utf-8'))
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.read().decode('utf-8')}")
        raise
    except Exception as e:
        print(f"Error: {e}")
        raise

if __name__ == "__main__":
    base_url = "http://127.0.0.1:8000"
    cv_path = r"c:\Users\MONSTER\Documents\Multi-Agent-RAG-Recruitment-Assistant\backend\uploads\cv\PelinSu-Sabancı-cv-Tr.pdf"
    job_path = r"c:\Users\MONSTER\Documents\Multi-Agent-RAG-Recruitment-Assistant\backend\uploads\job\JuniJunior AI Engineer.pdf"
    
    print("Uploading CV...")
    cv_res = upload_file(f"{base_url}/upload/cv", cv_path)
    print("CV Upload Result:", cv_res)
    
    print("\nUploading Job Description...")
    job_res = upload_file(f"{base_url}/upload/job", job_path)
    print("Job Upload Result:", job_res)
    
    print("\nRunning match analysis...")
    match_res = analyze_match(f"{base_url}/analyze/match")
    print("Match Analysis Result:")
    print(json.dumps(match_res, indent=2, ensure_ascii=False))
