#!/bin/bash

# Use the current directory
FOLDER_PATH="."  # Current directory

# Find all .py files in the current directory and its subdirectories
find "$FOLDER_PATH" -name "*.py" | while read -r file; do
    # Remove the leading ./
    FILE_NAME="${file#./}"  # Remove ./ from the start of the filename
    MODULE_NAME="${FILE_NAME%.py}"  # Remove the .py extension

    # Check if the module file exists before generating documentation
    if [ -f "$file" ]; then
        # Generate HTML documentation
        echo "Generating documentation for: $MODULE_NAME"
        pydoc -w "$MODULE_NAME"

        # Check if the documentation was created
        if [ -f "${MODULE_NAME}.html" ]; then
            echo "Documentation written to: ${MODULE_NAME}.html"
        else
            echo "Failed to generate documentation for: $MODULE_NAME"
        fi
    else
        echo "File does not exist: $file"
    fi
done

