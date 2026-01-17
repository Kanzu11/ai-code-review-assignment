def count_valid_emails(emails):
    count = 0
    
    for email in emails:
        if "@" in email:
            parts = email.split("@")
            if len(parts) == 2:
                if len(parts[0]) > 0 and len(parts[1]) > 0:
                    if "." in parts[1]:
                        count = count + 1
    
    return count
