#!/bin/bash

# Use the current directory
OUTPUT_FILE="merged_documentation.html"
FOLDER_PATH="."  # Current directory

# Create or clear the output file
echo "<html><head><title>Merged Documentation</title></head><body>" > "$OUTPUT_FILE"

# Find all .html files and append their content to the output file
find "$FOLDER_PATH" -name "*.html" | while read -r html_file; do
    echo "<h2>Documentation for: ${html_file#./}</h2>" >> "$OUTPUT_FILE"  # Title for each section
    cat "$html_file" >> "$OUTPUT_FILE"  # Append the content of the HTML file
    echo "<hr>" >> "$OUTPUT_FILE"  # Add a horizontal line between files
done

echo "</body></html>" >> "$OUTPUT_FILE"

echo "Merged documentation written to: $OUTPUT_FILE"

