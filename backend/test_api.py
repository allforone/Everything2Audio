"""
Simple test script to verify backend functionality
"""

import requests
import time
from pathlib import Path

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")
    return response.status_code == 200

def test_upload(file_path):
    """Test file upload"""
    print(f"Testing file upload: {file_path}...")
    with open(file_path, 'rb') as f:
        files = {'file': f}
        response = requests.post(f"{BASE_URL}/api/upload/", files=files)

    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"File ID: {data.get('file_id')}")
    print(f"Text length: {data.get('text_length')}")
    print(f"Preview: {data.get('text_preview', '')[:100]}...\n")
    return data.get('file_id') if response.status_code == 200 else None

def test_convert(file_id):
    """Test TTS conversion"""
    print(f"Testing conversion for file_id: {file_id}...")
    payload = {
        "file_id": file_id,
        "engine": "edge",
        "voice": "zh-CN-XiaoxiaoNeural",
        "rate": "+0%",
        "max_concurrent": 10
    }
    response = requests.post(f"{BASE_URL}/api/convert/", json=payload)

    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Conversion status: {data.get('status')}")
        print(f"Download URL: {data.get('output_file')}\n")
        return True
    else:
        print(f"Error: {response.text}\n")
        return False

def test_download(file_id):
    """Test audio download"""
    print(f"Testing download for file_id: {file_id}...")
    response = requests.get(f"{BASE_URL}/api/download/{file_id}")

    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        output_path = f"test_output_{file_id}.mp3"
        with open(output_path, 'wb') as f:
            f.write(response.content)
        print(f"Audio saved to: {output_path}\n")
        return True
    else:
        print(f"Error: {response.text}\n")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("PDF2Audio Backend Test Suite")
    print("=" * 60 + "\n")

    # Test health
    if not test_health():
        print("❌ Health check failed. Is the server running?")
        exit(1)

    print("✅ Health check passed\n")
    print("-" * 60 + "\n")

    # Test with a sample file (you need to provide this)
    test_file = input("Enter path to test PDF file (or press Enter to skip): ").strip()

    if test_file and Path(test_file).exists():
        # Upload
        file_id = test_upload(test_file)
        if file_id:
            print("✅ Upload successful\n")
            print("-" * 60 + "\n")

            # Convert
            if test_convert(file_id):
                print("✅ Conversion successful\n")
                print("-" * 60 + "\n")

                # Download
                time.sleep(1)  # Wait a bit for file to be ready
                if test_download(file_id):
                    print("✅ Download successful\n")
                else:
                    print("❌ Download failed\n")
            else:
                print("❌ Conversion failed\n")
        else:
            print("❌ Upload failed\n")
    else:
        print("Skipping file upload test\n")

    print("=" * 60)
    print("Test suite completed")
    print("=" * 60)
