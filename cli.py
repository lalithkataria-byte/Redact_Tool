import argparse
import os
import sys
from engine.detector import PIIDetector
from engine.redactor import get_redactor

def process_file(file_path, output_dir, detector):
    try:
        ext = os.path.splitext(file_path)[1].lower().strip(".")
        redactor = get_redactor(ext)
        
        # 1. Extract Text
        text = redactor.get_text(file_path)
        
        # 2. Detect PII
        entities = detector.detect_all(text)
        
        # 3. Redact
        filename = os.path.basename(file_path)
        name_parts = os.path.splitext(filename)
        output_path = os.path.join(output_dir, f"{name_parts[0]}_REDACTED{name_parts[1]}")
        
        redactor.redact(file_path, output_path, entities)
        print(f"Successfully redacted: {filename} -> {os.path.basename(output_path)}")
        
    except Exception as e:
        print(f"Error processing {file_path}: {e}")

def main():
    parser = argparse.ArgumentParser(description="PrivacyRedact CLI - Secure Offline Redaction")
    parser.add_argument("input", help="Input file or directory")
    parser.add_argument("-o", "--output", help="Output directory", default="output")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.output):
        os.makedirs(args.output)
        
    detector = PIIDetector()
    
    if os.path.isfile(args.input):
        process_file(args.input, args.output, detector)
    elif os.path.isdir(args.input):
        for root, _, files in os.walk(args.input):
            for file in files:
                if file.lower().endswith(('.pdf', '.docx', '.xlsx', '.png', '.jpg', '.jpeg', '.tiff')):
                    process_file(os.path.join(root, file), args.output, detector)
    else:
        print(f"Error: {args.input} is not a valid file or directory.")

if __name__ == "__main__":
    main()
