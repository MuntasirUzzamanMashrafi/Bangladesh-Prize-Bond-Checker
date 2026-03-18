import re
import pdfplumber

BANGLA_TO_ENG = {
    '০': '0', '১': '1', '২': '2', '৩': '3', '৪': '4',
    '৫': '5', '৬': '6', '৭': '7', '৮': '8', '৯': '9'
}

def convert_bangla_digits(text: str) -> str:
    """Converts Bangla numerals to English numerals in the given string."""
    for bd, ed in BANGLA_TO_ENG.items():
        text = text.replace(bd, ed)
    return text

def identify_category(text: str) -> str:
    """Attempts to identify the prize category from the surrounding text."""
    text_lower = text.lower()
    if any(kw in text_lower for kw in ['১ম', '1st', 'প্রথম']): return '1st Prize'
    if any(kw in text_lower for kw in ['২য়', '2nd', 'দ্বিতীয়']): return '2nd Prize'
    if any(kw in text_lower for kw in ['৩য়', '3rd', 'তৃতীয়']): return '3rd Prize'
    if any(kw in text_lower for kw in ['৪র্থ', '4th', 'চতুর্থ']): return '4th Prize'
    if any(kw in text_lower for kw in ['৫ম', '5th', 'পঞ্চম']): return '5th Prize'
    return None

def extract_winning_numbers_from_pdf(pdf_file) -> dict:
    """
    Extracts winning 7-digit numbers from a PDF and returns a dictionary 
    mapping number -> prize category.
    """
    extracted_data = {}
    current_category = 'Unknown Prize'
    
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue
            
            lines = text.split('\n')
            for line in lines:
                # Try to map category based on line content
                cat = identify_category(line)
                if cat:
                    current_category = cat
                
                # Convert Bangla to English digits
                line_eng = convert_bangla_digits(line)
                
                # Regex match exactly 7 continuous digits, not surrounded by other digits
                matches = re.findall(r'(?<!\d)\d{7}(?!\d)', line_eng)
                for match in matches:
                    extracted_data[match] = current_category
                    
    return extracted_data

def generate_range(start_str: str, end_str: str) -> list:
    """Generates all 7-digit numbers within the specified range bounds."""
    start = int(start_str)
    end = int(end_str)
    if start > end:
        start, end = end, start
    return [f"{i:07d}" for i in range(start, end + 1)]

def parse_user_input(input_str: str) -> list:
    """
    Parses complex user input strings separating commas/newlines into 
    valid 7-digit numbers, resolving ranges and prefixes (e.g. KA-1234567).
    """
    raw_items = re.split(r'[,\n]+', input_str)
    result = []
    
    for item in raw_items:
        item = item.strip()
        if not item:
            continue
            
        item = convert_bangla_digits(item)
        
        # Check if the input specifies a range
        range_match = re.match(r'.*?(\d{7})\s*-\s*.*?(\d{7})', item)
        if range_match:
            result.extend(generate_range(range_match.group(1), range_match.group(2)))
        else:
            # Otherwise, extract any 7 digit segments present
            matches = re.findall(r'(?<!\d)\d{7}(?!\d)', item)
            result.extend(matches)
            
    # Remove duplicates
    return list(set(result))

def check_matches(user_numbers: list, winning_data: dict) -> list:
    """Compares user numbers with the winning data dictionary."""
    matches = []
    unique_user_nums = set(user_numbers)
    for num in unique_user_nums:
        if num in winning_data:
            matches.append((num, winning_data[num]))
    return matches
