# IDML Template Generator - Proof of Concept

A Python-based proof-of-concept for generating Adobe InDesign IDML files programmatically. This project tests the hypothesis that AI can create print designs (flyers, posters, business cards) that users can open and edit in Adobe InDesign.

## Quick Start

### 1. Clone and Setup

```bash
cd /Users/rs/github.com/idml-template-gen

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # On macOS/Linux
# .venv\Scripts\activate   # On Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Create a Template in InDesign

Before running the script, you need to create a template IDML file:

1. **Open Adobe InDesign**
2. **Create a new document**:
   - Size: A4 or Letter (your choice)
   - Orientation: Portrait or Landscape
   
3. **Add text frames** with the following structure:
   - A headline text frame
   - A subheadline text frame
   - A body text frame
   - A call-to-action (CTA) text frame

4. **Add image frames**:
   - A main image placeholder
   - Optional: logo placeholder

5. **Set up XML Structure** (Important!):
   - Go to `View > Structure > Show Structure`
   - Tag your text and image frames with XML tags:
     - `headline`
     - `subheadline`
     - `body`
     - `cta`
     - `main_image`
   
6. **Export as IDML**:
   - `File > Export`
   - Format: InDesign Markup (IDML)
   - Save to: `templates/flyer_template.idml`

### 3. Run the Generator Script

```bash
# Make sure virtual environment is activated
source .venv/bin/activate

# Run the script
python src/generate_flyer.py
```

The script will:
- Load the template IDML file
- Display the template structure
- Show the XML structure
- Generate a new IDML file in `output/generated_flyer.idml`

### 4. Open in InDesign

1. Open Adobe InDesign
2. `File > Open`
3. Navigate to `output/generated_flyer.idml`
4. Verify the file opens correctly
5. Make edits as needed
6. Save as `.indd` format

## How It Works

### SimpleIDML Library

SimpleIDML is a Python library for manipulating IDML files. Key capabilities:

- **Package Exploration**: Inspect IDML structure (spreads, stories, fonts)
- **XML Manipulation**: Modify content through XML structure
- **Document Composition**: Combine multiple IDML files
- **Template-Based**: Works by modifying existing templates

### Current Implementation

The current script (`generate_flyer.py`) demonstrates:

1. **Template Loading**: Opens an existing IDML template
2. **Structure Inspection**: Displays the document structure
3. **XML Structure**: Shows the XML tags available for manipulation
4. **File Generation**: Saves a modified version

### Limitations Discovered

> [!IMPORTANT]
> **Template-Based Approach Required**
> 
> SimpleIDML does **not** create IDML files from scratch. It requires:
> - An existing IDML template created in InDesign
> - XML-tagged elements for content replacement
> - Understanding of IDML's internal structure

This means the workflow is:
1. Designer creates template in InDesign → 
2. Python modifies template content → 
3. User opens/edits in InDesign

## Resources

### SimpleIDML Documentation
- [GitHub Repository](https://github.com/Starou/SimpleIDML)
- [PyPI Package](https://pypi.org/project/SimpleIDML/)

### IDML Format
- [Adobe IDML Documentation](https://helpx.adobe.com/indesign/automation.html)
- [IDML File Format Specification](https://www.adobe.com/devnet/indesign/documentation.html)

### InDesign Resources
- [InDesign XML Structure Guide](https://helpx.adobe.com/indesign/using/xml.html)
- [InDesign Scripting](https://www.adobe.com/devnet/indesign/scripting.html)

## License

This project is for educational and testing purposes.