from ds_helper import TextCleaner, ColumnDetector, AutoVisualizer

# Test TextCleaner
cleaner = TextCleaner()
sample = "Um, I was like really happy! Uh this is amazing!!!"
print("TextCleaner:", cleaner.clean_text(sample))

# Test ColumnDetector
detector = ColumnDetector()
print("ColumnDetector:", detector.detect_columns())

# Test AutoVisualizer
visualizer = AutoVisualizer()
print("AutoVisualizer:", visualizer.visualize())
