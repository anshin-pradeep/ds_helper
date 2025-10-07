# ds_helper Library

A mini Python library with 3 modules:

- TextCleaner: cleans messy text
- ColumnDetector: detects types of columns in a dataset
- AutoVisualizer: automatically creates plots

## Usage Example

```python
from ds_helper import TextCleaner

cleaner = TextCleaner()
print(cleaner.clean_text("Um, I was like really happy! Uh this is amazing!!!"))
