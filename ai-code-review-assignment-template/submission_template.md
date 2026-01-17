# AI Code Review Assignment (Python)

## Candidate
- Name: Kanzedin Akmel
- Approximate time spent: 75 minutes 

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- It divides by the total number of orders instead of only non-cancelled orders. This gives wrong answer.
- If all orders are cancelled, it will divide by zero and cause an error.
- If the orders list is empty, it will divide by zero and cause an error.

### Edge cases & risks
- Empty orders list causes crash
- All orders cancelled causes crash
- What if order dictionary doesn't have "status" key? Will crash.
- What if order doesn't have "amount" key? Will crash.

### Code quality / design issues
- The logic is wrong - count should be only non-cancelled orders, not all orders

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non-cancelled orders instead of all orders
- Check if count is zero before dividing to avoid crash
- Return 0 if no valid orders found

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

-> I would focus on
- Empty list to check it doesn't crash
- All orders cancelled to check it doesn't crash
- Mix of cancelled and non-cancelled orders to check correct average
- Only non-cancelled orders to check it works
- Orders with different amounts to verify calculation is correct


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- Says it divides by "number of orders" but should divide by number of non-cancelled orders
- Doesn't mention what happens with empty list or all cancelled

### Rewritten explanation
> This function calculates average order value by adding up amounts of orders that are not cancelled, then dividing by how many non-cancelled orders there are. If there are no non-cancelled orders, it returns 0.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The main bug is dividing by wrong count. Also needs to handle empty list and all cancelled cases. The fix is simple - count valid orders and check for zero before dividing.
- Confidence & unknowns: Pretty sure about the bug. Not sure what should happen if order dict is missing keys - might need error handling but the task doesnt specify i cant be sure
---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Just checking for "@" is not enough to know if email is valid. Many invalid strings have "@" in them.
- Strings like "@" or "a@" or "@b" would be counted as valid but they are not real emails.
- A string with multiple "@" like "a@@b" would be counted as valid but is wrong.

### Edge cases & risks
- Empty string "" would be counted (has no "@" so would be skipped, which is good)
- Strings with multiple "@" should be invalid
- Email needs something before @ and after @
- The check is too simple

### Code quality / design issues
- The validation is too weak. Real email validation is complex but at minimum should check for exactly one "@" and non-empty parts on both sides.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Split by "@" and check there is exactly one "@"
- Check that part before @ is not empty
- Check that part after @ is not empty
- Check that the domain part (after @) contains a dot(.)

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Valid emails like "test@example.com" to check it counts them
- Invalid ones like "@example.com" or "test@" to check they are not counted
- Emails without dot in domain like "test@example" should not be counted
- Multiple "@" like "test@@example.com" should not be counted
- Empty string should not be counted
- Strings with no "@" should not be counted

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- It doesn't actually check if emails are valid. Just checks for "@" which is not enough.
- Many invalid emails would be counted as valid.

### Rewritten explanation
- This function tries to count valid email addresses by checking each string has exactly one "@" symbol with something before and after it, and that the domain part after @ contains a dot.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The validation is too weak. Real emails need more checks but at minimum should verify one "@" with non-empty parts. The fix adds basic checks.
- Confidence & unknowns: Pretty sure this is a bug. A full email validator would check more things like valid characters and domain format, but the basic fix should work for most cases.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- It divides by the total count of all values (including None) instead of only valid values. This gives wrong average.
- If all values are None, it will divide by zero and crash.
- If the list is empty, it will divide by zero and crash.
- If a value is not None but can't be converted to float (like a string "abc"), it will crash.

### Edge cases & risks
- Empty list causes crash
- All None values causes crash
- Non-numeric strings will crash when trying float(v)

### Code quality / design issues
- Should count valid values, not all values
- Need to handle conversion errors safely
- Need to handle case where no valid values exist

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only valid (non-None) values instead of all values
- Check if value is int or float type before adding it
- Check if count is zero before dividing to return 0 instead of crashing

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

-> I would focus on
- Empty list to check it doesn't crash
- All None values to check it returns 0 instead of crashing
- Mix of None and valid numbers to check correct average
- Values that can't be converted to float (like strings "abc") to check they are skipped
- Only valid numbers to verify calculation works


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Says it divides by remaining values but actually divides by all values including None
- Doesn't mention it will crash if values can't be converted to float
- Doesn't mention what happens if all are None

### Rewritten explanation
- This function calculates the average of measurements that are not None. It skips None values and only counts values that are int or float type. It divides the sum by how many valid values were found. If no valid values exist, it returns 0.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The main bug is dividing by wrong count. Also needs to handle the case where no valid values exist. The fix checks for int or float types and checks for zero count.
- Confidence & unknowns: Pretty sure about the bugs. The type check only handles int and float - won't handle string numbers but that's simpler for this case.
